"""
Demo script for the Complete Task feature.
This demonstrates the complete functionality of the Complete Task feature.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def demo_complete_task_feature():
    """
    Demonstrate the Complete Task feature functionality.
    """
    print("=== Complete Task Feature Demo ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Demo 1: Add some tasks first
    print("Demo 1: Adding tasks to mark as complete")
    task1 = task_service.add_task("Task to be completed", "This task will be marked as complete")
    print(f"Added task with ID: {task1.id}")
    task2 = task_service.add_task("Another task", "This task will remain incomplete initially")
    print(f"Added task with ID: {task2.id}")
    task3 = task_service.add_task("Yet another task", "This will be completed and then toggled")
    print(f"Added task with ID: {task3.id}")
    print()

    # Demo 2: List all tasks before marking complete
    print("Demo 2: Listing all tasks before marking complete")
    cli.list_tasks()
    print()

    # Demo 3: Mark a task as complete
    print("Demo 3: Marking a task as complete")
    cli.mark_task_complete(task1.id)
    print()

    # Demo 4: List all tasks after marking complete
    print("Demo 4: Listing all tasks after marking complete")
    cli.list_tasks()
    print()

    # Demo 5: Try to mark a non-existent task (should fail)
    print("Demo 5: Attempting to mark a non-existent task (should fail)")
    cli.mark_task_complete("non-existent-id")
    print()

    # Demo 6: Mark a task as incomplete
    print("Demo 6: Marking the completed task as incomplete")
    cli.mark_task_incomplete(task1.id)
    print()

    # Demo 7: List all tasks after marking incomplete
    print("Demo 7: Listing all tasks after marking incomplete")
    cli.list_tasks()
    print()

    # Demo 8: Toggle task status (from incomplete to complete)
    print("Demo 8: Toggling task status (incomplete to complete)")
    cli.toggle_task_status(task1.id)
    print()

    # Demo 9: List all tasks after toggle
    print("Demo 9: Listing all tasks after toggle")
    cli.list_tasks()
    print()

    # Demo 10: Toggle task status again (from complete to incomplete)
    print("Demo 10: Toggling task status again (complete to incomplete)")
    cli.toggle_task_status(task1.id)
    print()

    # Demo 11: Final listing to show final state
    print("Demo 11: Final listing of all tasks")
    cli.list_tasks()
    print()

    print("=== Complete Task Feature Demo Complete ===")


if __name__ == "__main__":
    demo_complete_task_feature()