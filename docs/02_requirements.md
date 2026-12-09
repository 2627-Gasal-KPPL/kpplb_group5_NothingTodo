# Requirements: NothingToDo

This document lists what NothingToDo must do, based on the scope in
`01_plan.md`. Each requirement has an ID. The use cases (`03_use_case/`),
design (`04_design.md`), and test cases (`05_testing.md`) refer to these IDs.

Each requirement says **what** the app does, not how it is built, and can be
checked by at least one test. Wrong input is described later, in the use cases
and tests.

## What the App Must Do

| ID | Requirement |
|----|-------------|
| R1 | User can add a new task with a description |
| R2 | User can see a list of all tasks, each with its number |
| R3 | User can edit the description of a task by its number |
| R4 | User can delete a task by its number |
| R5 | Tasks are saved to a file and loaded again when the app starts |

## Other Requirements

| ID | Requirement |
|----|-------------|
| N1 | The app runs in a terminal with Python 3.10 or newer and needs no extra packages |
| N2 | When the user types something wrong, the app shows a clear message and does not crash |

## Coverage of the Plan

| Plan feature     | Requirement |
|------------------|-------------|
| 1. Add a task    | R1          |
| 2. Edit a task   | R3          |
| 3. Delete a task | R4          |
| 4. Show the list | R2          |
| All features     | R5, N1, N2  |

Out of scope (from the plan): user accounts, reminders/notifications, and a GUI
or web version.
