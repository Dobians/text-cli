import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

MAIN = Path(__file__).resolve().parents[1] / "main.py"


class CliTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.source = self.root / "input.txt"
        self.source.write_text("я и кот", encoding="utf-8")

    def check_run(self, code, *args):
        log = self.root / "data/app.log"
        before = log.read_text(encoding="utf-8") if log.exists() else ""
        result = subprocess.run(
            [sys.executable, "-X", "utf8", MAIN, "-i", self.source, *args],
            cwd=self.root, capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        after = log.read_text(encoding="utf-8")
        self.assertTrue(after.startswith(before))
        self.assertGreaterEqual(len(after[len(before):].splitlines()), 6)
        return result.stderr

    def test_modes(self):
        output = self.root / "data/output.txt"
        self.check_run(0, "--old", "кот", "--new", "кит", "--min-length", "3")
        self.assertEqual(output.read_text(encoding="utf-8"), "кит")
        self.check_run(0, "-m", "stats")
        self.assertEqual(output.read_text(encoding="utf-8"), "Строк: 1\nСлов: 3\nСимволов: 7")
        self.check_run(0, "-m", "analyze")
        self.assertIn("preview='я и кот'", output.read_text(encoding="utf-8"))

    def test_nested_output(self):
        target = self.root / "a/b/out.txt"
        self.check_run(0, "-o", target, "--prefix", "> ")
        self.assertEqual(target.read_text(encoding="utf-8"), "> я и кот")

    def test_empty(self):
        self.source.write_bytes(b"")
        self.assertIn("пуст", self.check_run(0))

    def test_missing(self):
        self.source.unlink()
        self.check_run(1)

    def test_directory(self):
        self.source = self.root
        self.check_run(1)

    def test_write_error(self):
        self.check_run(2, "-o", self.root)

    def test_bad_utf8(self):
        self.source.write_bytes(b"\xff")
        self.check_run(3)
