import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tasklite.cli import main


class CliTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.store_path = str(Path(self._tmp.name) / "tasks.json")

    def run_cli(self, *argv):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(["--store", self.store_path, *argv])
        return code, stdout.getvalue(), stderr.getvalue()

    def test_add_and_list(self):
        code, out, _ = self.run_cli("add", "buy milk")
        self.assertEqual(code, 0)
        self.assertIn("added #1: buy milk", out)

        code, out, _ = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("[ ] #1 buy milk", out)

    def test_list_empty(self):
        code, out, _ = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("no tasks", out)

    def test_done(self):
        self.run_cli("add", "buy milk")
        code, out, _ = self.run_cli("done", "1")
        self.assertEqual(code, 0)
        self.assertIn("done #1: buy milk", out)

        _, out, _ = self.run_cli("list")
        self.assertIn("[x] #1 buy milk", out)

    def test_done_unknown_id(self):
        code, _, err = self.run_cli("done", "42")
        self.assertEqual(code, 1)
        self.assertIn("no task with id 42", err)

    def test_remove(self):
        self.run_cli("add", "buy milk")
        self.run_cli("add", "walk dog")
        code, out, _ = self.run_cli("remove", "1")
        self.assertEqual(code, 0)
        self.assertIn("removed #1: buy milk", out)

        _, out, _ = self.run_cli("list")
        self.assertNotIn("buy milk", out)
        self.assertIn("[ ] #2 walk dog", out)

    def test_remove_unknown_id(self):
        code, _, err = self.run_cli("remove", "42")
        self.assertEqual(code, 1)
        self.assertIn("no task with id 42", err)


if __name__ == "__main__":
    unittest.main()
