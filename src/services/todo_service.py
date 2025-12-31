"""
TodoService class for managing todo operations.
"""

from typing import List, Optional
from src.models.task import Task
from src.lib import utils


class TodoService:
    """
    Core business logic for todo operations with in-memory storage.
    """

    def __init__(self):
        """
        Initialize the TodoService with an empty task list and next ID counter.
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str) -> Task:
        """
        Add a new task to the todo list.

        Args:
            title (str): The title/description of the task

        Returns:
            Task: The newly created task with a unique ID and incomplete status

        Raises:
            ValueError: If the title is empty or contains only whitespace
        """
        if not utils.validate_task_title(title):
            raise ValueError("Task title cannot be empty or contain only whitespace")

        task = Task(task_id=self.next_id, title=title.strip(), completed=False)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in the todo list.

        Returns:
            List[Task]: A list of all tasks
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id (int): The ID of the task to mark as completed

        Returns:
            bool: True if the task was found and updated, False otherwise

        Raises:
            ValueError: If the task with the given ID does not exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        task.completed = True
        return True

    def update_task(self, task_id: int, new_title: str) -> bool:
        """
        Update the title of an existing task.

        Args:
            task_id (int): The ID of the task to update
            new_title (str): The new title for the task

        Returns:
            bool: True if the task was found and updated, False otherwise

        Raises:
            ValueError: If the task with the given ID does not exist
            ValueError: If the new title is empty or contains only whitespace
        """
        if not utils.validate_new_task_title(new_title):
            raise ValueError("Task title cannot be empty or contain only whitespace")

        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        task.title = new_title.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the todo list.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was found and deleted, False otherwise

        Raises:
            ValueError: If the task with the given ID does not exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        self.tasks.remove(task)
        return True

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self.next_id