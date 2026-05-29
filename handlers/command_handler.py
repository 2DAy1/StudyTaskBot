from services.task_service import add_task, delete_task, get_tasks


def start():
    """Show welcome message."""
    print("Welcome to StudyTaskBot.")


def show_help():
    """Show list of available commands."""
    print("""
Available commands:
start
help
add
tasks
delete
exit
""")


def add_new_task():
    """Create a new task."""
    task_text = input("Enter task: ").strip()

    if not task_text:
        print("Task cannot be empty.")
        return

    add_task(task_text)
    print("Task added successfully.")


def show_tasks():
    """Show all tasks."""
    tasks = get_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def remove_task():
    """Delete task by number."""
    task_number = input("Enter task number: ").strip()

    if not task_number.isdigit():
        print("Invalid number.")
        return

    result = delete_task(int(task_number))

    if result:
        print("Task deleted successfully.")
    else:
        print("Task not found.")


COMMANDS = {
    "start": start,
    "help": show_help,
    "add": add_new_task,
    "tasks": show_tasks,
    "delete": remove_task,
}


def handle_command(command):
    """Handle user command."""
    action = COMMANDS.get(command)

    if action:
        action()
    else:
        print("Unknown command.")
