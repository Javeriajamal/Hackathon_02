"""
Task model for the Todo application.
This module defines the Task class with validation and default values.
"""
from dataclasses import dataclass
from typing import Optional

# Global counter for generating incremental IDs
_task_id_counter = 0


def _generate_next_id():
    """Generate the next incremental task ID."""
    global _task_id_counter
    _task_id_counter += 1
    return _task_id_counter


@dataclass
class Task:
    """
    Represents a unit of work to be completed.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Description of the task (optional)
        completed: Completion status (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

    @classmethod
    def create_task(cls, title: str, description: Optional[str] = None) -> 'Task':
        """
        Create a new task with a unique ID and default incomplete status.

        Args:
            title: Title of the task (required)
            description: Description of the task (optional)

        Returns:
            A new Task instance

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

        return cls(
            id=_generate_next_id(),
            title=title.strip(),
            description=description,
            completed=False
        )