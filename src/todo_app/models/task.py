"""
Task model representing a todo item in the system.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo item with id, title, description, and completion status.

    Attributes:
        id: Unique integer identifier (auto-incremented)
        title: Required task title (1-500 characters)
        description: Optional task description (0-2000 characters)
        completed: Boolean completion status (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

        if len(self.title) > 500:
            raise ValueError("Task title must be less than 500 characters")

        if self.description and len(self.description) > 2000:
            raise ValueError("Task description must be less than 2000 characters")