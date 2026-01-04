#!/usr/bin/env python3
"""
Basic test to verify the Todo Console App implementation.
"""
import sys
import os

# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.models.task import Task
from todo_app.services.task_service import TaskService


def test_task_creation():
    """Test that tasks can be created with proper validation."""
    print("Testing Task creation...")

    # Test valid task creation
    task = Task(id=1, title="Test Task", description="Test Description", completed=False)
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed == False
    print("[PASS] Valid task creation works")

    # Test validation - empty title
    try:
        Task(id=1, title="", description="Test")
        assert False, "Should have raised ValueError for empty title"
    except ValueError:
        print("[PASS] Validation works for empty title")

    # Test validation - title too long
    try:
        Task(id=1, title="x" * 501, description="Test")
        assert False, "Should have raised ValueError for long title"
    except ValueError:
        print("[PASS] Validation works for long title")

    # Test validation - negative ID
    try:
        Task(id=-1, title="Test", description="Test")
        assert False, "Should have raised ValueError for negative ID"
    except ValueError:
        print("[PASS] Validation works for negative ID")


def test_task_service():
    """Test that TaskService works properly."""
    print("\nTesting TaskService...")

    service = TaskService()

    # Test adding a task
    task_id = service.add_task("Test Task", "Test Description")
    assert task_id == 1
    print("[PASS] Task addition works")

    # Test getting all tasks
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Test Task"
    print("[PASS] Getting all tasks works")

    # Test getting task by ID
    task = service.get_task_by_id(1)
    assert task is not None
    assert task.title == "Test Task"
    print("[PASS] Getting task by ID works")

    # Test updating task
    success = service.update_task(1, "Updated Title", "Updated Description")
    assert success == True
    updated_task = service.get_task_by_id(1)
    assert updated_task.title == "Updated Title"
    print("[PASS] Task update works")

    # Test toggling completion
    original_status = updated_task.completed
    success = service.toggle_completion(1)
    assert success == True
    toggled_task = service.get_task_by_id(1)
    assert toggled_task.completed != original_status
    print("[PASS] Toggle completion works")

    # Test deleting task
    success = service.delete_task(1)
    assert success == True
    assert service.get_task_by_id(1) is None
    print("[PASS] Task deletion works")


def main():
    """Run all tests."""
    print("Running basic tests for Todo Console App...\n")

    try:
        test_task_creation()
        test_task_service()
        print("\n[SUCCESS] All tests passed! The Todo Console App is working correctly.")
    except Exception as e:
        print(f"\n[ERROR] Test failed with error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())