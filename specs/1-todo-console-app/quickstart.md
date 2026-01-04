# Quickstart: Todo Console App

## Prerequisites
- Python 3.13 or higher
- No external dependencies required (uses standard library only)

## Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed and accessible

## Running the Application
1. Navigate to the project root directory
2. Execute: `python run.py` or `python -m src.todo_app.main`
3. The menu-driven interface will start and display available options

## Basic Usage
1. **Add Task**: Select option 1, enter title and description when prompted
2. **View Tasks**: Select option 2 to see all tasks with IDs and status
3. **Update Task**: Select option 3, enter task ID and new details
4. **Delete Task**: Select option 4, enter task ID to remove
5. **Toggle Completion**: Select option 5, enter task ID to mark complete/incomplete
6. **Exit**: Select option 6 to quit the application

## Example Workflow
```
Welcome to the Todo Console App!
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit

Enter your choice: 1
Enter task title: Buy groceries
Enter task description: Milk, bread, eggs
Task added successfully with ID: 1

Enter your choice: 2
ID: 1, Title: Buy groceries, Status: Pending
```

## Development
- Source code is located in `src/todo_app/`
- Tests are located in `tests/`
- Run tests with: `python -m unittest discover tests/`