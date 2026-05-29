import json
from pathlib import Path

from models.task import Task

STORAGE_PATH = Path("storage/tasks.json")


def load_tasks():
    """Load tasks from JSON storage."""
    if not STORAGE_PATH.exists():
        return []

    try:
        with open(STORAGE_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print("Storage file is corrupted.")
        return []

    return [Task(**task) for task in data]


def save_tasks(tasks):
    """Save tasks to JSON storage."""
    STORAGE_PATH.parent.mkdir(exist_ok=True)

    with open(STORAGE_PATH, "w", encoding="utf-8") as file:
        json.dump(
            [task.to_dict() for task in tasks],
            file,
            ensure_ascii=False,
            indent=4,
        )


def add_task(text):
    """Create and save a new task."""
    tasks = load_tasks()

    task = Task(
        task_id=len(tasks) + 1,
        text=text,
    )

    tasks.append(task)
    save_tasks(tasks)

    return task


def get_tasks():
    """Return all saved tasks."""
    return load_tasks()


def reindex_tasks(tasks):
    """Update task IDs after deleting a task."""
    for index, task in enumerate(tasks, start=1):
        task.task_id = index


def delete_task(task_number):
    """Delete task by number."""
    tasks = load_tasks()

    if task_number < 1 or task_number > len(tasks):
        return False

    tasks.pop(task_number - 1)
    reindex_tasks(tasks)
    save_tasks(tasks)

    return True
