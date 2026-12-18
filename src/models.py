from dataclasses import dataclass


@dataclass
class TaskItem:
    """Represents a single TaskFlow item."""

    id: str
    title: str
    priority: int = 1
    completed: bool = False

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
