from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    """
    Represents a single todo task.
    Follows the domain rules specified in the constitution:
    - Has a unique integer ID (auto-incremented)
    - Has a title (required, non-empty)
    - Has an optional description
    - Has a completion status (complete or incomplete)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        if not self.title or not self.title.strip():
            raise ValueError("Task title must be non-empty")