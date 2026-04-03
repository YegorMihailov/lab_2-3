from typing import Iterator
from .task import Task

class TaskQueue:
    def __init__(self):
        self._tasks: list[Task] = []

    def add_task(self, task: Task):
        self._tasks.append(task)

    def __iter__(self) -> Iterator[Task]:
        return iter(self._tasks)
    
    def filter_by_status(self, status: str) -> Iterator[Task]:
        for task in self._tasks:
            if task.status == status:
                yield task
    
    def filter_by_priority(self, min_priority: int) -> Iterator[Task]:
        for task in self._tasks:
            if task.priority >= min_priority:
                yield task

    def __len__(self) -> int:
        return len(self._tasks)