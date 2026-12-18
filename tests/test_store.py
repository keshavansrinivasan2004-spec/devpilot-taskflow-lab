from src.models import TaskItem
from src.store import TaskStore


def test_store_add_and_count():
    store = TaskStore()
    store.add(TaskItem(id="1", title="Write docs"))
    assert len(store.list_all()) == 1
