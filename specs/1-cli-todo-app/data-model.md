# Data Model: Command-Line Todo Application

## Core Entities

### Task
Represents a single todo item in the application.

**Fields:**
- `id` (integer): Unique identifier for the task, auto-incremented
- `title` (string): The task description/title provided by the user
- `completed` (boolean): Status indicating whether the task is completed (default: false)

**Validation Rules:**
- `id`: Must be a positive integer, unique within the task list
- `title`: Must not be empty or contain only whitespace
- `completed`: Must be a boolean value (true/false)

**State Transitions:**
- `incomplete` → `completed`: When user marks task as completed
- `completed` → `incomplete`: When user marks task as incomplete (if supported)

**Example:**
```python
{
    "id": 1,
    "title": "Buy groceries",
    "completed": false
}
```

## Collections

### TaskList
Represents the collection of all tasks in the application.

**Structure:**
- An in-memory list/array containing Task objects
- Maintains order of task creation (optional, but typical)

**Operations:**
- Add new task to the list
- Find task by ID
- Update task properties
- Remove task from the list
- List all tasks

## Relationships

### TaskList contains Tasks
- One-to-many relationship
- TaskList is the container for multiple Task entities
- Each Task has a unique ID within the TaskList
- TaskList provides methods to manipulate individual Tasks

## State Management

### Task Status
- `completed: false` - Task is pending/incomplete
- `completed: true` - Task has been completed

### Lifecycle
1. **Creation**: Task is created with `completed: false` by default
2. **Update**: Task title can be modified, status can be changed
3. **Completion**: Task status changes from `false` to `true`
4. **Deletion**: Task is removed from the TaskList

## Constraints

- Task IDs must be unique within the application session
- Task titles cannot be empty or contain only whitespace
- Task IDs are assigned sequentially starting from 1
- No external persistence - data exists only in memory during runtime