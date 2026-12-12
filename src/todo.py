"""NothingToDo: a to-do list that runs in the terminal.

Run it with: python src/todo.py
"""

PROMPT = "> "
EMPTY_DESCRIPTION_MESSAGE = "Description cannot be empty"
UNKNOWN_COMMAND_MESSAGE = (
    "Unknown command. Commands: add, list, edit, delete, exit"
)


def load_tasks() -> list[dict]:
    """Return the saved tasks."""
    # Temporary until #11 adds reading from tasks.json.
    return []


def save_tasks(tasks: list[dict]) -> bool:
    """Save the tasks. Return True if they were saved."""
    # Temporary until #11 adds writing to tasks.json.
    return True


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
