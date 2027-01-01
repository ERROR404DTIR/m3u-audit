import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CommandTests(unittest.TestCase):
    def run_audit(self, path):
        script = Path(__file__).with_name("main.py")
        return subprocess.run([sys.executable, str(script), str(path)],
                              capture_output=True, text=True)

    def test_separate_results_from_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "list.m3u"
            self.assertEqual(self.run_audit(path).returncode, 2)
            self.assertTrue(self.run_audit(path).stderr)
            path.write_text("#EXTINF:3,Test\n", encoding="utf-8")
            result = self.run_audit(path)
            self.assertEqual(result.returncode, 1)
            self.assertIn("last EXTINF has no media", result.stderr)
            self.assertEqual(result.stdout, "Entries: 0\n")
            path.write_text("#EXTINF:3,Test\nhttps://example.org/item\n", encoding="utf-8")
            result = self.run_audit(path)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "Entries: 1\nPlaylist valid.\n")
            self.assertEqual(result.stderr, "")
