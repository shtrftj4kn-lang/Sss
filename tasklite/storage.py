"""JSON-backed task storage."""

import json
from pathlib import Path

DEFAULT_PATH = Path.home() / ".tasklite.json"


class TaskNotFoundError(Exception):
    """Raised when a task id does not exist in the store."""


class TaskStore:
    """Loads and persists tasks as a JSON list of dicts."""

    def __init__(self, path=DEFAULT_PATH):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            return []
        with self.path.open() as f:
            return json.load(f)

    def save(self, tasks):
        with self.path.open("w") as f:
            json.dump(tasks, f, indent=2)

    def add(self, title):
        tasks = self.load()
        task = {"id": _next_id(tasks), "title": title, "done": False}
        tasks.append(task)
        self.save(tasks)
        return task

    def mark_done(self, task_id):
        tasks = self.load()
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                self.save(tasks)
                return task
        raise TaskNotFoundError(f"no task with id {task_id}")

    def remove(self, task_id):
        tasks = self.load()
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                del tasks[i]
                self.save(tasks)
                return task
        raise TaskNotFoundError(f"no task with id {task_id}")

    # TODO: support a "priority" field on tasks (low/normal/high).

    # TODO: support an optional "due" date field and a way to list tasks
    # sorted by due date.


def _next_id(tasks):
    return 1 + max((t["id"] for t in tasks), default=0)
