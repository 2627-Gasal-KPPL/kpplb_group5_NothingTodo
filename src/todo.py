"""NothingToDo: a to-do list that runs in the terminal.

Run it with: python src/todo.py
"""

import json
from pathlib import Path

PROMPT = "> "
BASE_DIR = Path(__file__).resolve().parent
TASKS_FILE = BASE_DIR / "tasks.json"
BACKUP_FILE = BASE_DIR / "tasks.json.bak"
EMPTY_DESCRIPTION_MESSAGE = "Description cannot be empty"
INVALID_NUMBER_MESSAGE = "Please enter a valid task number"
TASK_NOT_FOUND_MESSAGE = "Task not found"
CORRUPTED_FILE_MESSAGE = (
    "Warning: Could not read tasks.json. "
    "It was renamed to tasks.json.bak. Starting with an empty list"
)
SAVE_ERROR_MESSAGE = "Error: Could not save tasks to file"
UNKNOWN_COMMAND_MESSAGE = (
    "Unknown command. Commands: add, list, edit, delete, exit"
)


def _handle_corrupted_file() -> None:
    """Rename a corrupted tasks.json to tasks.json.bak and warn the user."""
    try:
        TASKS_FILE.replace(BACKUP_FILE)
    except OSError:
        pass
    print(CORRUPTED_FILE_MESSAGE)


def load_tasks() -> list[dict]:
    """Return the saved tasks from src/tasks.json."""
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except (OSError, json.JSONDecodeError):
        _handle_corrupted_file()
        return []

    if not isinstance(data, list):
        _handle_corrupted_file()
        return []

    tasks: list[dict] = []
    for item in data:
        if (
            not isinstance(item, dict)
            or not isinstance(item.get("description"), str)
            or not item["description"].strip()
        ):
            _handle_corrupted_file()
            return []
        tasks.append({"description": item["description"].strip()})
    return tasks


def save_tasks(tasks: list[dict]) -> bool:
    """Save the tasks to src/tasks.json. Return True if they were saved."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2, ensure_ascii=False)
        return True
    except OSError:
        print(SAVE_ERROR_MESSAGE)
        return False


def add_task(tasks: list[dict], text: str) -> None:
    """Add a task with the given description, then save the list."""
    description = text.strip()
    if not description:
        print(EMPTY_DESCRIPTION_MESSAGE)
        return

    tasks.append({"description": description})
    if not save_tasks(tasks):
        tasks.pop()
        return
    print(f"Task {len(tasks)} added: {description}")


def show_tasks(tasks: list[dict]) -> None:
    """Print every task with its number, starting from 1."""
    if not tasks:
        print("No tasks yet")
        return

    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task['description']}")


def edit_task(tasks: list[dict], text: str) -> None:
    """Edit the description of a task by its number, then save the list."""
    parts = text.strip().split(maxsplit=1)
    if not parts:
        print(INVALID_NUMBER_MESSAGE)
        return

    try:
        number = int(parts[0])
    except ValueError:
        print(INVALID_NUMBER_MESSAGE)
        return

    if not 1 <= number <= len(tasks):
        print(TASK_NOT_FOUND_MESSAGE)
        return

    description = parts[1].strip() if len(parts) > 1 else ""
    if not description:
        print(EMPTY_DESCRIPTION_MESSAGE)
        return

    old_description = tasks[number - 1]["description"]
    tasks[number - 1]["description"] = description
    if not save_tasks(tasks):
        tasks[number - 1]["description"] = old_description
        return
    print(f"Task {number} updated: {description}")


def delete_task(tasks: list[dict], text: str) -> None:
    """Delete a task by its number, then save the list."""
    raw_number = text.strip()
    if not raw_number:
        print(INVALID_NUMBER_MESSAGE)
        return

    try:
        number = int(raw_number)
    except ValueError:
        print(INVALID_NUMBER_MESSAGE)
        return

    if not 1 <= number <= len(tasks):
        print(TASK_NOT_FOUND_MESSAGE)
        return

    removed_task = tasks.pop(number - 1)
    if not save_tasks(tasks):
        tasks.insert(number - 1, removed_task)
        return
    print(f"Task {number} deleted: {removed_task['description']}")


def run_command(tasks: list[dict], line: str) -> bool:
    """Run one input line. Return False when the user wants to exit."""
    words = line.split(maxsplit=1)
    if not words:
        return True

    command = words[0].lower()
    text = words[1] if len(words) > 1 else ""
    if command == "exit":
        return False

    if command == "add":
        add_task(tasks, text)
    elif command == "list":
        show_tasks(tasks)
    elif command == "edit":
        edit_task(tasks, text)
    elif command == "delete":
        delete_task(tasks, text)
    else:
        print(UNKNOWN_COMMAND_MESSAGE)
    return True


def main() -> None:
    """Load the saved tasks and read commands until the user exits."""
    tasks = load_tasks()
    while True:
        # Ctrl+C and the end of piped input (EOFError) close the app like exit.
        try:
            line = input(PROMPT)
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if not run_command(tasks, line):
            break
    print("Bye!")


if __name__ == "__main__":
    main()