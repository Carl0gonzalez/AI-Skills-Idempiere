"""Local integration tests with synthetic values. No remote access."""
from pathlib import Path
import secrets
import string
import subprocess
import sys
import tempfile
import unittest

RUNNER = Path(__file__).resolve().parents[1] / "scripts/local_review.py"

class LocalReview(unittest.TestCase):
    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "fixture")
        (self.root / "Safe.java").write_text(
            'class Safe { void f() { String password = System.getenv("TEST_PASSWORD"); '
            'DB.prepareStatement("SELECT * FROM AD_User WHERE AD_User_ID=?", null); } }')
        self.git("add", ".")
        self.git("commit", "-qm", "safe fixture")

    def run_scan(self, *args):
        return subprocess.run([sys.executable, str(RUNNER), str(self.root), *args],
                              text=True, capture_output=True, check=False, timeout=700)

    def test_unstaged_detection_and_redaction(self):
        safe = self.run_scan()
        self.assertEqual(safe.returncode, 0, safe.stdout)
        fake = "ghp_" + "".join(secrets.choice(string.ascii_letters+string.digits) for _ in range(36))
        (self.root / "sample.env").write_text("GITHUB_TOKEN=" + fake)
        (self.root / "Risky.java").write_text(
            'class Risky { void f(String value) { String password = "only-fake"; '
            'DB.prepareStatement("SELECT * FROM AD_User WHERE Name=" + value,null); } }')
        result = self.run_scan()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("github-pat", result.stdout)
        self.assertIn("idempiere-java-sensitive-literal", result.stdout)
        self.assertIn("idempiere-java-dynamic-query", result.stdout)
        self.assertNotIn(fake, result.stdout + result.stderr)
        self.assertNotIn("only-fake", result.stdout + result.stderr)

    def test_history_only_detection(self):
        fake = "ghp_" + "".join(secrets.choice(string.ascii_letters+string.digits) for _ in range(36))
        (self.root / "sample.env").write_text("GITHUB_TOKEN=" + fake)
        self.git("add", ".")
        self.git("commit", "-qm", "synthetic secret fixture")
        self.git("rm", "sample.env")
        self.git("commit", "-qm", "remove fixture")
        current = self.run_scan()
        self.assertEqual(current.returncode, 0, current.stdout)
        history = self.run_scan("--history")
        self.assertEqual(history.returncode, 1, history.stdout)
        self.assertIn("Gitleaks/git: github-pat", history.stdout)
        self.assertNotIn(fake, history.stdout + history.stderr)

if __name__ == "__main__":
    unittest.main()
