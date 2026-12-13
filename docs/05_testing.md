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
