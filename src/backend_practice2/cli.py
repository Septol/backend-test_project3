from __future__ import annotations

import sys

from backend_practice2.core import Task, add_task, complete_task, list_tasks

TASKS: list[Task] = []


def _print_usage() -> None:
    print("Usage:")
    print('  backend_practice2 add "task text"')
    print("  backend_practice2 list")
    print("  backend_practice2 done <index>")


def main() -> None:
    if len(sys.argv) < 2:
        _print_usage()
        return

    cmd = sys.argv[1].lower()

    try:
        if cmd == "add":
            text = " ".join(sys.argv[2:])
            add_task(TASKS, text)
            print("Task added.")
            return

        if cmd == "list":
            lines = list_tasks(TASKS)
            if not lines:
                print("No tasks yet. Add one: backend_practice2 add \"text\"")
                return
            for line in lines:
                print(line)
            return

        if cmd == "done":
            if len(sys.argv) < 3:
                _print_usage()
                return
            idx = int(sys.argv[2])
            complete_task(TASKS, idx)
            print("Task marked as done.")
            return

        print(f"Unknown command: {cmd}")
        _print_usage()

    except Exception as e:
        print(f"Error: {e}")