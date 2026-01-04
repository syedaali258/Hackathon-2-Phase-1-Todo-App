"""
Menu interface for the Todo Console App.
"""
from typing import Optional
from src.todo_app.services.task_service import TaskService


class Menu:
    """
    Console menu interface for the Todo Console App.
    """
    def __init__(self):
        """Initialize the menu with a task service."""
        self.task_service = TaskService()

    def run(self):
        """Main menu loop to handle user interactions."""
        while True:
            self._display_menu()
            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self._add_task()
            elif choice == "2":
                self._view_tasks()
            elif choice == "3":
                self._update_task()
            elif choice == "4":
                self._delete_task()
            elif choice == "5":
                self._toggle_task_completion()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1-6.")

    def _display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("TODO CONSOLE APP")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Completion")
        print("6. Exit")
        print("="*40)

    def _add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")

        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Task title cannot be empty.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:  # If description is empty, set to None
            description = None

        try:
            task_id = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error: {e}")

    def _view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- View All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Title':<20} {'Status':<10}")
        print("-" * 36)
        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"{task.id:<4} {task.title[:17]:<20} {status:<10}")

    def _update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")

        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {existing_task.title}")

        new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
        if not new_title:  # If empty, keep the existing title
            new_title = None

        new_description = input(f"Enter new description (current: '{existing_task.description or 'None'}', press Enter to keep current): ").strip()
        if not new_description:  # If empty, keep the existing description or None
            new_description = None

        # If user entered 'None' literally, treat it as None
        if new_description and new_description.lower() == 'none':
            new_description = None

        success = self.task_service.update_task(task_id, new_title, new_description)
        if success:
            print("Task updated successfully.")
        else:
            print("Error: Failed to update task.")

    def _delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")

        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Confirm deletion
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{existing_task.title}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            success = self.task_service.delete_task(task_id)
            if success:
                print("Task deleted successfully.")
            else:
                print("Error: Failed to delete task.")
        else:
            print("Deletion cancelled.")

    def _toggle_task_completion(self):
        """Handle toggling task completion status."""
        print("\n--- Toggle Task Completion ---")

        try:
            task_id_input = input("Enter task ID to toggle: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        success = self.task_service.toggle_completion(task_id)
        if success:
            new_status = "completed" if existing_task.completed else "pending"
            print(f"Task status updated to {new_status}.")
        else:
            print("Error: Failed to toggle task status.")