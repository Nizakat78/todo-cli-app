# Todo CLI Application

A command-line todo application built with Python that supports basic todo operations with in-memory storage.

## Features

- Add new tasks
- List all tasks with status
- Mark tasks as completed
- Update task titles
- Delete tasks
- Command-line interface

## Usage

```bash
# Add a task
python3 todo_app.py add "Task title"

# List all tasks
python3 todo_app.py list

# Alternative list command
python3 todo_app.py ls

# Mark task as completed
python3 todo_app.py complete 1

# Update task title
python3 todo_app.py update 1 "New title"

# Delete a task
python3 todo_app.py delete 1
```

## Architecture

- **CLI Layer**: `src/cli/main.py` - Handles command parsing and user interaction
- **Service Layer**: `src/services/todo_service.py` - Business logic for todo operations
- **Model Layer**: `src/models/task.py` - Task data model
- **Utils**: `src/lib/utils.py` - Validation and utility functions

## Notes

- Data is stored in-memory only (no persistence between runs)
- Each execution starts with a fresh state
- Built following clean architecture principles