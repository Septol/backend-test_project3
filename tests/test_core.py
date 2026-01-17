import pytest

from backend_practice2.core import Task, add_task, complete_task, list_tasks


def test_add_task_success():
    tasks: list[Task] = []
    add_task(tasks, "Buy milk")

    assert len(tasks) == 1
    assert tasks[0].text == "Buy milk"
    assert tasks[0].done is False


def test_add_task_empty_text():
    tasks: list[Task] = []
    with pytest.raises(ValueError):
        add_task(tasks, "   ")


def test_list_tasks():
    tasks: list[Task] = []
    add_task(tasks, "Task one")
    add_task(tasks, "Task two")

    assert list_tasks(tasks) == [
        "1. [ ] Task one",
        "2. [ ] Task two",
    ]


def test_complete_task_success():
    tasks: list[Task] = [Task("Do homework")]
    complete_task(tasks, 1)

    assert tasks[0].done is True


def test_complete_task_out_of_range():
    tasks: list[Task] = [Task("Only task")]
    with pytest.raises(IndexError):
        complete_task(tasks, 2)