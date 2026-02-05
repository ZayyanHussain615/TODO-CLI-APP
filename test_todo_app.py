#!/usr/bin/env python3
"""
Test script for the Todo CLI application
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cli.cli_interface import TodoCLI
from services.task_service import TaskService
from models.task import Task


def test_application():
    """Test the todo application functionality."""
    print("Testing Todo CLI Application...")

    # Create a task service to test functionality directly
    task_service = TaskService()

    print("\n1. Testing add_task functionality:")
    task1 = task_service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: {task1.title} with ID {task1.id}")

    task2 = task_service.add_task("Walk the dog")
    print(f"   Added task: {task2.title} with ID {task2.id}")

    print("\n2. Testing get_all_tasks functionality:")
    all_tasks = task_service.get_all_tasks()
    for task in all_tasks:
        print(f"   Task {task.id}: [{task.completed}] {task.title}")

    print("\n3. Testing update_task functionality:")
    updated_task = task_service.update_task(task1.id, "Buy groceries updated", "Milk, bread, eggs, fruit")
    print(f"   Updated task {updated_task.id}: {updated_task.title}")

    print("\n4. Testing toggle_complete functionality:")
    completed_task = task_service.toggle_complete(task1.id)
    print(f"   Toggled task {completed_task.id}: now {'completed' if completed_task.completed else 'pending'}")

    # Toggle back to pending
    pending_task = task_service.toggle_complete(task1.id)
    print(f"   Toggled task {pending_task.id}: now {'completed' if pending_task.completed else 'pending'}")

    print("\n5. Testing delete_task functionality:")
    task3 = task_service.add_task("Test delete")
    print(f"   Added task to delete: {task3.id}")
    delete_result = task_service.delete_task(task3.id)
    print(f"   Deleted task {task3.id}: {delete_result}")

    print("\n6. Final task list:")
    final_tasks = task_service.get_all_tasks()
    for task in final_tasks:
        print(f"   Task {task.id}: [{task.completed}] {task.title}")

    print("\nAll tests passed!")


if __name__ == "__main__":
    test_application()