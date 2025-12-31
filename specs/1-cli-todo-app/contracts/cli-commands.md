# CLI Command Contracts: Todo Application

## Command Structure

All commands follow the pattern: `python todo_app.py <command> [arguments]`

## Command Definitions

### 1. Add Task
- **Command**: `add <title>`
- **Description**: Adds a new task to the todo list
- **Input**:
  - `title` (string): The task title/description (required)
- **Output**:
  - Success: "Task added successfully with ID: <id>"
  - Error: Appropriate error message to stderr
- **Preconditions**:
  - Title must not be empty or contain only whitespace
- **Postconditions**:
  - New task added to the task list with unique ID
  - Task status is 'incomplete' by default
- **Error Cases**:
  - Empty title: "Error: Task title cannot be empty"

### 2. List Tasks
- **Command**: `list` or `ls`
- **Description**: Displays all tasks with their status
- **Input**: None
- **Output**:
  - Success: Formatted list of all tasks with ID, title, and status
  - Example format:
    ```
    ID  | Title              | Status
    ----|--------------------|--------
    1   | Buy groceries      | [ ]
    2   | Walk the dog       | [x]
    ```
  - If no tasks: "No tasks in the list"
- **Preconditions**: None
- **Postconditions**: None
- **Error Cases**: None (always succeeds)

### 3. Complete Task
- **Command**: `complete <id>`
- **Description**: Marks a task as completed
- **Input**:
  - `id` (integer): The task identifier (required)
- **Output**:
  - Success: "Task <id> marked as completed"
  - Error: Appropriate error message to stderr
- **Preconditions**:
  - Task with given ID must exist
- **Postconditions**:
  - Task status changed to 'completed'
- **Error Cases**:
  - Invalid ID: "Error: Task with ID <id> does not exist"
  - Non-integer ID: "Error: Task ID must be a number"

### 4. Update Task
- **Command**: `update <id> <new_title>`
- **Description**: Updates the title of an existing task
- **Input**:
  - `id` (integer): The task identifier (required)
  - `new_title` (string): The new task title (required)
- **Output**:
  - Success: "Task <id> updated successfully"
  - Error: Appropriate error message to stderr
- **Preconditions**:
  - Task with given ID must exist
  - New title must not be empty or contain only whitespace
- **Postconditions**:
  - Task title updated to new value
- **Error Cases**:
  - Invalid ID: "Error: Task with ID <id> does not exist"
  - Empty new title: "Error: Task title cannot be empty"
  - Non-integer ID: "Error: Task ID must be a number"

### 5. Delete Task
- **Command**: `delete <id>`
- **Description**: Removes a task from the todo list
- **Input**:
  - `id` (integer): The task identifier (required)
- **Output**:
  - Success: "Task <id> deleted successfully"
  - Error: Appropriate error message to stderr
- **Preconditions**:
  - Task with given ID must exist
- **Postconditions**:
  - Task removed from the task list
- **Error Cases**:
  - Invalid ID: "Error: Task with ID <id> does not exist"
  - Non-integer ID: "Error: Task ID must be a number"

## Common Error Handling

### Input Validation
- Invalid command: "Error: Unknown command '<command>'. Use 'help' for available commands."
- Missing arguments: "Error: Missing required arguments for '<command>'. Use 'help' for usage."
- Invalid argument type: "Error: Invalid argument type for '<command>'."

### Exit Codes
- 0: Success
- 1: General error
- 2: Usage error (invalid command or arguments)

## Help Command
- **Command**: `help` or `--help` or `-h`
- **Description**: Displays help information and available commands
- **Input**: None
- **Output**: Help text showing all available commands and their usage