from models.task import Task
from services import task_service


def test_add_task(tmp_path, monkeypatch):
    test_storage = tmp_path / "tasks.json"
    monkeypatch.setattr(task_service, "STORAGE_PATH", test_storage)

    task = task_service.add_task("Test task")

    assert task.text == "Test task"
    assert task.is_completed is False


def test_get_tasks_empty_storage(tmp_path, monkeypatch):
    test_storage = tmp_path / "tasks.json"
    monkeypatch.setattr(task_service, "STORAGE_PATH", test_storage)

    tasks = task_service.get_tasks()

    assert tasks == []


def test_delete_existing_task(tmp_path, monkeypatch):
    test_storage = tmp_path / "tasks.json"
    monkeypatch.setattr(task_service, "STORAGE_PATH", test_storage)

    task_service.add_task("Task for delete")

    result = task_service.delete_task(1)

    assert result is True


def test_delete_not_existing_task(tmp_path, monkeypatch):
    test_storage = tmp_path / "tasks.json"
    monkeypatch.setattr(task_service, "STORAGE_PATH", test_storage)

    result = task_service.delete_task(999)

    assert result is False


def test_reindex_tasks():
    tasks = [
        Task(task_id=5, text="First task"),
        Task(task_id=8, text="Second task"),
    ]

    task_service.reindex_tasks(tasks)

    assert tasks[0].task_id == 1
    assert tasks[1].task_id == 2