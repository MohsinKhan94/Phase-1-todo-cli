import sys
import os
# Add the project root to the path so imports work correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.services.in_memory_task_repository import InMemoryTaskRepository
from src.services.task_service import TaskService
from src.cli.todo_cli import TodoCLI

def main():
    """
    Main entry point for the Todo CLI application.
    Supports both single command execution and interactive mode.
    """
    # Initialize the application following clean architecture principles:
    # 1. Create the in-memory repository (storage layer)
    task_repository = InMemoryTaskRepository()

    # 2. Create the service layer (business logic)
    task_service = TaskService(task_repository)

    # 3. Create the CLI layer (input/output only)
    cli = TodoCLI(task_service)

    # Check if we're in interactive mode
    if len(sys.argv) == 2 and sys.argv[1] == "interactive":
        # Start interactive mode
        print("Todo CLI - Interactive Mode (type 'exit' to quit)")
        while True:
            try:
                user_input = input("todo> ").strip()
                if user_input.lower() in ['exit', 'quit']:
                    break

                # Parse the input into arguments
                args = ['todo'] + user_input.split()
                cli.run(args)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break
    else:
        # Run single command mode
        cli.run(sys.argv)

if __name__ == "__main__":
    main()