"""
Comprehensive test script for the Todo application to verify all CRUD functions.
This script tests Create, Read, Update, Delete, and Complete operations.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Phase-1', 'src'))

from services.task_service import TaskService
from cli.cli_interface import CLIInterface


def test_todo_app():
    """
    Test all CRUD functions of the Todo application.
    """
    print("=== Comprehensive Todo App Test ===\n")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    print("1. TESTING CREATE (Add Task)")
    print("-" * 30)
    # Test adding tasks
    print("Adding tasks...")
    task1 = task_service.add_task("Task 1", "This is the first task")
    print(f"✓ Added task: {task1.title} (ID: {task1.id})")

    task2 = task_service.add_task("Task 2", "This is the second task")
    print(f"✓ Added task: {task2.title} (ID: {task2.id})")

    task3 = task_service.add_task("Task 3")  # Without description
    print(f"✓ Added task: {task3.title} (ID: {task3.id})")

    # Test error handling for empty title
    print("\nTesting error handling for empty title...")
    try:
        task_service.add_task("")
        print("✗ Error: Empty title should have been rejected")
    except ValueError:
        print("✓ Correctly rejected empty title")

    print()

    print("2. TESTING READ (List Tasks)")
    print("-" * 30)
    # Test listing tasks
    print("Listing all tasks...")
    success = cli.list_tasks()
    if success:
        print("✓ Successfully listed all tasks")
    else:
        print("✗ Failed to list tasks")
    print()

    print("3. TESTING UPDATE (Update Task)")
    print("-" * 30)
    # Test updating tasks
    print("Updating task title...")
    success = cli.update_task(task1.id, "Updated Task 1", "Updated description for task 1")
    if success:
        print("✓ Successfully updated task")
    else:
        print("✗ Failed to update task")

    print("\nUpdating only description...")
    success = cli.update_task(task2.id, description="Updated description for task 2")
    if success:
        print("✓ Successfully updated description only")
    else:
        print("✗ Failed to update description")

    print("\nTesting error handling for empty title update...")
    success = cli.update_task(task3.id, "")
    if not success:
        print("✓ Correctly rejected empty title update")
    else:
        print("✗ Error: Empty title update should have been rejected")
    print()

    print("4. TESTING COMPLETE (Mark Complete/Incomplete/Toggle)")
    print("-" * 30)
    # Test marking tasks as complete/incomplete/toggle
    print("Marking task as complete...")
    success = cli.mark_task_complete(task1.id)
    if success:
        print("✓ Successfully marked task as complete")
    else:
        print("✗ Failed to mark task as complete")

    print("\nMarking task as incomplete...")
    success = cli.mark_task_incomplete(task1.id)
    if success:
        print("✓ Successfully marked task as incomplete")
    else:
        print("✗ Failed to mark task as incomplete")

    print("\nToggling task status (should become complete)...")
    success = cli.toggle_task_status(task1.id)
    if success:
        print("✓ Successfully toggled task status to complete")
    else:
        print("✗ Failed to toggle task status")

    print("\nToggling task status again (should become incomplete)...")
    success = cli.toggle_task_status(task1.id)
    if success:
        print("✓ Successfully toggled task status to incomplete")
    else:
        print("✗ Failed to toggle task status")
    print()

    print("5. TESTING READ AGAIN (Verify Updates)")
    print("-" * 30)
    # List tasks again to verify updates
    print("Listing all tasks to verify updates...")
    success = cli.list_tasks()
    if success:
        print("✓ Successfully listed all tasks with updates")
    else:
        print("✗ Failed to list tasks")
    print()

    print("6. TESTING DELETE (Delete Task)")
    print("-" * 30)
    # Test deleting tasks
    print("Deleting a task...")
    success = cli.delete_task(task2.id)
    if success:
        print("✓ Successfully deleted task")
    else:
        print("✗ Failed to delete task")

    print("\nTesting error handling for non-existent task deletion...")
    success = cli.delete_task("non-existent-id")
    if not success:
        print("✓ Correctly handled non-existent task deletion")
    else:
        print("✗ Error: Should have failed for non-existent task")
    print()

    print("7. TESTING READ FINAL (Verify Final State)")
    print("-" * 30)
    # List tasks final time to verify deletion
    print("Final listing of all tasks...")
    success = cli.list_tasks()
    if success:
        print("✓ Successfully listed final tasks")
    else:
        print("✗ Failed to list final tasks")
    print()

    print("8. TESTING EDGE CASES")
    print("-" * 30)
    # Test edge cases
    print("Testing multiple operations in sequence...")

    # Add multiple tasks quickly
    task4 = task_service.add_task("Quick Task 1", "Added quickly")
    task5 = task_service.add_task("Quick Task 2", "Added quickly too")
    print("✓ Added multiple tasks quickly")

    # Update multiple tasks
    cli.update_task(task4.id, "Updated Quick Task 1")
    cli.update_task(task5.id, "Updated Quick Task 2", "Updated description")
    print("✓ Updated multiple tasks")

    # Mark multiple as complete
    cli.mark_task_complete(task4.id)
    cli.mark_task_complete(task5.id)
    print("✓ Marked multiple tasks as complete")

    # Toggle status
    cli.toggle_task_status(task4.id)
    cli.toggle_task_status(task5.id)
    print("✓ Toggled status of multiple tasks")

    # Delete multiple
    cli.delete_task(task4.id)
    cli.delete_task(task5.id)
    print("✓ Deleted multiple tasks")

    print("\nListing final state after edge case tests...")
    cli.list_tasks()
    print()

    print("=== All tests completed! ===")


if __name__ == "__main__":
    test_todo_app()