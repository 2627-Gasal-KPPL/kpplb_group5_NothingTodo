# Project Plan: NothingToDo

## App
NothingToDo is a to-do list that runs in the terminal. The user types commands
to manage a list of tasks.

## Problem and Users
Students have many assignments and deadlines and often forget some of them.
NothingToDo is for students who use a laptop and want a quick way to write down,
change, and remove their tasks without opening a heavy app.

## Scope
Main features (details and IDs are written in `02_requirements.md`):

1. Add a task
2. Edit a task
3. Delete a task
4. Show the list of tasks

The list is saved to a file, so the tasks are still there when the app is opened
again.

Out of scope: user accounts, reminders/notifications, GUI or web version.

## SDLC Method
**Waterfall.** The app is small and the four features are clear from the
start, so we can finish each step once, in order:
Plan → Requirements → Use Case → Design → Code → Test.
Each step uses the result of the step before it. If a later step shows that an
earlier document is wrong, we update that document in the same change.

## Tools
| Need          | Tool                     |
|---------------|--------------------------|
| Language      | Python 3.10+             |
| Diagram       | draw.io                  |
| Documents     | Markdown on GitHub       |
| Version control | Git + GitHub           |

## Members and Tasks
Work is split evenly. Both members review each other's work, and both must be
able to explain the whole project.

| Member | NRP | GitHub | Tasks |
|--------|-----|--------|-------|
| Nicholaus Ardian Nugraha | 5025251147 | `niko051207` | Plan, requirements, design (commands), code (main loop, add, show list), test Garda's features, slides |
| Garda Putra Brahmantya   | 5025251133 | `FriedSandal` | Use case diagram and descriptions, design (data format), code (edit, delete, save and load), test Nicholaus's features, README, slides |

## Schedule
| Day | Date       | Step                   | Output                                 |
|-----|------------|------------------------|----------------------------------------|
| 1   | 8 Dec 2026 | Plan                   | `01_plan.md`, repository structure     |
| 2   | 9 Dec      | Requirements, Use Case | `02_requirements.md`, `03_use_case/`   |
| 3-4 | 10-11 Dec  | Design                 | `04_design.md`                         |
| 4-5 | 11-12 Dec  | Code                   | `src/todo.py`, `README.md`             |
| 6-7 | 13-14 Dec  | Test and fix           | `05_testing.md`                        |
| 7   | 14 Dec     | Slides and practice    | `slides.pdf`                           |
| 8   | 15 Dec     | Submit                 | Final check                            |

Updated on 11 Dec: the design took one day longer than first planned (10 Dec),
and the submit date and a step for the slides were added.
