"""
Demo script for the Delete Task feature.
This demonstrates the complete functionality of the Delete Task feature.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def demo_delete_task_feature():
    """
    Demonstrate the Delete Task feature functionality.
    """
    print("=== Delete Task Feature Demo ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Demo 1: Add some tasks first
    print("Demo 1: Adding tasks to delete")
    task1 = task_service.add_task("Task to be deleted", "This task will be deleted")
    print(f"Added task with ID: {task1.id}")
    task2 = task_service.add_task("Another task", "This task will remain")
    print(f"Added task with ID: {task2.id}")
    task3 = task_service.add_task("Yet another task", "This task will also remain")
    print(f"Added task with ID: {task3.id}")
    print()

    # Demo 2: List all tasks before deletion
    print("Demo 2: Listing all tasks before deletion")
    cli.list_tasks()
    print()

    # Demo 3: Delete a task
    print("Demo 3: Deleting a task")
    cli.delete_task(task1.id)
    print()

    # Demo 4: List all tasks after deletion
    print("Demo 4: Listing all tasks after deletion")
    cli.list_tasks()
    print()

    # Demo 5: Try to delete a non-existent task (should fail)
    print("Demo 5: Attempting to delete a non-existent task (should fail)")
    cli.delete_task("non-existent-id")
    print()

    # Demo 6: Add another task and delete it
    print("Demo 6: Adding and deleting another task")
    task4 = task_service.add_task("Temporary task", "This will be deleted too")
    print(f"Added task with ID: {task4.id}")
    cli.delete_task(task4.id)
    print()

    # Demo 7: Final listing to show final state
    print("Demo 7: Final listing of all tasks")
    cli.list_tasks()
    print()

    print("=== Delete Task Feature Demo Complete ===")


if __name__ == "__main__":
    demo_delete_task_feature()