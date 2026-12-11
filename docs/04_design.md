# Design: NothingToDo

This document describes how NothingToDo works, based on the requirements in
`02_requirements.md` and the use cases in `03_use_case/use_cases.md`. If the
design changes while coding, this file is updated too.

## Commands

The app shows the prompt `> ` and reads one command per line. The first word is
the command, and the rest of the line is its input.

| Command | What it does | Example | Req | Use case |
|---------|--------------|---------|-----|----------|
| `add <description>` | Add a new task | `add Buy milk` | R1 | UC1 |
| `list` | Show all tasks with their numbers | `list` | R2 | UC2 |
| `edit <number> <description>` | Change the description of a task | `edit 1 Buy bread` | R3 | UC3 |
| `delete <number>` | Delete a task | `delete 1` | R4 | UC4 |
| `exit` | Close the app | `exit` | - | - |

`<number>` is the number shown by `list`. It starts from 1, and the tasks after
a deleted task move up by one.

### Example

```
> add Buy milk
Task 1 added: Buy milk
> add Finish homework
Task 2 added: Finish homework
> list
1. Buy milk
2. Finish homework
> edit 1 Buy bread
Task 1 updated: Buy bread
> delete 2
Task 2 deleted: Finish homework
> exit
Bye!
```

### Messages for Wrong Input and Empty List

| Situation | Example | Message | Req |
|-----------|---------|---------|-----|
| Empty description | `add`, `edit 1` | `Description cannot be empty` | N2 |
| Number is missing or not a number | `edit`, `delete abc` | `Please enter a valid task number` | N2 |
| Number is not in the list | `delete 0`, `delete 99` | `Task not found` | N2 |
| Unknown command | `hello` | `Unknown command. Commands: add, list, edit, delete, exit` | N2 |
| No tasks to show | `list` | `No tasks yet` | R2 |
| Blank line | (Enter) | No message, the prompt is shown again | N2 |
| Corrupted storage file | Invalid `tasks.json` on start | `Warning: Could not read tasks.json, starting with an empty list` | N2 |
| Storage write failure | Read-only `tasks.json` on save | `Error: Could not save tasks to file` | N2 |

`edit` checks the number first, then the description.

## Data Storage

Tasks are stored in a local JSON file named `tasks.json` in the current working
directory using Python's built-in `json` module (`N1`).

### File Structure and Record Format

The file contains a JSON array of task objects. Each object represents one task
record with a single `description` field (task numbers are not stored in the
file; they are generated dynamically from the list position starting at 1):

```json
[
  {
    "description": "Buy bread"
  },
  {
    "description": "Finish homework"
  }
]
```

### Persistence Rules (`R5`, `N2`)

* **On startup (`UC5`):** `load_tasks()` reads `tasks.json` into a Python `list` of dictionaries. If `tasks.json` does not exist yet, the app starts with an empty list `[]` without error.
* **On corrupted file (`N2`):** If `tasks.json` contains invalid JSON or has an unexpected structure (not a list of objects with a string `description`), the app prints `Warning: Could not read tasks.json, starting with an empty list` and initializes `[]` without crashing.
* **On task changes (`UC6`):** `save_tasks()` writes the updated list back to `tasks.json` (formatted with `indent=2` and UTF-8 encoding) immediately after `add`, `edit`, or `delete` succeeds. If writing fails due to an OS/permission error, the app prints `Error: Could not save tasks to file` and keeps running.

## Code Structure

All code is in `src/todo.py`.

| Function | Job | Req | Use case |
|----------|-----|-----|----------|
| `main()` | Load tasks on startup and read commands until `exit` | R5, N1, N2 | UC5 |
| `run_command()` | Split the input line and call the matching command function, or show the unknown command message | N2 | - |
| `load_tasks()` | Read `tasks.json` into memory, handling missing or corrupted files safely | R5, N2 | UC5 |
| `save_tasks()` | Write the current task list to `tasks.json` | R5, N2 | UC6 |
| `add_task()` | Validate description, append the task, and save the list | R1, R5, N2 | UC1, UC6 |
| `show_tasks()` | Show all tasks with their numbers, or the empty list message | R2 | UC2 |
| `edit_task()` | Validate task number and new description, update the task, and save the list | R3, R5, N2 | UC3, UC6 |
| `delete_task()` | Validate task number, remove the task, and save the list | R4, R5, N2 | UC4, UC6 |