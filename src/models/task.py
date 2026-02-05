"""
Todo CLI Application - Task Model

This module defines the Task data model for the application.
"""
from datetime import datetime
from typing import Optional


class Task:
    """Represents a single task in the todo list."""

    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a new Task.

        Args:
            task_id: Unique identifier for the task
            title: Title of the task (required)
            description: Optional description of the task
            completed: Whether the task is completed (default: False)
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = completed
        self.created_timestamp = datetime.now()

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "✓" if self.completed else "○"
        desc = f" - {self.description}" if self.description else ""
        return f"[{status}] {self.id}: {self.title}{desc}"

    def __repr__(self) -> str:
        """Return a detailed string representation of the task."""
        return (f"Task(id={self.id}, title='{self.title}', "
                f"description='{self.description}', completed={self.completed})")

    def to_dict(self) -> dict:
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_timestamp": self.created_timestamp.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Create a Task instance from a dictionary."""
        # Parse timestamp
        timestamp = datetime.fromisoformat(data["created_timestamp"])

        task = cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description"),
            completed=data.get("completed", False)
        )
        task.created_timestamp = timestamp
        return task

    def validate_title(self, title: str) -> bool:
        """
        Validate that a title is not empty.

        Args:
            title: The title to validate

        Returns:
            True if valid, raises ValueError otherwise
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        return True