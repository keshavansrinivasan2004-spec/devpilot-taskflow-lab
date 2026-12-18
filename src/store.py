from src.models import TaskItem


class TaskStore:
    """In-memory TaskItem repository with intentional pagination bug for DevPilot testing."""

    def __init__(self) -> None:
        self._items: list[TaskItem] = []

    def add(self, item: TaskItem) -> TaskItem:
        item.validate()
        self._items.append(item)
        return item

    def list_all(self) -> list[TaskItem]:
        return list(self._items)

    def paginate(self, page: int, page_size: int) -> list[TaskItem]:
        # Intentional off-by-one bug (0-based instead of 1-based) to test DevPilot bugfixing
        start = page * page_size
        return self._items[start : start + page_size]
