from pathlib import Path
import subprocess
import runpy
import sys
import tempfile
import unittest

INSTALL = Path(__file__).resolve().parents[1] / "install.py"

class Installation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)

    def run_installer(self, *args):
        return subprocess.run([sys.executable, str(INSTALL), str(self.repo), *args],
                              capture_output=True, text=True)

    def test_preview_install_and_repeat(self):
        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("Crearía:"), 6)
        self.assertFalse((self.repo / ".codex").exists())
        self.assertEqual(self.run_installer("--apply").returncode, 0)
        policy = self.repo / ".agents/skills/idempiere-harness/agents/openai.yaml"
        self.assertIn("allow_implicit_invocation: false", policy.read_text())
        self.assertIn("Ya instalado", self.run_installer("--apply").stdout)

    def test_neutral_profiles_and_runner(self):
        result = self.run_installer("--apply")
        self.assertEqual(result.returncode, 0, result.stderr)
        roles = {"idp-triaje", "idp-diseno", "idp-ejecucion", "idp-revision"}
        profiles = self.repo / ".codex/agents"
        self.assertEqual({p.stem for p in profiles.glob("*.toml")}, roles)
        skill = (self.repo / ".agents/skills/idempiere-harness/SKILL.md").read_text()
        command = runpy.run_path(str(INSTALL.with_name("run.py")))["command"]
        args = command(self.repo, "Test without executing Codex")
        for role in roles:
            self.assertIn(role, skill)
            self.assertTrue(any(arg.startswith(f"agents.{role}.config_file=") for arg in args))
        self.assertEqual(args[args.index("--sandbox") + 1], "read-only")

    def test_refuses_conflict_before_writing(self):
        dst = self.repo / ".agents/skills/idempiere-harness/SKILL.md"
        dst.parent.mkdir(parents=True)
        dst.write_text("personal")
        self.assertNotEqual(self.run_installer("--apply").returncode, 0)
        self.assertFalse((self.repo / ".codex").exists())
        self.assertEqual(dst.read_text(), "personal")

    def test_refuses_symlink(self):
        (self.repo / ".codex").symlink_to(self.repo / "outside")
        self.assertNotEqual(self.run_installer("--apply").returncode, 0)
        self.assertFalse((self.repo / "outside").exists())
