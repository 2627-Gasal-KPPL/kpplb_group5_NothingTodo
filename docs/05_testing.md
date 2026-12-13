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
