"""
Interactive Menu Interface for the Phase-1 Todo CLI Application.

This module implements the Main CLI Menu feature that provides an interactive
menu system for users to perform all Todo operations through numbered menu options (1-7).
The menu persists tasks in memory throughout the entire runtime session and provides
clear prompts, success messages, and error handling.
"""
import sys
import os

# Add the src directory to the Python path to allow absolute imports
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


class MainMenu:
    """
    Main CLI Menu interface for the Todo application.
    Provides an interactive menu system with numbered options (1-7).
    """

    def __init__(self):
        """Initialize the Main Menu with TaskService and CLIInterface."""
        self.task_service = TaskService()
        self.cli = CLIInterface(self.task_service)
        self.running = True

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("TODO APPLICATION - MAIN MENU")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("="*50)

    def get_user_choice(self):
        """
        Get and validate user menu selection.

        Returns:
            int: The user's menu choice (1-7) or None if invalid input
        """
        try:
            choice = input("Please select an option (1-7): ").strip()

            # Check if input is numeric
            if not choice.isdigit():
                print("Error: Please enter a number between 1 and 7.")
                return None

            choice_num = int(choice)

            # Validate range
            if choice_num < 1 or choice_num > 7:
                print("Error: Please enter a number between 1 and 7.")
                return None

            return choice_num

        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled. Exiting...")
            return 7  # Treat as exit choice

    def handle_add_task(self):
        """Handle the Add Task menu option."""
        print("\n--- Add Task ---")
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Task title cannot be empty.")
                return

            description_input = input("Enter task description (optional, press Enter to skip): ").strip()
            description = description_input if description_input else None

            # Use the CLI interface to add the task
            success = self.cli.add_task(title, description)
            if success:
                print("Task added successfully!")
            else:
                print("Failed to add task.")

        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_view_tasks(self):
        """Handle the View All Tasks menu option."""
        print("\n--- View All Tasks ---")
        success = self.cli.list_tasks()
        if not success:
            print("Error occurred while listing tasks.")

    def handle_update_task(self):
        """Handle the Update Task menu option."""
        print("\n--- Update Task ---")
        try:
            task_id = input("Enter the task ID to update: ").strip()
            if not task_id:
                print("Error: Task ID cannot be empty.")
                return

            # Convert string ID to integer
            try:
                task_id_int = int(task_id)
            except ValueError:
                print(f"Error: Task ID '{task_id}' is not a valid number.")
                return

            # Check if task exists
            task = self.task_service.get_task_by_id(task_id_int)
            if task is None:
                print(f"Error: Task with ID '{task_id}' not found.")
                return

            print(f"Current task: {task.title}")
            if task.description:
                print(f"Current description: {task.description}")

            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            new_title = new_title if new_title else None

            new_desc = input("Enter new description (or press Enter to keep current): ").strip()
            new_desc = new_desc if new_desc else None

            # Update only if user provided new values
            if new_title is None and new_desc is None:
                print("No changes provided. Task not updated.")
                return

            success = self.cli.update_task(task_id, new_title, new_desc)
            if success:
                print("Task updated successfully!")
            else:
                print("Failed to update task.")

        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_delete_task(self):
        """Handle the Delete Task menu option."""
        print("\n--- Delete Task ---")
        try:
            task_id = input("Enter the task ID to delete: ").strip()
            if not task_id:
                print("Error: Task ID cannot be empty.")
                return

            # Convert string ID to integer
            try:
                task_id_int = int(task_id)
            except ValueError:
                print(f"Error: Task ID '{task_id}' is not a valid number.")
                return

            success = self.cli.delete_task(task_id)
            if success:
                print("Task deleted successfully!")
            else:
                print("Failed to delete task.")

        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_mark_complete(self):
        """Handle the Mark Task Complete menu option."""
        print("\n--- Mark Task Complete ---")
        try:
            task_id = input("Enter the task ID to mark as complete: ").strip()
            if not task_id:
                print("Error: Task ID cannot be empty.")
                return

            # Convert string ID to integer
            try:
                task_id_int = int(task_id)
            except ValueError:
                print(f"Error: Task ID '{task_id}' is not a valid number.")
                return

            # Use CLI interface method which handles conversion properly
            success = self.cli.mark_task_complete(task_id)
            if not success:
                print(f"Error: Task with ID '{task_id}' not found.")

        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_mark_incomplete(self):
        """Handle the Mark Task Incomplete menu option."""
        print("\n--- Mark Task Incomplete ---")
        try:
            task_id = input("Enter the task ID to mark as incomplete: ").strip()
            if not task_id:
                print("Error: Task ID cannot be empty.")
                return

            # Convert string ID to integer
            try:
                task_id_int = int(task_id)
            except ValueError:
                print(f"Error: Task ID '{task_id}' is not a valid number.")
                return

            # Use CLI interface method which handles conversion properly
            success = self.cli.mark_task_incomplete(task_id)
            if not success:
                print(f"Error: Task with ID '{task_id}' not found.")

        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")

    def handle_exit(self):
        """Handle the Exit menu option."""
        print("\nThank you for using the Todo Application. Goodbye!")
        self.running = False

    def execute_choice(self, choice):
        """
        Execute the action corresponding to the user's choice.

        Args:
            choice (int): The user's menu choice (1-7)
        """
        if choice == 1:
            self.handle_add_task()
        elif choice == 2:
            self.handle_view_tasks()
        elif choice == 3:
            self.handle_update_task()
        elif choice == 4:
            self.handle_delete_task()
        elif choice == 5:
            self.handle_mark_complete()
        elif choice == 6:
            self.handle_mark_incomplete()
        elif choice == 7:
            self.handle_exit()

    def run(self):
        """Run the main menu loop."""
        print("Welcome to the Todo Application!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice is not None:
                self.execute_choice(choice)
            else:
                # Invalid input, continue the loop
                continue


def main():
    """Main entry point for the interactive menu."""
    menu = MainMenu()
    menu.run()


if __name__ == "__main__":
    main()