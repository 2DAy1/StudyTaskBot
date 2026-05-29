class Task:
    def __init__(self, task_id, text, is_completed=False):
        self.task_id = task_id
        self.text = text
        self.is_completed = is_completed

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "text": self.text,
            "is_completed": self.is_completed,
        }

    def __str__(self):
        status = "done" if self.is_completed else "active"
        return f"{self.text} ({status})"
