from typing import List, Optional
from src.models.task import Task
from src.services.task_repository import TaskRepository

class InMemoryTaskRepository(TaskRepository):
    """
    In-memory implementation of TaskRepository.
    Follows the constitution's requirement for in-memory storage only.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, task: Task) -> Task:
        # Assign a unique ID to the task
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task: Task) -> Optional[Task]:
        for i, existing_task in enumerate(self._tasks):
            if existing_task.id == task.id:
                self._tasks[i] = task
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False