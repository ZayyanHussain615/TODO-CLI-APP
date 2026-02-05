# Task Data Model

## Task Entity

### Attributes
- **id**: integer, unique identifier for the task, automatically generated
- **title**: string, required title of the task, minimum length 1 character
- **description**: string (optional), optional details about the task
- **completed**: boolean, completion status, defaults to false
- **created_timestamp**: datetime (ISO format), time when the task was created

### Validation Rules
- title must not be empty (length > 0)
- id must be unique within the system
- completed must be a boolean value
- created_timestamp must be a valid datetime

### State Transitions
- completed can transition from false to true (mark complete)
- completed can transition from true to false (mark incomplete)