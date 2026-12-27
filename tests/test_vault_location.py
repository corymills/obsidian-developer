import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INIT = ROOT / 'skills/obsidian-development/scripts/init_vault.py'
CONFIGURE = ROOT / 'skills/obsidian-onboard/scripts/configure.py'


class VaultLocationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / 'project'
        self.project.mkdir()
        subprocess.run(['git', 'init', '-q', str(self.project)], check=True)

    def run_script(self, script, *args):
        return subprocess.run(
            ['python3', str(script), '--project', str(self.project), *map(str, args)],
            capture_output=True, text=True,
        )

    def test_explicit_vault_locations_can_be_initialized_and_configured(self):
        for vault in (self.project / 'vault', Path(self.tmp.name) / 'external'):
            with self.subTest(vault=vault):
                init = self.run_script(INIT, '--vault', vault)
                self.assertEqual(init.returncode, 0, init.stderr)
                config = self.run_script(CONFIGURE, '--vault', vault, '--replace')
                self.assertEqual(config.returncode, 0, config.stderr)
                show = self.run_script(CONFIGURE, '--show')
                self.assertEqual(show.returncode, 0, show.stderr)
                self.assertIn(f'Vault: {vault.resolve()}', show.stdout)

    def test_nonempty_in_project_vault_is_not_overwritten(self):
        vault = self.project / 'vault'
        vault.mkdir()
        marker = vault / 'Project.md'
        marker.write_text('Existing content')
        result = self.run_script(INIT, '--vault', vault)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(marker.read_text(), 'Existing content')
        result = self.run_script(CONFIGURE, '--vault', vault)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('does not identify this project', result.stderr)


if __name__ == '__main__':
    unittest.main()
