from typing import List, Optional
from src.models.task import Task
from src.services.task_repository import TaskRepository

class TaskService:
    """
    Application service that handles business logic for tasks.
    Follows the constitution's principle of having application services handle business logic.
    """
    def __init__(self, task_repository: TaskRepository):
        self.task_repository = task_repository

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the given title and optional description.
        The task will be marked as incomplete by default.
        """
        # Validate that title is not empty
        if not title or not title.strip():
            raise ValueError("Task title must be non-empty")
        
        # Create a new task with default incomplete status
        task = Task(id=0, title=title.strip(), description=description, completed=False)
        return self.task_repository.add_task(task)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        """
        return self.task_repository.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        """
        return self.task_repository.get_task_by_id(task_id)

    def update_task(self, task_id: int, title: str, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task with new title and description.
        """
        # Validate that title is not empty
        if not title or not title.strip():
            raise ValueError("Task title must be non-empty")
        
        # Check if the task exists
        existing_task = self.task_repository.get_task_by_id(task_id)
        if not existing_task:
            return None
        
        # Update the task
        updated_task = Task(
            id=task_id,
            title=title.strip(),
            description=description,
            completed=existing_task.completed  # Preserve completion status
        )
        
        return self.task_repository.update_task(updated_task)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        """
        return self.task_repository.delete_task(task_id)

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.
        """
        task = self.task_repository.get_task_by_id(task_id)
        if not task:
            return None
        
        # Toggle the completion status
        task.completed = not task.completed
        
        return self.task_repository.update_task(task)