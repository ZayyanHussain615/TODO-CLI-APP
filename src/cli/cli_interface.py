"""
Todo CLI Application - CLI Interface

This module implements the command-line interface for the todo application.
"""
import cmd
import sys
import os
import inspect
# Add the parent directory to the path to import services
currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
sys.path.insert(0, parentdir)

from typing import Optional
from services.task_service import TaskService


class TodoCLI(cmd.Cmd):
    """Command-line interface for the todo application."""

    intro = 'Welcome to the Todo CLI. Type help or ? to list commands.\n'
    prompt = '(todo) '

    def __init__(self):
        """Initialize the CLI interface."""
        super().__init__()
        self.task_service = TaskService()

    def do_add(self, arg: str):
        """
        Add a new task.

        Usage: add "Title" "Optional Description"
        Example: add "Buy groceries" "Milk, bread, eggs"
        """
        try:
            args = self._parse_args(arg)
            if len(args) < 1:
                print("Error: Please provide at least a title")
                print('Usage: add "Title" "Optional Description"')
                return

            title = args[0]
            description = args[1] if len(args) > 1 else None

            task = self.task_service.add_task(title, description)
            print(f"Task added with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def do_list(self, arg: str):
        """
        List all tasks.

        Usage: list
        """
        try:
            tasks = self.task_service.get_all_tasks()

            if not tasks:
                print("No tasks found")
                return

            print(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description'}")
            print("-" * 70)
            for task in tasks:
                status = "✓ Done" if task.completed else "○ Pending"
                description = task.description or ""
                print(f"{task.id:<4} {status:<8} {task.title[:29]:<30} {description}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def do_update(self, arg: str):
        """
        Update a task.

        Usage: update ID "New Title" "Optional New Description"
        Example: update 1 "Updated title" "Updated description"
        """
        try:
            args = self._parse_args(arg)
            if len(args) < 2:
                print("Error: Please provide task ID and new title")
                print('Usage: update ID "New Title" "Optional New Description"')
                return

            try:
                task_id = int(args[0])
            except ValueError:
                print(f"Error: Task ID must be a number, got '{args[0]}'")
                return

            title = args[1]
            description = args[2] if len(args) > 2 else None

            task = self.task_service.update_task(task_id, title, description)
            print(f"Task {task.id} updated successfully")
        except ValueError as e:
            print(f"Error: {e}")
        except KeyError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def do_delete(self, arg: str):
        """
        Delete a task.

        Usage: delete ID
        Example: delete 1
        """
        try:
            args = self._parse_args(arg)
            if len(args) != 1:
                print("Error: Please provide exactly one task ID")
                print("Usage: delete ID")
                return

            try:
                task_id = int(args[0])
            except ValueError:
                print(f"Error: Task ID must be a number, got '{args[0]}'")
                return

            # Confirm deletion
            try:
                task = self.task_service.get_task(task_id)
                confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ")
                if confirm.lower() not in ['y', 'yes']:
                    print("Deletion cancelled")
                    return
            except KeyError as e:
                print(f"Error: {e}")
                return

            result = self.task_service.delete_task(task_id)
            if result:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Task {task_id} not found")
        except ValueError as e:
            print(f"Error: {e}")
        except KeyError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def do_complete(self, arg: str):
        """
        Toggle completion status of a task.

        Usage: complete ID
        Example: complete 1
        """
        try:
            args = self._parse_args(arg)
            if len(args) != 1:
                print("Error: Please provide exactly one task ID")
                print("Usage: complete ID")
                return

            try:
                task_id = int(args[0])
            except ValueError:
                print(f"Error: Task ID must be a number, got '{args[0]}'")
                return

            task = self.task_service.toggle_complete(task_id)
            status = "complete" if task.completed else "incomplete"
            print(f"Task {task_id} marked as {status}")
        except ValueError as e:
            print(f"Error: {e}")
        except KeyError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def do_exit(self, arg: str):
        """
        Exit the application.

        Usage: exit
        """
        print("Thank you for using the Todo CLI. Goodbye!")
        return True

    def do_EOF(self, arg: str):
        """Handle Ctrl+D to exit the application."""
        print("\nThank you for using the Todo CLI. Goodbye!")
        return True

    def emptyline(self):
        """Override default behavior to do nothing on empty line."""
        pass

    def _parse_args(self, arg: str) -> list:
        """
        Parse arguments that may contain quoted strings.

        Args:
            arg: The argument string to parse

        Returns:
            A list of parsed arguments
        """
        args = []
        current_arg = ""
        in_quotes = False
        quote_char = None

        i = 0
        while i < len(arg):
            char = arg[i]

            if not in_quotes and (char == '"' or char == "'"):
                in_quotes = True
                quote_char = char
            elif in_quotes and char == quote_char:
                in_quotes = False
                quote_char = None
            elif not in_quotes and char == ' ':
                if current_arg:
                    args.append(current_arg)
                    current_arg = ""
            else:
                current_arg += char

            i += 1

        if current_arg:
            args.append(current_arg)

        return args