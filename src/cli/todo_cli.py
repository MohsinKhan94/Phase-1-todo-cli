import sys
from typing import Optional
from src.services.task_service import TaskService

class TodoCLI:
    """
    Command-line interface for the Todo application.
    Handles user input/output only, following the constitution's principle that
    no business logic is allowed in the CLI layer.
    """
    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def run(self, args: list):
        """
        Main entry point for the CLI.
        """
        if len(args) < 2:
            self.show_usage()
            return

        command = args[1].lower()

        if command == "add":
            self.handle_add(args)
        elif command == "list":
            self.handle_list()
        elif command == "update":
            self.handle_update(args)
        elif command == "delete":
            self.handle_delete(args)
        elif command == "complete":
            self.handle_complete(args)
        else:
            self.show_usage()

    def show_usage(self):
        """
        Show usage instructions for invalid commands.
        """
        print("Usage: todo [add|list|update|delete|complete] [arguments]")
        print("Commands:")
        print("  todo add <title> [description]     - Add a new task")
        print("  todo list                          - List all tasks")
        print("  todo update <id> <title> [description] - Update an existing task")
        print("  todo delete <id>                   - Delete a task")
        print("  todo complete <id>                 - Toggle task completion status")

    def handle_add(self, args: list):
        """
        Handle the add command.
        """
        if len(args) < 3:
            print("Error: Missing title for add command")
            print("Usage: todo add <title> [description]")
            return

        title = args[2]
        description = " ".join(args[3:]) if len(args) > 3 else None

        try:
            task = self.task_service.add_task(title, description)
            print("Task added successfully.")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_list(self):
        """
        Handle the list command.
        """
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "Complete" if task.completed else "Incomplete"
            description = f" - {task.description}" if task.description else ""
            print(f"[{task.id}] {task.title} - {status}{description}")

    def handle_update(self, args: list):
        """
        Handle the update command.
        """
        if len(args) < 4:
            print("Error: Missing required arguments for update command")
            print("Usage: todo update <id> <title> [description]")
            return

        try:
            task_id = int(args[2])
        except ValueError:
            print("Error: Task ID must be a number")
            return

        title = args[3]
        description = " ".join(args[4:]) if len(args) > 4 else None

        try:
            updated_task = self.task_service.update_task(task_id, title, description)
            if updated_task:
                print("Task updated successfully.")
                print(f"ID: {updated_task.id}")
                print(f"Title: {updated_task.title}")
                print(f"Status: {'Complete' if updated_task.completed else 'Incomplete'}")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete(self, args: list):
        """
        Handle the delete command.
        """
        if len(args) < 3:
            print("Error: Missing task ID for delete command")
            print("Usage: todo delete <id>")
            return

        try:
            task_id = int(args[2])
        except ValueError:
            print("Error: Task ID must be a number")
            return

        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task with ID {task_id} deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found")

    def handle_complete(self, args: list):
        """
        Handle the complete command.
        """
        if len(args) < 3:
            print("Error: Missing task ID for complete command")
            print("Usage: todo complete <id>")
            return

        try:
            task_id = int(args[2])
        except ValueError:
            print("Error: Task ID must be a number")
            return

        task = self.task_service.toggle_task_completion(task_id)
        if task:
            status = "Complete" if task.completed else "Incomplete"
            print(f"Task {task_id} marked as {status}.")
        else:
            print(f"Error: Task with ID {task_id} not found")