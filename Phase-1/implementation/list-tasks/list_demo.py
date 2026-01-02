"""
Demo script for the List Tasks feature.
This demonstrates the complete functionality of the List Tasks feature.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def demo_list_tasks_feature():
    """
    Demonstrate the List Tasks feature functionality.
    """
    print("=== List Tasks Feature Demo ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Demo 1: List tasks when there are no tasks
    print("Demo 1: Listing tasks when there are no tasks")
    cli.list_tasks()
    print()

    # Demo 2: Add some tasks
    print("Demo 2: Adding some tasks")
    cli.add_task("Complete the List Tasks feature")
    print()
    cli.add_task("Write documentation", "Create documentation for the List Tasks feature")
    print()
    cli.add_task("Test the list functionality")
    print()

    # Demo 3: List all tasks
    print("Demo 3: Listing all tasks")
    cli.list_tasks()
    print()

    # Demo 4: Add a completed task to show status
    print("Demo 4: Adding a completed task")
    completed_task = task_service.add_task("Completed task example", "This task is already done")
    # Manually mark as completed for demonstration
    completed_task.completed = True
    print("Added a completed task, now listing all tasks again:")
    cli.list_tasks()
    print()

    print("=== List Tasks Feature Demo Complete ===")


if __name__ == "__main__":
    demo_list_tasks_feature()