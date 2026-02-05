# Todo CLI Application

A command-line interface application for managing todo tasks with in-memory storage.

## Features
- Add tasks with title and optional description
- View all tasks with status
- Update task details
- Delete tasks
- Mark tasks as complete/incomplete

## Usage
Run the application with:
```
cd src
python main.py
```

Or from the project root:
```
python -m src.main
```

Then use the following commands:
- `add "Title" "Description"` - Add a new task (description is optional)
- `list` - View all tasks
- `update ID "Title" "Description"` - Update a task (description is optional)
- `delete ID` - Delete a task (with confirmation)
- `complete ID` - Toggle completion status
- `help` - Show available commands
- `exit` - Exit the application

## Example Session
```
Welcome to the Todo CLI Application!
Type 'help' for available commands or 'exit' to quit.
Welcome to the Todo CLI. Type help or ? to list commands.

(todo) add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1

(todo) add "Walk the dog"
Task added with ID: 2

(todo) list
ID   Status   Title                          Description
----------------------------------------------------------------------
1    ○ Pending Buy groceries                 Milk, bread, eggs
2    ○ Pending Walk the dog

(todo) complete 1
Task 1 marked as complete

(todo) list
ID   Status   Title                          Description
----------------------------------------------------------------------
1    ✓ Done   Buy groceries                 Milk, bread, eggs
2    ○ Pending Walk the dog

(todo) update 2 "Walk the puppy" "Take to the park"
Task 2 updated successfully

(todo) list
ID   Status   Title                          Description
----------------------------------------------------------------------
1    ✓ Done   Buy groceries                 Milk, bread, eggs
2    ○ Pending Walk the puppy                Take to the park

(todo) exit
Thank you for using the Todo CLI. Goodbye!
```

## Architecture
- **Models**: Data structures and validation (src/models/task.py)
- **Services**: Business logic and task operations (src/services/task_service.py)
- **Storage**: In-memory storage layer (src/services/storage.py)
- **CLI**: Command-line interface (src/cli/cli_interface.py)