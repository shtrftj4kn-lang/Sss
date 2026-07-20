"""Command-line interface for tasklite."""

import argparse
import sys

from .storage import DEFAULT_PATH, TaskNotFoundError, TaskStore


def build_parser():
    parser = argparse.ArgumentParser(
        prog="tasklite", description="A tiny task tracker."
    )
    parser.add_argument(
        "--store", default=DEFAULT_PATH, help="path to the task store file"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a new task")
    add.add_argument("title")

    sub.add_parser("list", help="list all tasks")

    done = sub.add_parser("done", help="mark a task as done")
    done.add_argument("id", type=int)

    remove = sub.add_parser("remove", help="delete a task")
    remove.add_argument("id", type=int)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    store = TaskStore(args.store)

    if args.command == "add":
        task = store.add(args.title)
        print(f"added #{task['id']}: {task['title']}")
    elif args.command == "list":
        tasks = store.load()
        if not tasks:
            print("no tasks")
        # TODO: colorize the done/pending markers when stdout is a TTY.
        for task in tasks:
            marker = "x" if task["done"] else " "
            print(f"[{marker}] #{task['id']} {task['title']}")
    elif args.command == "done":
        try:
            task = store.mark_done(args.id)
        except TaskNotFoundError as exc:
            print(exc, file=sys.stderr)
            return 1
        print(f"done #{task['id']}: {task['title']}")
    elif args.command == "remove":
        try:
            task = store.remove(args.id)
        except TaskNotFoundError as exc:
            print(exc, file=sys.stderr)
            return 1
        print(f"removed #{task['id']}: {task['title']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
