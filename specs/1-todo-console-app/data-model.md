# Data Model: Todo Console App

## Task Entity

**Definition**: Represents a todo item in the system

**Attributes**:
- `id`: integer (auto-incremented, unique identifier)
- `title`: string (required, task title)
- `description`: string (optional, task description)
- `completed`: boolean (default: False, completion status)

**Validation Rules**:
- `id` must be a positive integer
- `title` must not be empty or None
- `title` must be less than 500 characters
- `description` can be empty or None
- `description` must be less than 2000 characters
- `completed` must be a boolean value

**State Transitions**:
- New task: `completed` = False by default
- Completed: `completed` can be set to True
- Incomplete: `completed` can be set back to False

## Task List Entity

**Definition**: Collection of Task entities managed in memory

**Operations**:
- Add Task: Creates a new task with auto-incremented ID
- Get All Tasks: Returns all tasks in the collection
- Get Task by ID: Returns a specific task by its ID
- Update Task: Modifies title and/or description of a task
- Delete Task: Removes a task from the collection
- Toggle Completion: Changes the completion status of a task

**Constraints**:
- All operations must be thread-safe if needed in future
- Task IDs must remain unique within the collection
- No persistence - data is lost when application terminates