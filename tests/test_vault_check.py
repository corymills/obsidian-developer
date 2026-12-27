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
        (folder / 'Tasks' / 'Work.md').write_text(f'---\ntype: task\nstatus: "{status}"\nrequest_id: {request_id}\nrequest: "[[Requests/{request_id}/Refinement]]"\ndependencies: {dependency}\n---\n\n## Validation\n{validation}\n')
        return f'[[Requests/{request_id}/Tasks/Work]]'

    def test_two_requests_and_board(self):
        one = self.task('APP-123')
        two = self.task('APP-456')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('2 task(s), 2 request(s)', result.stdout)

    def test_reports_broken_links_missing_board_and_validation(self):
        self.task('APP-123', status='Done', dependency='["[[missing]]"]')
        result = self.check()
        self.assertEqual(result.returncode, 1)
        for phrase in ('dependency', 'no validation'):
            self.assertIn(phrase, result.stdout)

    def test_base_is_created_and_missing_base_is_reported(self):
        base = self.vault / 'Board.base'
        content = base.read_text()
        self.assertIn('type: kanban', content)
        self.assertIn('property: note.status', content)
        self.assertIn('[[Board.base|Development board]]', (self.vault / 'Project.md').read_text())
        base.unlink()
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Board.base is missing', result.stdout)

    def test_invalid_status_and_wrong_group_are_reported(self):
        self.task('APP-123', status='Unknown')
        base = self.vault / 'Board.base'
        base.write_text(base.read_text().replace('note.status', 'note.board_column'))
        result = self.check()
        self.assertIn('invalid status', result.stdout)
        self.assertIn('no Kanban view grouped by note.status', result.stdout)

    def test_dependency_cycle_is_reported(self):
        one = self.task('APP-123')
        two = self.task('APP-456')
        for request_id, dependency in [('APP-123', two), ('APP-456', one)]:
            task = self.vault / 'Requests' / request_id / 'Tasks/Work.md'
            task.write_text(task.read_text().replace('dependencies: []', f'dependencies: ["{dependency}"]'))
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Dependency cycle:', result.stdout)

    def test_done_spike_requires_research_findings(self):
        link = self.task('APP-123', status='Done', validation='Reviewed the investigation.')
        task = self.vault / 'Requests/APP-123/Tasks/Work.md'
        task.write_text(task.read_text().replace('type: task', 'type: task\ntask_kind: spike'))
        result = self.check()
        self.assertIn('Done spike has no findings', result.stdout)
        task.write_text(task.read_text() + '\n## Findings and evidence\nTraced the failure to the parser.\n')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_request_id(self):
        link = self.task('APP-123')
        duplicate = self.vault / 'Requests' / 'other.md'
        duplicate.write_text('---\ntype: refinement\nrequest_id: APP-123\n---\n')
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Duplicate request_id', result.stdout)


if __name__ == '__main__':
    unittest.main()
