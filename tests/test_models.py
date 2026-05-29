from models.task import Task


def test_create_task():
    task = Task(task_id=1, text="Test task", is_completed=False)

    assert task.task_id == 1
    assert task.text == "Test task"
    assert task.is_completed is False


def test_task_to_dict():
    task = Task(task_id=1, text="Test task", is_completed=False)

    result = task.to_dict()

    assert result == {
        "task_id": 1,
        "text": "Test task",
        "is_completed": False,
    }


def test_task_str_active():
    task = Task(task_id=1, text="Test task", is_completed=False)

    assert str(task) == "Test task (active)"


def test_task_str_done():
    task = Task(task_id=1, text="Test task", is_completed=True)

    assert str(task) == "Test task (done)"