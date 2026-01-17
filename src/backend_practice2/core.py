from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class Task:
    text: str
    done: bool = False


def add_task(tasks: List[Task], text: str) -> List[Task]:
    text = (text or "").strip()
    if not text:
        raise ValueError("Task text cannot be empty")

    tasks.append(Task(text=text))
    return tasks


def list_tasks(tasks: List[Task]) -> List[str]:
    lines: List[str] = []
    for idx, task in enumerate(tasks, start=1):
        status = "✓" if task.done else " "
        lines.append(f"{idx}. [{status}] {task.text}")
    return lines


def complete_task(tasks: List[Task], index: int) -> List[Task]:
    if index < 1 or index > len(tasks):
        raise IndexError("Task index out of range")

    tasks[index - 1].done = True
    return tasks