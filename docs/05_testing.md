# Testing: NothingToDo

This document lists the test cases for NothingToDo and the real results of
running them. Each test case names the requirement it checks from
`02_requirements.md`. The expected results come from `04_design.md`, not from
the program output.

## How We Test

Each member tests the features written by the other member (`01_plan.md`):

| Tester | Features tested | Requirements |
|--------|-----------------|--------------|
| Nicholaus Ardian Nugraha | edit, delete, save and load (written by Garda) | R3, R4, R5, N1 |
| Garda Putra Brahmantya | add, show list, main loop (written by Nicholaus) | R1, R2 |

Wrong-input cases also check `N2`: the app shows the message from the design
and does not crash.

We choose the inputs in two ways:

* **Groups of input that the app treats the same way:** for a task number, a
  number inside the list, a number outside the list, text that is not a number,
  and no number at all. One test is enough for each group.
* **Edges of the list:** the first number (1), the last number, one below the
  first (0), and one after the last. Bugs are most common at these edges.

## Test Setup

* App version: `main` at commit `dfb63f6`
* Python 3.13.0 on Windows 11, run with `python src/todo.py`
* Unless a test says otherwise, `src/tasks.json` starts with three tasks:
  `1. Buy milk`, `2. Finish homework`, `3. Read book`.
* The tests in one table are run in order, in one session of the app.

## Test Cases (Run 1)

### Edit a Task (R3), tested by Nicholaus

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T1 | R3 | `edit 1 Buy bread` | First number | `Task 1 updated: Buy bread` | `Task 1 updated: Buy bread` | Pass |
| T2 | R3 | `edit 3 Read novel` | Last number | `Task 3 updated: Read novel` | `Task 3 updated: Read novel` | Pass |
| T3 | R3, N2 | `edit 0 X` | One below the first number | `Task not found` | `Task not found` | Pass |
| T4 | R3, N2 | `edit 4 X` | One after the last number | `Task not found` | `Task not found` | Pass |
| T5 | R3, N2 | `edit -1 X` | Negative number | `Task not found` | `Task not found` | Pass |
| T6 | R3, N2 | `edit abc X` | Not a number | `Please enter a valid task number` | `Please enter a valid task number` | Pass |
| T7 | R3, N2 | `edit` | No number | `Please enter a valid task number` | `Please enter a valid task number` | Pass |
| T8 | R3, N2 | `edit 1` | No description | `Description cannot be empty` | `Description cannot be empty` | Pass |
| T9 | R3, N2 | `edit 1` followed by spaces | Description with only spaces | `Description cannot be empty` | `Description cannot be empty` | Pass |
| T10 | R3, N2 | `edit 99` | Number is checked before the description | `Task not found` | `Task not found` | Pass |
| T11 | R3 | `list` | Wrong input changed nothing | `1. Buy bread`, `2. Finish homework`, `3. Read novel` | `1. Buy bread`, `2. Finish homework`, `3. Read novel` | Pass |

### Delete a Task (R4), tested by Nicholaus

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T12 | R4, N2 | `delete 0` | One below the first number | `Task not found` | `Task not found` | Pass |
| T13 | R4, N2 | `delete 4` | One after the last number | `Task not found` | `Task not found` | Pass |
| T14 | R4, N2 | `delete 99999999999999999999` | Very large number | `Task not found` | `Task not found` | Pass |
| T15 | R4, N2 | `delete abc` | Not a number | `Please enter a valid task number` | `Please enter a valid task number` | Pass |
| T16 | R4, N2 | `delete` | No number | `Please enter a valid task number` | `Please enter a valid task number` | Pass |
| T17 | R4, N2 | `delete 1 abc` | Extra text after the number | `Please enter a valid task number` | `Please enter a valid task number` | Pass |
| T18 | R4, N2 | `delete 2.5` | Not a whole number | `Please enter a valid task number` | `Please enter a valid task number` | Pass |
| T19 | R4 | `delete 3` | Last number | `Task 3 deleted: Read book` | `Task 3 deleted: Read book` | Pass |
| T20 | R4 | `list` | Wrong input deleted nothing | `1. Buy milk`, `2. Finish homework` | `1. Buy milk`, `2. Finish homework` | Pass |
| T21 | R4 | `delete 1` | First number | `Task 1 deleted: Buy milk` | `Task 1 deleted: Buy milk` | Pass |
| T22 | R4 | `list` | Tasks after a deleted task move up by one | `1. Finish homework` | `1. Finish homework` | Pass |
| T23 | R4 | `delete 1` | Delete the only task | `Task 1 deleted: Finish homework` | `Task 1 deleted: Finish homework` | Pass |
| T24 | R4 | `list` | The list is now empty | `No tasks yet` | `No tasks yet` | Pass |
| T25 | R4, N2 | `delete 1` | Delete from an empty list | `Task not found` | `Task not found` | Pass |

### Save and Load Tasks (R5), tested by Nicholaus

These tests do not use the three starting tasks. The "Before" column says what
`src/tasks.json` holds when the app starts. "Restart" means `exit`, then
`python src/todo.py` again.

| ID | Req | Before | Input | What it checks | Expected | Actual | Result |
|----|-----|--------|-------|----------------|----------|--------|--------|
| T26 | R5 | No `tasks.json` | `list` | First run, no file yet | `No tasks yet`, no warning | `No tasks yet`, no warning | Pass |
| T27 | R5 | From T26 | `add Buy milk`, `add Finish homework`, `add Read book`, restart, `list` | Added tasks are saved | `1. Buy milk`, `2. Finish homework`, `3. Read book` | `1. Buy milk`, `2. Finish homework`, `3. Read book` | Pass |
| T28 | R5 | From T27 | `edit 2 Finish lab report`, `delete 1`, restart, `list` | Edits and deletes are saved | `1. Finish lab report`, `2. Read book` | `1. Finish lab report`, `2. Read book` | Pass |
| T29 | R5 | No `tasks.json` | `add Belajar KPPL ✓ café`, restart, `list` | Non-English characters (UTF-8) | `1. Belajar KPPL ✓ café` | `1. Belajar KPPL ✓ café` | Pass |
| T30 | R5, N2 | `{bad` (not valid JSON) | Start the app, `list` | Corrupted file | Corrupted file warning, then `No tasks yet`; `tasks.json.bak` holds `{bad` | Corrupted file warning, then `No tasks yet`; `tasks.json.bak` holds `{bad` | Pass |
| T31 | R5, N2 | From T30 | `add Buy milk`, restart, `list` | A new file is made and the backup is kept | `1. Buy milk`; `tasks.json.bak` still holds `{bad` | `1. Buy milk`; `tasks.json.bak` still holds `{bad` | Pass |
| T32 | R5, N2 | `[{"description": 5}]` | Start the app, `list` | Description is not text | Corrupted file warning, then `No tasks yet` | Corrupted file warning, then `No tasks yet` | Pass |
| T33 | R5, N2 | `{"description": "Buy milk"}` | Start the app, `list` | File is not a list | Corrupted file warning, then `No tasks yet` | Corrupted file warning, then `No tasks yet` | Pass |
| T34 | R5, N2 | Read-only file with `Buy milk` | `add Read book` | Save fails on add | `Error: Could not save tasks to file` | `Error: Could not save tasks to file` | Pass |
| T35 | R5, N2 | From T34 | `edit 1 Buy bread` | Save fails on edit | `Error: Could not save tasks to file` | `Error: Could not save tasks to file` | Pass |
| T36 | R5, N2 | From T35 | `delete 1` | Save fails on delete | `Error: Could not save tasks to file` | `Error: Could not save tasks to file` | Pass |
| T37 | R5, N2 | From T36 | `list` | The failed changes were undone | `1. Buy milk` | `1. Buy milk` | Pass |

The corrupted file warning is:
`Warning: Could not read tasks.json. It was renamed to tasks.json.bak. Starting with an empty list`

### Python Version and Packages (N1), tested by Nicholaus

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T38 | N1 | New clone of the repository, no `pip install`, then `python src/todo.py`, `add Buy milk`, `list`, `exit` | Runs with only the standard library | The app starts and every command works | Works on Python 3.12.10 and 3.13.0; `todo.py` only imports `json` and `pathlib` | Pass |

Python 3.10 and 3.11 were not installed on the Run 1 computer, so Run 1 did not
use them. Run 2 used Python 3.11.1 and 3.14.7 on Windows 11; 3.10 was still not
installed. The code uses no feature newer than Python 3.9.

### Add a Task (R1), tested by Garda

These tests start with an empty `src/tasks.json` (no tasks yet).

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T39 | R1 | `add Buy milk` | Add first task to empty list | `Task 1 added: Buy milk` | `Task 1 added: Buy milk` | Pass |
| T40 | R1 | `add Finish homework` | Add second task (number increments) | `Task 2 added: Finish homework` | `Task 2 added: Finish homework` | Pass |
| T41 | R1 | `add   Read book   ` | Leading and trailing spaces are trimmed | `Task 3 added: Read book` | `Task 3 added: Read book` | Pass |
| T42 | R1, N2 | `add` | Missing description | `Description cannot be empty` | `Description cannot be empty` | Pass |
| T43 | R1, N2 | `add    ` | Description with only spaces | `Description cannot be empty` | `Description cannot be empty` | Pass |
| T44 | R1 | `list` | Valid tasks were added and wrong inputs were ignored | `1. Buy milk`, `2. Finish homework`, `3. Read book` | `1. Buy milk`, `2. Finish homework`, `3. Read book` | Pass |

### Show the List of Tasks (R2), tested by Garda

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T45 | R2 | `list` (with 0 tasks) | Empty task list message | `No tasks yet` | `No tasks yet` | Pass |
| T46 | R2 | `list` (with 3 tasks) | Shows all tasks numbered from 1 | `1. Buy milk`, `2. Finish homework`, `3. Read book` | `1. Buy milk`, `2. Finish homework`, `3. Read book` | Pass |
| T47 | R2 | `list extra text` | Extra text after `list` is ignored | `1. Buy milk`, `2. Finish homework`, `3. Read book` | `1. Buy milk`, `2. Finish homework`, `3. Read book` | Pass |

### Main Loop and General Commands (N2), tested by Garda

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T48 | N2 | `ADD Call mom` and `LIST` | Commands are not case-sensitive | `Task 1 added: Call mom`, then `1. Call mom` | `Task 1 added: Call mom`, then `1. Call mom` | Pass |
| T49 | N2 | (Press Enter / spaces only) | Blank line shows prompt again with no message | Prompt `> ` shown again, no error | Prompt `> ` shown again, no error | Pass |
| T50 | N2 | `hello` | Unknown command | `Unknown command. Commands: add, list, edit, delete, exit` | `Unknown command. Commands: add, list, edit, delete, exit` | Pass |
| T51 | N2 | `exit` | Normal exit command | `Bye!` and app closes cleanly | `Bye!` and app closes cleanly | Pass |
| T52 | N2 | `Ctrl+C` | Keyboard interrupt closes cleanly without crash | `Bye!` and app closes without traceback | `Bye!` and app closes without traceback | Pass |

## Test Cases (Run 2)

Run 2 adds the cases for behaviour in `04_design.md` that Run 1 did not check:
replacing an older backup, a task that is not an object, the shape of the saved
file, a different starting folder, and `exit` with extra text. Run 2 was done by
Garda on 2026-12-13, with the same `src/todo.py` as Run 1 (identical to commit
`dfb63f6`), on Windows 11, using Python 3.11.1 and 3.14.7, run as
`python src/todo.py`.

All 52 Run 1 cases were run again in both Python versions and printed the same
output as in Run 1, so they are not repeated here.

### Backup and File Structure (R5, N2)

These tests do not use the three starting tasks. "Before" says what the files
hold when the app starts.

| ID | Req | Before | Input | What it checks | Expected | Actual | Result |
|----|-----|--------|-------|----------------|----------|--------|--------|
| T53 | R5, N2 | `tasks.json` holds `{bad`, `tasks.json.bak` holds `old backup` | Start the app, `list` | An older backup is replaced | Corrupted file warning, then `No tasks yet`; `tasks.json.bak` holds `{bad` | Corrupted file warning, then `No tasks yet`; `tasks.json.bak` holds `{bad` | Pass |
| T54 | R5, N2 | `[5]` | Start the app, `list` | A task is not an object | Corrupted file warning, then `No tasks yet` | Corrupted file warning, then `No tasks yet` | Pass |

### Saved File Format (R5)

T55 checks the file itself, not only the `list` output. It starts with no
`tasks.json`.

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T55 | R5 | `add Buy milk`, `add Belajar KPPL ✓ café`, `exit` | The saved file matches the design | `tasks.json` is a JSON array of two objects with only `description`, written with `indent=2` and UTF-8, so `café` is not escaped | `tasks.json` is a JSON array of two objects with only `description`, written with `indent=2` and UTF-8, so `café` is not escaped | Pass |

After T55, `src/tasks.json` holds:

```json
[
  {
    "description": "Buy milk"
  },
  {
    "description": "Belajar KPPL ✓ café"
  }
]
```

### Starting Folder (R5)

| ID | Req | Before | Input | What it checks | Expected | Actual | Result |
|----|-----|--------|-------|----------------|----------|--------|--------|
| T56 | R5 | `src/tasks.json` holds the three starting tasks | Start the app from the folder above the repository and from the home folder (`python repo/src/todo.py`), then `list` | The file next to `todo.py` is used, not one in the starting folder | `1. Buy milk`, `2. Finish homework`, `3. Read book` | `1. Buy milk`, `2. Finish homework`, `3. Read book` | Pass |

### Exit with Extra Text (N2)

| ID | Req | Input | What it checks | Expected | Actual | Result |
|----|-----|-------|----------------|----------|--------|--------|
| T57 | N2 | `exit please` | `exit` ignores extra text | `Bye!` and app closes cleanly | `Bye!` and app closes cleanly | Pass |

## Summary

57 test cases (`T1`–`T57`) covering all requirements (`R1`–`R5`, `N1`, `N2`).
Run 1: all 52 pass. Run 2: all 57 pass on Python 3.11.1 and 3.14.7.

