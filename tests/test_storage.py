import tempfile
import unittest
from pathlib import Path

from tasklite.storage import TaskNotFoundError, TaskStore


class TaskStoreTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.store = TaskStore(Path(self._tmp.name) / "tasks.json")

    def test_load_empty(self):
        self.assertEqual(self.store.load(), [])

    def test_add_assigns_incrementing_ids(self):
        first = self.store.add("one")
        second = self.store.add("two")
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)
        self.assertEqual([t["title"] for t in self.store.load()], ["one", "two"])

    def test_mark_done(self):
        task = self.store.add("finish me")
        self.store.mark_done(task["id"])
        self.assertTrue(self.store.load()[0]["done"])

    def test_mark_done_unknown_id(self):
        with self.assertRaises(TaskNotFoundError):
            self.store.mark_done(99)


if __name__ == "__main__":
    unittest.main()
