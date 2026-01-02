"""
Task Service for the Todo application.
This module provides business logic for task operations.
"""
import sys
import os

# Add the src directory to the Python path to allow absolute imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.task import Task
from typing import List, Optional


class TaskService:
    """
    Service class for managing tasks.
    Handles creation, retrieval, updating, and deletion of tasks.
    """
    def __init__(self):
        """Initialize the TaskService with an empty in-memory collection."""
        self._tasks: List[Task] = []

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the collection.

        Args:
            title: Title of the task (required)
            description: Description of the task (optional)

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        # Validate input
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

        # Create a new task
        task = Task.create_task(title, description)

        # Add task to the collection
        self._tasks.append(task)

        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection.

        Returns:
            A list of all Task objects
        """
        return self._tasks.copy()

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: The unique identifier of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Update fields if provided, preserving completion status and ID
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty or whitespace-only")
            task.title = title.strip()

        if description is not None:
            task.description = description

        # Task ID and completion status are preserved during update

        return task

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete.

        Args:
            task_id: The unique identifier of the task to mark as complete

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Mark the task as complete
        task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete.

        Args:
            task_id: The unique identifier of the task to mark as incomplete

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Mark the task as incomplete
        task.completed = False
        return task

    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The unique identifier of the task to toggle

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Toggle the completion status
        task.completed = not task.completed
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def clear_all_tasks(self):
        """Clear all tasks from the collection."""
        self._tasks.clear()
        # Reset the ID counter in the task module to allow for new numbering after clearing
        import models.task
        models.task._task_id_counter = 0