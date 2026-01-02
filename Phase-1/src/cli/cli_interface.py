"""
CLI Interface for the Todo application.
This module provides command-line interface for task management.
"""
import sys
import os

# Add the src directory to the Python path to allow absolute imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.task_service import TaskService
from typing import Optional


class CLIInterface:
    """
    Command-line interface for the Todo application.
    Handles user commands and provides feedback.
    """
    def __init__(self, task_service: TaskService):
        """
        Initialize the CLI interface.

        Args:
            task_service: The TaskService instance to use for task operations
        """
        self.task_service = task_service

    def add_task(self, title: str, description: Optional[str] = None) -> bool:
        """
        Add a new task via CLI command.

        Args:
            title: Title of the task (required)
            description: Description of the task (optional)

        Returns:
            True if task was added successfully, False otherwise
        """
        try:
            # Attempt to add the task
            task = self.task_service.add_task(title, description)

            # Provide success feedback
            print(f"Task added successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")

            return True

        except ValueError as e:
            # Handle validation errors
            print(f"Error: {e}")
            return False
        except Exception as e:
            # Handle other errors
            print(f"Error adding task: {e}")
            return False

    def run_add_command(self, args: list) -> bool:
        """
        Run the add command with command-line arguments.

        Args:
            args: List of command-line arguments (should contain title and optional description)

        Returns:
            True if successful, False otherwise
        """
        if not args:
            print("Error: Please provide a title for the task")
            print("Usage: add <title> [description]")
            return False

        title = args[0]
        description = args[1] if len(args) > 1 else None

        return self.add_task(title, description)

    def list_tasks(self) -> bool:
        """
        List all tasks in the collection.

        Returns:
            True if successful, False otherwise
        """
        try:
            tasks = self.task_service.get_all_tasks()

            if not tasks:
                print("No tasks found.")
                return True

            print(f"Found {len(tasks)} task(s):")
            print("-" * 50)

            for task in tasks:
                status = "X" if task.completed else "O"
                print(f"{status} [{task.id}] {task.title}")
                if task.description:
                    print(f"    Description: {task.description}")
                print()

            return True

        except Exception as e:
            print(f"Error listing tasks: {e}")
            return False

    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task via CLI command.

        Args:
            task_id: The unique identifier of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)

        Returns:
            True if task was updated successfully, False otherwise
        """
        try:
            # Convert string ID to integer
            task_id_int = int(task_id)

            # Attempt to update the task
            task = self.task_service.update_task(task_id_int, title=title, description=description)

            if task is None:
                print(f"Error: Task with ID '{task_id}' not found")
                return False

            # Provide success feedback
            print(f"Task updated successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")

            return True

        except ValueError as e:
            # Handle validation errors
            if "invalid literal" in str(e):
                print(f"Error: Task ID '{task_id}' is not a valid number")
                return False
            else:
                print(f"Error: {e}")
                return False
        except Exception as e:
            # Handle other errors
            print(f"Error updating task: {e}")
            return False

    def run_update_command(self, args: list) -> bool:
        """
        Run the update command with command-line arguments.

        Args:
            args: List of command-line arguments (should contain task_id, optional new title, and optional new description)

        Returns:
            True if successful, False otherwise
        """
        if len(args) < 2:
            print("Error: Please provide a task ID and at least one field to update")
            print("Usage: update <task_id> [new_title] [new_description]")
            return False

        task_id = args[0]
        title = args[1] if len(args) > 1 and args[1] != "" else None
        description = args[2] if len(args) > 2 else None

        # If title is an empty string placeholder, set it to None
        if title == "None":
            title = None

        return self.update_task(task_id, title, description)

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task via CLI command.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if task was deleted successfully, False otherwise
        """
        try:
            # Convert string ID to integer
            task_id_int = int(task_id)

            # Attempt to delete the task
            deleted = self.task_service.delete_task(task_id_int)

            if not deleted:
                print(f"Error: Task with ID '{task_id}' not found")
                return False

            # Provide success feedback
            print(f"Task with ID '{task_id}' deleted successfully!")
            return True

        except ValueError as e:
            # Handle invalid number conversion
            if "invalid literal" in str(e):
                print(f"Error: Task ID '{task_id}' is not a valid number")
                return False
            else:
                print(f"Error deleting task: {e}")
                return False
        except Exception as e:
            # Handle other errors
            print(f"Error deleting task: {e}")
            return False

    def run_delete_command(self, args: list) -> bool:
        """
        Run the delete command with command-line arguments.

        Args:
            args: List of command-line arguments (should contain task_id)

        Returns:
            True if successful, False otherwise
        """
        if len(args) < 1:
            print("Error: Please provide a task ID to delete")
            print("Usage: delete <task_id>")
            return False

        task_id = args[0]
        return self.delete_task(task_id)

    def mark_task_complete(self, task_id: str) -> bool:
        """
        Mark a task as complete via CLI command.

        Args:
            task_id: The unique identifier of the task to mark as complete

        Returns:
            True if task was marked successfully, False otherwise
        """
        try:
            # Convert string ID to integer
            task_id_int = int(task_id)

            # Attempt to mark the task as complete
            task = self.task_service.mark_task_complete(task_id_int)

            if task is None:
                print(f"Error: Task with ID '{task_id}' not found")
                return False

            # Provide success feedback
            print(f"Task marked as complete successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")

            return True

        except ValueError as e:
            # Handle invalid number conversion
            if "invalid literal" in str(e):
                print(f"Error: Task ID '{task_id}' is not a valid number")
                return False
            else:
                print(f"Error marking task as complete: {e}")
                return False
        except Exception as e:
            # Handle other errors
            print(f"Error marking task as complete: {e}")
            return False

    def mark_task_incomplete(self, task_id: str) -> bool:
        """
        Mark a task as incomplete via CLI command.

        Args:
            task_id: The unique identifier of the task to mark as incomplete

        Returns:
            True if task was marked successfully, False otherwise
        """
        try:
            # Convert string ID to integer
            task_id_int = int(task_id)

            # Attempt to mark the task as incomplete
            task = self.task_service.mark_task_incomplete(task_id_int)

            if task is None:
                print(f"Error: Task with ID '{task_id}' not found")
                return False

            # Provide success feedback
            print(f"Task marked as incomplete successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")

            return True

        except ValueError as e:
            # Handle invalid number conversion
            if "invalid literal" in str(e):
                print(f"Error: Task ID '{task_id}' is not a valid number")
                return False
            else:
                print(f"Error marking task as incomplete: {e}")
                return False
        except Exception as e:
            # Handle other errors
            print(f"Error marking task as incomplete: {e}")
            return False

    def toggle_task_status(self, task_id: str) -> bool:
        """
        Toggle the status of a task via CLI command.

        Args:
            task_id: The unique identifier of the task to toggle

        Returns:
            True if task status was toggled successfully, False otherwise
        """
        try:
            # Convert string ID to integer
            task_id_int = int(task_id)

            # Attempt to toggle the task status
            task = self.task_service.toggle_task_status(task_id_int)

            if task is None:
                print(f"Error: Task with ID '{task_id}' not found")
                return False

            # Provide success feedback
            status_text = "Complete" if task.completed else "Incomplete"
            print(f"Task status toggled successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {status_text}")

            return True

        except ValueError as e:
            # Handle invalid number conversion
            if "invalid literal" in str(e):
                print(f"Error: Task ID '{task_id}' is not a valid number")
                return False
            else:
                print(f"Error toggling task status: {e}")
                return False
        except Exception as e:
            # Handle other errors
            print(f"Error toggling task status: {e}")
            return False

    def run_complete_command(self, args: list) -> bool:
        """
        Run the complete command with command-line arguments.

        Args:
            args: List of command-line arguments (should contain task_id)

        Returns:
            True if successful, False otherwise
        """
        if len(args) < 1:
            print("Error: Please provide a task ID to mark as complete")
            print("Usage: complete <task_id>")
            return False

        task_id = args[0]
        return self.mark_task_complete(task_id)

    def run_incomplete_command(self, args: list) -> bool:
        """
        Run the incomplete command with command-line arguments.

        Args:
            args: List of command-line arguments (should contain task_id)

        Returns:
            True if successful, False otherwise
        """
        if len(args) < 1:
            print("Error: Please provide a task ID to mark as incomplete")
            print("Usage: incomplete <task_id>")
            return False

        task_id = args[0]
        return self.mark_task_incomplete(task_id)

    def run_toggle_command(self, args: list) -> bool:
        """
        Run the toggle command with command-line arguments.

        Args:
            args: List of command-line arguments (should contain task_id)

        Returns:
            True if successful, False otherwise
        """
        if len(args) < 1:
            print("Error: Please provide a task ID to toggle status")
            print("Usage: toggle <task_id>")
            return False

        task_id = args[0]
        return self.toggle_task_status(task_id)

    def show_help(self):
        """Show help information for available commands."""
        print("Todo CLI - Available Commands:")
        print("  add <title> [description]  - Add a new task")
        print("  list                       - List all tasks")
        print("  update <id> [title] [desc] - Update an existing task")
        print("  delete <id>                - Delete an existing task")
        print("  complete <id>              - Mark task as complete")
        print("  incomplete <id>            - Mark task as incomplete")
        print("  toggle <id>                - Toggle task status")
        print("  help                       - Show this help message")
        print("  exit                       - Exit the application")

    def run_command(self, command: str, args: list) -> bool:
        """
        Run a specific command.

        Args:
            command: The command to run
            args: Arguments for the command

        Returns:
            True if successful, False otherwise
        """
        if command == "add":
            return self.run_add_command(args)
        elif command == "list":
            return self.list_tasks()
        elif command == "update":
            return self.run_update_command(args)
        elif command == "delete":
            return self.run_delete_command(args)
        elif command == "complete":
            return self.run_complete_command(args)
        elif command == "incomplete":
            return self.run_incomplete_command(args)
        elif command == "toggle":
            return self.run_toggle_command(args)
        elif command == "help":
            self.show_help()
            return True
        else:
            print(f"Unknown command: {command}")
            print("Type 'help' for available commands.")
            return False