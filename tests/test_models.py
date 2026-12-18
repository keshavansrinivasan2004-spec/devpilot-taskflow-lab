import pytest
from src.models import TaskItem


def test_task_validation_rejects_blank_title():
    item = TaskItem(id="1", title="   ")
    with pytest.raises(ValueError):
        item.validate()
