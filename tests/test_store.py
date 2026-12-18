from src.models import TaskItem
from src.store import TaskStore


def test_store_add_and_count():
    store = TaskStore()
    store.add(TaskItem(id="1", title="Write docs"))
    assert len(store.list_all()) == 1


def test_paginate_basic_functionality():
    store = TaskStore()
    items = [TaskItem(id=f"i{i}", title=f"Task {i}") for i in range(10)]
    for item in items:
        store.add(item)

    # Test page 1, size 3 (should get items 0, 1, 2)
    page1_slice = store.paginate(1, 3)
    assert len(page1_slice) == 3
    assert page1_slice[0].id == "i0"
    assert page1_slice[2].id == "i2"

    # Test page 2, size 3 (should get items 3, 4, 5)
    page2_slice = store.paginate(2, 3)
    assert len(page2_slice) == 3
    assert page2_slice[0].id == "i3"
    assert page2_slice[2].id == "i5"

    # Test last page (page 4, size 3, remaining 1 item)
    page4_slice = store.paginate(4, 3)
    assert len(page4_slice) == 1
    assert page4_slice[0].id == "i9"

    # Test requesting a page that doesn't exist (should return empty list)
    page10_slice = store.paginate(10, 3)
    assert len(page10_slice) == 0


def test_paginate_edge_cases():
    store = TaskStore()
    items = [TaskItem(id=f"i{i}", title=f"Task {i}") for i in range(5)]
    for item in items:
        store.add(item)

    # Test page 1, size 5 (all items)
    all_items = store.paginate(1, 5)
    assert len(all_items) == 5

    # Test page 5, size 1 (last item)
    last_item = store.paginate(5, 1)
    assert len(last_item) == 1
    assert last_item[0].id == "i4"


def test_paginate_input_validation():
    store = TaskStore()
    # Test page < 1
    with pytest.raises(ValueError, match="Page and page_size must be greater than or equal to 1"):
        store.paginate(0, 5)
    
    # Test page = 0
    with pytest.raises(ValueError, match="Page and page_size must be greater than or equal to 1"):
        store.paginate(0, 5)

    # Test page_size < 1
    with pytest.raises(ValueError, match="Page and page_size must be greater than or equal to 1"):
        store.paginate(1, 0)

    # Test page_size = 0
    with pytest.raises(ValueError, match="Page and page_size must be greater than or equal to 1"):
        store.paginate(1, 0)
