# Use Cases: NothingToDo

This document describes the use cases for NothingToDo based on the requirements
in `02_requirements.md`. Each use case maps to one or more requirement IDs and
defines both normal behavior and error handling (`N2`).

## Actors

| Actor | Description |
|-------|-------------|
| User  | A student or terminal user who manages tasks through CLI commands |

## Use Case Diagram

![Use Case Diagram](use_case_diagram.png)

*(Editable source file: `use_case_diagram.drawio`)*

---

## Use Case Specifications

### UC1: Add Task
* **Requirements:** R1, R5, N2
* **Actor:** User
* **Description:** The user adds a new task with a text description to the task list.
* **Preconditions:** The NothingToDo application is running in the terminal.
* **Main Flow:**
  1. User enters the add command followed by a task description.
  2. System validates that the description is not empty.
  3. System appends the new task to the task list.
  4. System runs **UC6: Save Tasks** to persist the updated list to storage.
  5. System displays a confirmation message showing the added task.
* **Alternative / Exception Flows:**
  * **1a. Empty description (`N2`):** If the user enters the add command with no text or only whitespace, the system displays an error message explaining that the task description cannot be empty and does not add a task.
* **Postconditions:** The new task is stored in the task list and saved to the local storage file.

---

### UC2: View Task List
* **Requirements:** R2, N2
* **Actor:** User
* **Description:** The user views all current tasks along with their corresponding task numbers.
* **Preconditions:** The NothingToDo application is running in the terminal.
* **Main Flow:**
  1. User enters the list/view command.
  2. System retrieves the current list of tasks.
  3. System displays each task prefixed with its sequential number (starting from 1).
* **Alternative / Exception Flows:**
  * **2a. Empty task list:** If no tasks exist, the system displays a message indicating that the task list is currently empty.
* **Postconditions:** The task list is displayed in the terminal without modifying any data.

---

### UC3: Edit Task
* **Requirements:** R3, R5, N2
* **Actor:** User
* **Description:** The user updates the description of an existing task by specifying its task number.
* **Preconditions:** The NothingToDo application is running and at least one task exists.
* **Main Flow:**
  1. User enters the edit command with a task number and a new description.
  2. System validates that the task number is a valid integer within the current list range and that the new description is not empty.
  3. System replaces the selected task's description with the new description.
  4. System runs **UC6: Save Tasks** to persist the updated list to storage.
  5. System displays a confirmation message showing the updated task.
* **Alternative / Exception Flows:**
  * **2a. Non-numeric or missing task number (`N2`):** System displays an error message stating that a valid task number is required.
  * **2b. Task number out of range (`N2`):** If the number is less than 1 or greater than the total number of tasks (or the list is empty), the system displays an error message stating that the task number was not found.
  * **2c. Empty new description (`N2`):** System displays an error message stating that the new description cannot be empty.
* **Postconditions:** The selected task's description is updated and saved to the local storage file.

---

### UC4: Delete Task
* **Requirements:** R4, R5, N2
* **Actor:** User
* **Description:** The user removes an existing task from the list by specifying its task number.
* **Preconditions:** The NothingToDo application is running and at least one task exists.
* **Main Flow:**
  1. User enters the delete command with a task number.
  2. System validates that the task number is a valid integer within the current list range.
  3. System removes the selected task and shifts the numbering of subsequent tasks accordingly.
  4. System runs **UC6: Save Tasks** to persist the updated list to storage.
  5. System displays a confirmation message showing the deleted task.
* **Alternative / Exception Flows:**
  * **2a. Non-numeric or missing task number (`N2`):** System displays an error message stating that a valid task number is required.
  * **2b. Task number out of range (`N2`):** If the number is less than 1 or greater than the total number of tasks (or the list is empty), the system displays an error message stating that the task number was not found.
* **Postconditions:** The selected task is removed from the list and the updated list is saved to the local storage file.

---

### UC5: Load Tasks
* **Requirements:** R5, N1, N2
* **Actor:** User (triggered upon starting the application)
* **Description:** The system loads previously saved tasks from the local storage file when the application starts.
* **Preconditions:** The user launches the application via Python 3.10+ in the terminal.
* **Main Flow:**
  1. User starts the NothingToDo application in the terminal.
  2. System checks for the local task storage file.
  3. System reads and parses the stored tasks into memory.
  4. System prepares the prompt for user commands.
* **Alternative / Exception Flows:**
  * **2a. Storage file does not exist yet:** On first run, the system initializes an empty task list without crashing and creates the storage file when the first task is saved.
  * **3a. Corrupted or unreadable storage file (`N2`):** System displays a warning message, starts with an empty task list (or recovers safely), and does not crash.
* **Postconditions:** The application is ready to accept commands with existing tasks loaded into memory.

---

### UC6: Save Tasks
* **Requirements:** R5, N1, N2
* **Actor:** None (included by UC1, UC3, and UC4)
* **Description:** The system writes the current in-memory task list to the local storage file so data persists across sessions.
* **Preconditions:** A task has been added, edited, or deleted (`UC1`, `UC3`, or `UC4`).
* **Main Flow:**
  1. System serializes the current list of tasks.
  2. System writes the serialized data to the local storage file using Python's built-in file I/O.
* **Alternative / Exception Flows:**
  * **2a. File write permission or I/O error (`N2`):** System displays a clear error message informing the user that tasks could not be saved to disk and keeps running without crashing.
* **Postconditions:** The local storage file matches the current in-memory task list.

---

## General Invalid Input Handling (N2)

* **Unrecognized Command:** If the user enters an unknown command, the system displays a clear message stating that the command is invalid and hints at available commands without crashing.
* **Empty Input:** If the user presses `Enter` without typing anything, the system ignores the blank line and displays the prompt again.

---

## Traceability Matrix

| Requirement ID | Description | Covered By |
|----------------|-------------|------------|
| R1 | Add a new task with a description | UC1 |
| R2 | See a list of all tasks with numbers | UC2 |
| R3 | Edit a task description by number | UC3 |
| R4 | Delete a task by number | UC4 |
| R5 | Save tasks to file and load on startup | UC1, UC3, UC4, UC5, UC6 |
| N1 | Run in terminal with Python 3.10+ and standard library only | UC1–UC6 |
| N2 | Show clear message on wrong input without crashing | UC1–UC6, General Invalid Input Handling |