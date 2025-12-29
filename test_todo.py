#!/usr/bin/env python3
"""
Test script to demonstrate all Todo CLI functionality in a single run.
This creates an in-memory instance and tests all operations.
"""
from src.services.in_memory_task_repository import InMemoryTaskRepository
from src.services.task_service import TaskService
from src.cli.todo_cli import TodoCLI

def run_tests():
    print("=== Todo CLI Test Suite ===\n")
    
    # Initialize the application components
    task_repository = InMemoryTaskRepository()
    task_service = TaskService(task_repository)
    cli = TodoCLI(task_service)
    
    # Test 1: Add a task
    print("1. Testing ADD command:")
    cli.handle_add(["", "add", "Buy groceries", "Milk, bread, eggs"])
    print()
    
    # Test 2: Add another task
    print("2. Testing ADD command (second task):")
    cli.handle_add(["", "add", "Call mom"])
    print()
    
    # Test 3: List tasks
    print("3. Testing LIST command:")
    cli.handle_list()
    print()
    
    # Test 4: Update a task
    print("4. Testing UPDATE command:")
    cli.handle_update(["", "update", "1", "Buy food", "Milk, bread, eggs, fruits"])
    print()
    
    # Test 5: List tasks again to see update
    print("5. Testing LIST command (after update):")
    cli.handle_list()
    print()
    
    # Test 6: Mark a task as complete
    print("6. Testing COMPLETE command:")
    cli.handle_complete(["", "complete", "1"])
    print()
    
    # Test 7: List tasks again to see completion status
    print("7. Testing LIST command (after completion):")
    cli.handle_list()
    print()
    
    # Test 8: Delete a task
    print("8. Testing DELETE command:")
    cli.handle_delete(["", "delete", "2"])
    print()
    
    # Test 9: List tasks again to see deletion
    print("9. Testing LIST command (after deletion):")
    cli.handle_list()
    print()
    
    print("=== All tests completed successfully! ===")

if __name__ == "__main__":
    run_tests()