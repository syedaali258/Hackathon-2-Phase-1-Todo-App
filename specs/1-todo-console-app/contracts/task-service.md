# API Contracts: Todo Console App

## Task Service Interface

### Add Task
- **Method**: `add_task(title: str, description: str) -> int`
- **Input**: title (string, required), description (string, optional)
- **Output**: task ID (integer)
- **Errors**: ValueError if title is empty

### Get All Tasks
- **Method**: `get_all_tasks() -> List[Task]`
- **Input**: None
- **Output**: List of Task objects
- **Errors**: None

### Get Task by ID
- **Method**: `get_task_by_id(task_id: int) -> Optional[Task]`
- **Input**: task ID (integer)
- **Output**: Task object or None if not found
- **Errors**: None

### Update Task
- **Method**: `update_task(task_id: int, title: str = None, description: str = None) -> bool`
- **Input**: task ID (integer), new title (optional), new description (optional)
- **Output**: True if successful, False if task not found
- **Errors**: None

### Delete Task
- **Method**: `delete_task(task_id: int) -> bool`
- **Input**: task ID (integer)
- **Output**: True if successful, False if task not found
- **Errors**: None

### Toggle Completion
- **Method**: `toggle_completion(task_id: int) -> bool`
- **Input**: task ID (integer)
- **Output**: True if successful, False if task not found
- **Errors**: None

## Task Model Contract

### Properties
- `id`: integer, auto-incremented, unique
- `title`: string, required
- `description`: string, optional
- `completed`: boolean, default False

### Validation
- Title must be 1-500 characters
- Description must be 0-2000 characters
- ID must be positive integer