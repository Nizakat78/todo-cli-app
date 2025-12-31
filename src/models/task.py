"""
Task model representing a single todo item.
"""

from typing import Dict, Any


class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id (int): Unique identifier for the task, auto-incremented
        title (str): The task description/title provided by the user
        completed (bool): Status indicating whether the task is completed (default: False)
    """

    def __init__(self, task_id: int, title: str, completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): The task description/title
            completed (bool): Whether the task is completed (default: False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

        self.id = task_id
        self.title = title.strip()
        self.completed = completed

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the Task instance to a dictionary representation.

        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

    def __repr__(self) -> str:
        """
        String representation of the Task instance.

        Returns:
            str: String representation of the task
        """
        status = "completed" if self.completed else "incomplete"
        return f"Task(id={self.id}, title='{self.title}', status={status})"

    def __eq__(self, other) -> bool:
        """
        Check equality with another Task instance.

        Args:
            other: Another object to compare with

        Returns:
            bool: True if both tasks have the same attributes, False otherwise
        """
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.completed == other.completed)