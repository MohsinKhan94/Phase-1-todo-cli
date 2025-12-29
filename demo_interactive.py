from src.services.in_memory_task_repository import InMemoryTaskRepository
from src.services.task_service import TaskService
from src.cli.todo_cli import TodoCLI

def demo_interactive_functionality():
    """
    Demonstrates the interactive functionality by simulating commands
    in a single execution with persistent state.
    """
    print("=== Todo CLI Interactive Mode Demo ===\n")
    
    # Initialize the application components (same as in main.py)
    task_repository = InMemoryTaskRepository()
    task_service = TaskService(task_repository)
    cli = TodoCLI(task_service)
    
    # Simulate the interactive commands
    print("todo> add \"Buy milk\"")
    cli.handle_add(["", "add", "Buy milk"])
    print()
    
    print("todo> add \"Call mom\"")
    cli.handle_add(["", "add", "Call mom"])
    print()
    
    print("todo> list")
    cli.handle_list()
    print()
    
    print("todo> complete 1")
    cli.handle_complete(["", "complete", "1"])
    print()
    
    print("todo> list")
    cli.handle_list()
    print()
    
    print("=== Demo completed ===")

if __name__ == "__main__":
    demo_interactive_functionality()