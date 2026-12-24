
# To-Do Manager with File Storage

## Description

A Python command-line application that helps users
manage tasks using persistent JSON file storage.

Tasks remain saved even after the application closes.

## Requirements

- Python 3.8 or higher
- No external libraries required

## Installation

1. Download or clone the project.
2. Open the project directory.
3. Run the application:

```bash
python todo.py
```

## Available Commands

### 1. Add a Task

Adds a new task with an optional due date.

```bash
add "Complete assignment"
add "Submit project" 2026-12-28
```

### 2. List Tasks

Displays all tasks sorted by due date.

Pending tasks appear before completed tasks.

```bash
list
```

### 3. Mark a Task as Done

Marks a task as completed using its ID.

```bash
done a12bc345
```

### 4. Delete a Task

Permanently removes a task using its ID.

```bash
delete a12bc345
```

### 5. Help

Displays all available commands.

```bash
help
```

### 6. Quit

Closes the application.

```bash
quit
```

## Data Storage

Tasks are stored in `tasks.json`.

Each task contains:

- id: Unique task identifier
- title: Task description
- due_date: Optional date in YYYY-MM-DD format
- done: Boolean completion status

The application loads tasks when it starts and saves
changes automatically after every modification.

If the storage file is damaged, the application
displays a warning and starts with an empty list.

## Features

- Add, view, complete and delete tasks.
- Persistent JSON file storage.
- Automatic saving.
- Unique task IDs.
- Optional due dates.
- Pending tasks displayed first.
- Tasks sorted by due date.
- Error handling for damaged JSON files.

## License

Free to use for educational purposes.
