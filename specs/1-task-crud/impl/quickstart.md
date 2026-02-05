# Quickstart Guide: Todo CLI Application

## Setup
1. Ensure Python 3.x is installed
2. Clone the repository
3. Navigate to the project directory
4. Run the application: `python src/main.py`

## Usage
1. Launch the application
2. Use available commands to manage tasks:
   - `add "Buy groceries" "Milk, bread, eggs"` - Add a new task
   - `list` - View all tasks
   - `complete 1` - Mark task with ID 1 as complete
   - `update 1 "Buy groceries" "Milk, bread, eggs, fruit"` - Update task
   - `delete 1` - Remove task
   - `exit` - Quit application

## Expected Output Examples
- Add: `Task added with ID: 1`
- List: Formatted table with ID, Title, Description, Status columns
- Complete: `Task 1 marked as complete`
- Update: `Task 1 updated successfully`
- Delete: `Task 1 deleted successfully`