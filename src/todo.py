"""NothingToDo: a to-do list that runs in the terminal.

Run it with: python src/todo.py
"""

PROMPT = "> "
UNKNOWN_COMMAND_MESSAGE = "Unknown command. Commands: add, list, edit, delete, exit"


def load_tasks() -> list[dict]:
    """Return the saved tasks."""
    # Temporary until #11 adds reading from tasks.json.
    return []


def run_command(tasks: list[dict], line: str) -> bool:
    """Run one input line. Return False when the user wants to exit."""
    words = line.split(maxsplit=1)
    if not words:
        return True

    command = words[0].lower()
    if command == "exit":
        return False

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
