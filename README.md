# TO-DO List CLI Application

A simple command-line TO-DO list manager built with Python. Store, manage, and organize your tasks efficiently.

## Features

✅ **Add Tasks** - Create new tasks with name and date  
✅ **View Tasks** - Display all tasks in a formatted list  
✅ **Edit Tasks** - Modify task names or dates  
✅ **Remove Tasks** - Delete tasks from your list  
✅ **Persistent Storage** - All tasks saved in JSON format  
✅ **Auto-Generated IDs** - Unique ID for each task  
✅ **User-Friendly Interface** - Clean CLI with box drawing  

## Requirements

- Python 3.7+
- No external dependencies (uses only built-in libraries)

## Installation

1. Clone or download the project:
```bash
cd C:\Users\USER\Documents\TODO
```

2. Ensure you have Python installed:
```bash
python --version
```

## Usage

Run the application:
```bash
python main.py
```

### Menu Options

```
1 - Add a task ?
2 - Edit a task ?
3 - Remove a task ?
```

### Adding a Task
- Select option `1`
- Enter task name
- Enter task date
- Task is automatically saved with a unique ID

### Editing a Task
- Select option `2`
- Choose the task number (0, 1, 2, ...)
- Select what to edit:
  - `1` - Change task name
  - `2` - Change task date
- Changes are saved immediately

### Removing a Task
- Select option `3`
- Choose the task number to delete
- Task is removed from the list

## Project Structure

```
TODO/
├── main.py              # Main application file
├── taskslist.json       # Task data storage (auto-created)
└── README.md            # This file
```

## JSON File Format

Tasks are stored in `taskslist.json`:

```json
[
    {
        "taskid": "12345678901",
        "taskname": "Buy milk",
        "taskdate": "2024-05-20"
    },
    {
        "taskid": "23456789012",
        "taskname": "Call mom",
        "taskdate": "2024-05-21"
    }
]
```

## Key Functions

| Function | Purpose |
|----------|---------|
| `add_task()` | Add a new task to the list |
| `edit_task()` | Modify task name or date |
| `rm_task()` | Remove a task from the list |
| `list_task()` | Load and display all tasks |
| `create_json()` | Save tasks to JSON file |
| `load_json()` | Read tasks from JSON file |

## Notes

- Task IDs are randomly generated (10-70 billion range) to ensure uniqueness
- The application clears duplicate data on each refresh
- All changes are saved automatically to `taskslist.json`
- The app runs in a loop until you close the terminal

## Future Enhancements

- [ ] Task priority levels
- [ ] Due date reminders
- [ ] Search/filter tasks
- [ ] Task categories/tags
- [ ] Export to CSV

## Author

Created as a Python learning project for task management

---

**Version:** 1.0  
**Last Updated:** May 20, 2026
