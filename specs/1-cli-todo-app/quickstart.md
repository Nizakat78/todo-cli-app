# Quickstart Guide: Command-Line Todo Application

## Getting Started

The Command-Line Todo Application is a Python-based CLI tool for managing todo tasks in memory. No installation required - just run the Python script directly.

## Prerequisites

- Python 3.8 or higher
- No additional packages required (uses only standard library)

## Running the Application

```bash
python todo_app.py <command> [arguments]
```

## Available Commands

### Add a Task
```bash
python todo_app.py add "Task title here"
```
Adds a new task to your todo list with a unique ID.

### List All Tasks
```bash
python todo_app.py list
# or
python todo_app.py ls
```
Displays all tasks with their IDs, titles, and completion status.

### Mark Task as Completed
```bash
python todo_app.py complete <task_id>
```
Marks the specified task as completed.

### Update Task Title
```bash
python todo_app.py update <task_id> "New title here"
```
Updates the title of an existing task.

### Delete a Task
```bash
python todo_app.py delete <task_id>
```
Removes the specified task from your todo list.

### Get Help
```bash
python todo_app.py help
# or
python todo_app.py --help
```
Shows help information and available commands.

## Example Workflow

```bash
# Add some tasks
python todo_app.py add "Buy groceries"
python todo_app.py add "Walk the dog"

# View all tasks
python todo_app.py list

# Mark a task as completed
python todo_app.py complete 1

# Update a task
python todo_app.py update 2 "Walk the cat"

# Delete a task
python todo_app.py delete 2

# View updated list
python todo_app.py list
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- Task IDs are assigned sequentially starting from 1
- The application validates all inputs and provides helpful error messages