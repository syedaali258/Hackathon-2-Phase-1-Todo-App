"""
TaskService providing business logic for task operations.
"""
from typing import List, Optional
from src.todo_app.models.task import Task


class TaskService:
    """
    Service class to handle all task-related operations with in-memory storage.
    """
    def __init__(self):
        """Initialize the service with an empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> int:
        """
        Add a new task with auto-incremented ID.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            int: The ID of the newly created task

        Raises:
            ValueError: If title is empty or invalid
        """
        # This will validate the task when it's created
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )

        self._tasks.append(task)
        task_id = self._next_id
        self._next_id += 1

        return task_id

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List[Task]: All tasks in the system
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The task with the given ID, or None if not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update task title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            bool: True if task was updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Prepare updated values
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description

        # Create a new task object with updated values (this will trigger validation)
        updated_task = Task(
            id=task.id,
            title=new_title,
            description=new_description,
            completed=task.completed
        )

        # Update the task in the list
        index = self._tasks.index(task)
        self._tasks[index] = updated_task

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            bool: True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self._tasks.remove(task)
        return True

    def toggle_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            bool: True if task status was toggled, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = not task.completed
        return True