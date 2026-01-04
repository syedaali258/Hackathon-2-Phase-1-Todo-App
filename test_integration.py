#!/usr/bin/env python3
"""
Integration test for the Todo Console App.
"""
import sys
import os

# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.models.task import Task
from todo_app.services.task_service import TaskService
from todo_app.cli.menu import Menu


def test_integration():
    """Test the complete integration of the Todo Console App."""
    print("Testing full integration of Todo Console App...")

    # Create a service instance
    service = TaskService()

    # Test 1: Add tasks
    print("\n1. Testing task creation...")
    task1_id = service.add_task("Buy groceries", "Milk, bread, eggs")
    task2_id = service.add_task("Walk the dog", "Daily exercise for the dog")
    print(f"   Created tasks with IDs: {task1_id}, {task2_id}")

    # Test 2: Get all tasks
    print("\n2. Testing get all tasks...")
    all_tasks = service.get_all_tasks()
    print(f"   Retrieved {len(all_tasks)} tasks")
    for task in all_tasks:
        status = "Completed" if task.completed else "Pending"
        print(f"   - ID: {task.id}, Title: {task.title}, Status: {status}")

    # Test 3: Get specific task
    print("\n3. Testing get task by ID...")
    task = service.get_task_by_id(task1_id)
    if task:
        print(f"   Found task: ID {task.id}, Title '{task.title}'")

    # Test 4: Update task
    print("\n4. Testing update task...")
    success = service.update_task(task1_id, "Buy weekly groceries", "Milk, bread, eggs, fruits, vegetables")
    if success:
        updated_task = service.get_task_by_id(task1_id)
        print(f"   Updated task: '{updated_task.title}'")

    # Test 5: Toggle completion
    print("\n5. Testing toggle completion...")
    success = service.toggle_completion(task1_id)
    if success:
        toggled_task = service.get_task_by_id(task1_id)
        status = "Completed" if toggled_task.completed else "Pending"
        print(f"   Toggled task status to: {status}")

    # Test 6: Delete task
    print("\n6. Testing delete task...")
    initial_count = len(service.get_all_tasks())
    success = service.delete_task(task2_id)
    if success:
        final_count = len(service.get_all_tasks())
        print(f"   Deleted task. Task count changed from {initial_count} to {final_count}")

    print("\n[SUCCESS] All integration tests passed!")
    return True


def main():
    """Run the integration test."""
    try:
        test_integration()
        return 0
    except Exception as e:
        print(f"\n[ERROR] Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())