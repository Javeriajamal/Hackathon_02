"""
Demo script for the Add Task feature.
This demonstrates the complete functionality of the Add Task feature.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def demo_add_task_feature():
    """
    Demonstrate the Add Task feature functionality.
    """
    print("=== Add Task Feature Demo ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Demo 1: Add a task with title only
    print("Demo 1: Adding a task with title only")
    cli.add_task("Complete the Add Task feature")
    print()

    # Demo 2: Add a task with title and description
    print("Demo 2: Adding a task with title and description")
    cli.add_task("Write documentation", "Create documentation for the Add Task feature")
    print()

    # Demo 3: Try to add a task with empty title (should fail)
    print("Demo 3: Attempting to add a task with empty title (should fail)")
    cli.add_task("")
    print()

    # Demo 4: Try to add a task with whitespace-only title (should fail)
    print("Demo 4: Attempting to add a task with whitespace-only title (should fail)")
    cli.add_task("   ")
    print()

    # Demo 5: List all tasks
    print("Demo 5: Listing all tasks")
    cli.list_tasks()
    print()

    print("=== Add Task Feature Demo Complete ===")


if __name__ == "__main__":
    demo_add_task_feature()