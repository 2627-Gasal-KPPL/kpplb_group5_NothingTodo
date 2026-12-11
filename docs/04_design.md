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

`edit` checks the number first, then the description.

## Code Structure

All code is in `src/todo.py`.

| Function | Job | Req |
|----------|-----|-----|
| `main()` | Start the app, read commands until `exit` | N1, N2 |
| `run_command()` | Split the input line and call the function for that command, or show the unknown command message | N2 |
| `add_task()` | Check the description, add the task, and save the list | R1, R5, N2 |
| `show_tasks()` | Show all tasks with their numbers, or the empty list message | R2 |
