# NothingToDo

A simple to-do list CLI app that runs in the terminal. Built for students who want a fast way to add, view, edit, and delete tasks without opening a heavy application.

## Members

* **Nicholaus Ardian Nugraha** (NRP: `5025251147` | GitHub: [@niko051207](https://github.com/niko051207))
* **Garda Putra Brahmantya** (NRP: `5025251133` | GitHub: [@FriedSandal](https://github.com/FriedSandal))

## Requirements

* **Python 3.10 or newer**
* No external packages required (uses Python's built-in standard library only)

## How to Run

1. Clone this repository and open a terminal in the project root folder:
   ```bash
   git clone [https://github.com/2627-Gasal-KPPL/kpplb_group5_NothingTodo.git](https://github.com/2627-Gasal-KPPL/kpplb_group5_NothingTodo.git)
   cd kpplb_group5_NothingTodo
   ```
2. Run the application:
   ```bash
   python src/todo.py
   ```
   *(On macOS/Linux, use `python3 src/todo.py` if `python` points to Python 2.)*

## Commands

Commands are case-insensitive (`ADD` works the same as `add`).

| Command | Description | Example |
|---------|-------------|---------|
| `add <description>` | Add a new task | `add Buy milk` |
| `list` | Show all tasks with their numbers | `list` |
| `edit <number> <description>` | Update the description of a task | `edit 1 Buy bread` |
| `delete <number>` | Delete a task by its number | `delete 1` |
| `exit` | Close the app (pressing `Ctrl+C` also exits) | `exit` |

## Example

```text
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

## Data Storage

Tasks are automatically saved to `src/tasks.json` whenever a task is added, edited, or deleted, and loaded back the next time the app starts.

## Project Documentation

* [Project Plan](docs/01_plan.md)
* [Requirements](docs/02_requirements.md)
* [Use Cases](docs/03_use_case/use_cases.md)
* [Design](docs/04_design.md)
* [Testing](docs/05_testing.md)