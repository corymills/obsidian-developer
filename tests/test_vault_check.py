import pathlib
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECKER = ROOT / 'skills/obsidian-development/scripts/check_vault.rb'
INIT = ROOT / 'skills/obsidian-development/scripts/init_vault.py'


class VaultCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        self.vault = self.root / 'vault'
        subprocess.run(['python3', str(INIT), '--project', str(self.project), '--vault', str(self.vault)], check=True, capture_output=True)

    def check(self):
        return subprocess.run(['ruby', str(CHECKER), str(self.vault)], capture_output=True, text=True)

    def task(self, request_id, status='Ready to start', dependency='[]', validation=''):
        folder = self.vault / 'Requests' / request_id
        (folder / 'Tasks').mkdir(parents=True)
        (folder / 'Refinement.md').write_text(f'---\ntype: refinement\nrequest_id: {request_id}\n---\n')
        (folder / 'Tasks' / 'Work.md').write_text(f'---\ntype: task\nstatus: "{status}"\nboard_column: "{status}"\nrequest_id: {request_id}\nrequest: "[[Requests/{request_id}/Refinement]]"\ndependencies: {dependency}\n---\n\n## Validation\n{validation}\n')
        return f'[[Requests/{request_id}/Tasks/Work]]'

    def test_two_requests_and_board(self):
        one = self.task('APP-123')
        two = self.task('APP-456')
        board = self.vault / 'Board.md'
        board.write_text(board.read_text().replace('## Ready to start\n', f'## Ready to start\n- [ ] {one}\n- [ ] {two}\n'))
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('2 task(s), 2 request(s)', result.stdout)

    def test_reports_broken_links_missing_board_and_validation(self):
        self.task('APP-123', status='Done', dependency='["[[missing]]"]')
        result = self.check()
        self.assertEqual(result.returncode, 1)
        for phrase in ('expected one board entry', 'dependency', 'no validation'):
            self.assertIn(phrase, result.stdout)

    def test_dependency_cycle_is_reported(self):
        one = self.task('APP-123')
        two = self.task('APP-456')
        for request_id, dependency in [('APP-123', two), ('APP-456', one)]:
            task = self.vault / 'Requests' / request_id / 'Tasks/Work.md'
            task.write_text(task.read_text().replace('dependencies: []', f'dependencies: ["{dependency}"]'))
        board = self.vault / 'Board.md'
        board.write_text(board.read_text().replace('## Ready to start\n', f'## Ready to start\n- [ ] {one}\n- [ ] {two}\n'))
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Dependency cycle:', result.stdout)

    def test_done_spike_requires_research_findings(self):
        link = self.task('APP-123', status='Done', validation='Reviewed the investigation.')
        task = self.vault / 'Requests/APP-123/Tasks/Work.md'
        task.write_text(task.read_text().replace('type: task', 'type: task\ntask_kind: spike'))
        board = self.vault / 'Board.md'
        board.write_text(board.read_text().replace('## Done\n', f'## Done\n- [ ] {link}\n'))
        result = self.check()
        self.assertIn('Done spike has no findings', result.stdout)
        task.write_text(task.read_text() + '\n## Findings and evidence\nTraced the failure to the parser.\n')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_board_entry_and_request_id(self):
        link = self.task('APP-123')
        duplicate = self.vault / 'Requests' / 'other.md'
        duplicate.write_text('---\ntype: refinement\nrequest_id: APP-123\n---\n')
        board = self.vault / 'Board.md'
        board.write_text(board.read_text().replace('## Ready to start\n', f'## Ready to start\n- [ ] {link}\n- [ ] {link}\n'))
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Duplicate request_id', result.stdout)
        self.assertIn('expected one board entry, found 2', result.stdout)


if __name__ == '__main__':
    unittest.main()
