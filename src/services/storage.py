"""
Todo CLI Application - Storage Layer

This module implements the in-memory storage for tasks.
"""
import sys
import os
import inspect

# Add the parent directory to the path to import models
currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
sys.path.insert(0, parentdir)

from typing import Dict, List
from models.task import Task


class InMemoryStorage:
    """Manages in-memory storage for tasks using a dictionary."""

    def __init__(self):
        """Initialize the in-memory storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, task: Task) -> int:
        """
        Add a task to storage and assign it a unique ID.

        Args:
            task: The task to add

        Returns:
            The ID of the added task
        """
        task_id = self._next_id
        self._next_id += 1
        task.id = task_id
        self._tasks[task_id] = task
        return task_id

    def get_task(self, task_id: int) -> Task:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task with the given ID

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        return self._tasks[task_id]

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in storage.

        Returns:
            A list of all tasks
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, **updates) -> Task:
        """
        Update a task with the provided fields.

        Args:
            task_id: The ID of the task to update
            **updates: The fields to update

        Returns:
            The updated task

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]

        # Apply updates
        if 'title' in updates:
            task.title = updates['title']
        if 'description' in updates:
            task.description = updates['description']
        if 'completed' in updates:
            task.completed = updates['completed']

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def clear(self):
        """Clear all tasks from storage."""
        self._tasks.clear()
        self._next_id = 1

    def get_next_id(self) -> int:
        """
        Get the next available task ID without assigning it.

        Returns:
            The next available ID
        """
        return self._next_id

    def task_exists(self, task_id: int) -> bool:
        """
        Check if a task with the given ID exists.

        Args:
            task_id: The ID to check

        Returns:
            True if a task exists with the given ID, False otherwise
        """
        return task_id in self._tasks