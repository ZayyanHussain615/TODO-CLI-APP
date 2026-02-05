# CLI Command Contracts

## Command Interface Specification

### Add Task Command
```
Command: add "Title" "Description"
Input:
  - title (string, required) - Task title (min 1 char)
  - description (string, optional) - Task description
Output:
  - Success: "Task added with ID: [ID]"
  - Error: "Error: [error message]"
```

### List Tasks Command
```
Command: list
Input: None
Output:
  - Success: Formatted table showing ID, Title, Description, Status
  - Error: "No tasks found" (if no tasks exist)
```

### Update Task Command
```
Command: update ID "Title" "Description"
Input:
  - id (integer, required) - Task identifier
  - title (string, required) - Updated task title
  - description (string, optional) - Updated task description
Output:
  - Success: "Task [ID] updated successfully"
  - Error: "Error: [error message]"
```

### Delete Task Command
```
Command: delete ID
Input:
  - id (integer, required) - Task identifier
Output:
  - Success: "Task [ID] deleted successfully"
  - Error: "Error: [error message]"
```

### Complete Task Command
```
Command: complete ID
Input:
  - id (integer, required) - Task identifier
Output:
  - Success: "Task [ID] marked as [complete/incomplete]"
  - Error: "Error: [error message]"
```

### Exit Command
```
Command: exit
Input: None
Output: Application termination
```