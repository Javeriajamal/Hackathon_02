"""
Demo script for the Main CLI Menu feature.
This demonstrates the complete functionality of the interactive menu system.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def demo_main_menu():
    """
    Demonstrate the Main CLI Menu functionality.
    """
    print("=== Main CLI Menu Demo ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Demo 1: Show menu options
    print("Demo 1: Main Menu Options")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print()

    # Demo 2: Add some tasks
    print("Demo 2: Adding tasks via service")
    task1 = task_service.add_task("Demo Task 1", "This is the first demo task")
    print(f"Added task: {task1.title} (ID: {task1.id})")

    task2 = task_service.add_task("Demo Task 2", "This is the second demo task")
    print(f"Added task: {task2.title} (ID: {task2.id})")
    print()

    # Demo 3: List tasks
    print("Demo 3: Listing all tasks")
    cli.list_tasks()
    print()

    # Demo 4: Update a task
    print("Demo 4: Updating a task")
    cli.update_task(task1.id, "Updated Demo Task 1", "This task has been updated")
    print()

    # Demo 5: Mark a task as complete
    print("Demo 5: Marking a task as complete")
    task = task_service.mark_task_complete(task1.id)
    if task:
        print(f"Task '{task.title}' marked as complete!")
    print()

    # Demo 6: List tasks again to show changes
    print("Demo 6: Listing all tasks after updates")
    cli.list_tasks()
    print()

    # Demo 7: Mark a task as incomplete
    print("Demo 7: Marking a task as incomplete")
    task = task_service.mark_task_incomplete(task1.id)
    if task:
        print(f"Task '{task.title}' marked as incomplete!")
    print()

    # Demo 8: Final list
    print("Demo 8: Final listing")
    cli.list_tasks()
    print()

    # Demo 9: Delete a task
    print("Demo 9: Deleting a task")
    success = cli.delete_task(task2.id)
    if success:
        print("Task deleted successfully!")
    print()

    # Demo 10: Final list after deletion
    print("Demo 10: Final listing after deletion")
    cli.list_tasks()
    print()

    print("=== Main CLI Menu Demo Complete ===")


if __name__ == "__main__":
    demo_main_menu()