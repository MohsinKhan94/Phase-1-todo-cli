from typing import List, Optional
from src.models.task import Task

class TaskRepository:
    """
    Abstract interface for task storage/retrieval.
    This follows the constitution's principle of abstracting storage behind a repository.
    """
    def add_task(self, task: Task) -> Task:
        raise NotImplementedError

    def get_all_tasks(self) -> List[Task]:
        raise NotImplementedError

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        raise NotImplementedError

    def update_task(self, task: Task) -> Optional[Task]:
        raise NotImplementedError

    def delete_task(self, task_id: int) -> bool:
        raise NotImplementedError