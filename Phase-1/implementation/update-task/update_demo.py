"""
Demo script for the Update Task feature.
This demonstrates the complete functionality of the Update Task feature.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def demo_update_task_feature():
    """
    Demonstrate the Update Task feature functionality.
    """
    print("=== Update Task Feature Demo ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Demo 1: Add some tasks first
    print("Demo 1: Adding tasks to update")
    task1 = task_service.add_task("Original Task Title", "Original description")
    print(f"Added task with ID: {task1.id}")
    print(f"Title: {task1.title}")
    print(f"Description: {task1.description}")
    print(f"Status: {'Complete' if task1.completed else 'Incomplete'}")
    print()

    task2 = task_service.add_task("Another Task", "Another description")
    print(f"Added task with ID: {task2.id}")
    print(f"Title: {task2.title}")
    print(f"Description: {task2.description}")
    print(f"Status: {'Complete' if task2.completed else 'Incomplete'}")
    print()

    # Demo 2: List all tasks before update
    print("Demo 2: Listing all tasks before update")
    cli.list_tasks()
    print()

    # Demo 3: Update task title only
    print("Demo 3: Updating task title only")
    cli.update_task(task1.id, "Updated Task Title")
    print()

    # Demo 4: List all tasks after title update
    print("Demo 4: Listing all tasks after title update")
    cli.list_tasks()
    print()

    # Demo 5: Update task description only
    print("Demo 5: Updating task description only")
    cli.update_task(task1.id, description="Updated description for the task")
    print()

    # Demo 6: List all tasks after description update
    print("Demo 6: Listing all tasks after description update")
    cli.list_tasks()
    print()

    # Demo 7: Update both title and description
    print("Demo 7: Updating both title and description")
    cli.update_task(task2.id, "Updated Both Title", "Updated both description")
    print()

    # Demo 8: List all tasks after both updates
    print("Demo 8: Listing all tasks after both updates")
    cli.list_tasks()
    print()

    # Demo 9: Try to update a non-existent task (should fail)
    print("Demo 9: Attempting to update a non-existent task (should fail)")
    cli.update_task("non-existent-id", "New Title")
    print()

    # Demo 10: Try to update with empty title (should fail)
    print("Demo 10: Attempting to update with empty title (should fail)")
    cli.update_task(task1.id, "")
    print()

    # Demo 11: Try to update with whitespace-only title (should fail)
    print("Demo 11: Attempting to update with whitespace-only title (should fail)")
    cli.update_task(task1.id, "   ")
    print()

    # Demo 12: Final listing to show final state
    print("Demo 12: Final listing of all tasks")
    cli.list_tasks()
    print()

    print("=== Update Task Feature Demo Complete ===")


if __name__ == "__main__":
    demo_update_task_feature()