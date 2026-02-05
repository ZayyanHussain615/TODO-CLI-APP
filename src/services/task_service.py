"""
Todo CLI Application - Task Service

This module provides business logic for managing tasks.
"""
import sys
import os
import inspect

# Add the parent directory to the path to import models
currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
sys.path.insert(0, parentdir)

from typing import List, Optional
from models.task import Task
from services.storage import InMemoryStorage


class TaskService:
    """Provides business logic for managing tasks."""

    def __init__(self, storage: InMemoryStorage = None):
        """
        Initialize the task service.

        Args:
            storage: The storage layer to use (default: creates new InMemoryStorage)
        """
        self.storage = storage or InMemoryStorage()

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the provided title and description.

        Args:
            title: The title of the task (required)
            description: The description of the task (optional)

        Returns:
            The newly created task

        Raises:
            ValueError: If the title is empty or invalid
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        # Create a new task with default values
        task = Task(task_id=0, title=title.strip(), description=description, completed=False)
        task_id = self.storage.add_task(task)

        # Return the task with the assigned ID
        return self.storage.get_task(task_id)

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
        return self.storage.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            A list of all tasks
        """
        return self.storage.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Update an existing task.

        Args:
            task_id: The ID of the task to update
            title: The new title (optional)
            description: The new description (optional)

        Returns:
            The updated task

        Raises:
            KeyError: If no task exists with the given ID
            ValueError: If title is empty when provided
        """
        # Validate inputs
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty")
            title = title.strip()

        if description is not None:
            description = description.strip() if description else None

        # Check if task exists
        if not self.storage.task_exists(task_id):
            raise KeyError(f"Task with ID {task_id} does not exist")

        # Prepare updates
        updates = {}
        if title is not None:
            updates['title'] = title
        if description is not None:
            updates['description'] = description

        # Perform the update
        return self.storage.update_task(task_id, **updates)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist

        Raises:
            KeyError: If no task exists with the given ID
        """
        if not self.storage.task_exists(task_id):
            raise KeyError(f"Task with ID {task_id} does not exist")

        return self.storage.delete_task(task_id)

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to update

        Returns:
            The updated task

        Raises:
            KeyError: If no task exists with the given ID
        """
        # Check if task exists
        if not self.storage.task_exists(task_id):
            raise KeyError(f"Task with ID {task_id} does not exist")

        # Get the current task
        current_task = self.storage.get_task(task_id)

        # Toggle completion status
        updated_task = self.storage.update_task(task_id, completed=not current_task.completed)

        return updated_task

    def validate_task_id(self, task_id: int) -> bool:
        """
        Validate that a task ID is a positive integer and exists.

        Args:
            task_id: The ID to validate

        Returns:
            True if valid, raises exception otherwise
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {task_id}")

        if not self.storage.task_exists(task_id):
            raise KeyError(f"Task with ID {task_id} does not exist")

        return True