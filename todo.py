
import json
import os
import shlex
import uuid
from datetime import date

FILE_NAME = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid task data")

        for task in tasks:
            if not isinstance(task, dict):
                raise ValueError("Invalid task entry")
            if not all(k in task for k in ("id", "title", "done")):
                raise ValueError("Missing task fields")
            if not isinstance(task["done"], bool):
                raise ValueError("Invalid done status")

        return tasks

    except (json.JSONDecodeError, OSError, ValueError, TypeError):
        print("Warning: Task file is missing or damaged.")
        print("Starting with an empty task list.")
        return []


def save_tasks(tasks):
    """Save tasks safely to JSON file."""
    temp_file = FILE_NAME + ".tmp"

    try:
        with open(temp_file, "w") as file:
            json.dump(tasks, file, indent=4)

        os.replace(temp_file, FILE_NAME)

    except OSError as error:
        print(f"Error saving tasks: {error}")
        if os.path.exists(temp_file):
            os.remove(temp_file)


def add_task(tasks, title, due_date=None):
    task = {
        "id": str(uuid.uuid4())[:8],
        "title": title,
        "due_date": due_date,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully! ID: {task['id']}")


def list_tasks(tasks):
    """Display pending tasks first, sorted by due date."""

    sorted_tasks = sorted(
        tasks,
        key=lambda task: (
            task["done"],
            task.get("due_date") or "9999-12-31"
        )
    )

    if not sorted_tasks:
        print("No tasks found.")
        return

    print("\n-------- YOUR TASKS --------")

    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"
        due = task.get("due_date") or "No due date"

        print(f"\nID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Due Date: {due}")
        print(f"Status: {status}")

    print("\n----------------------------")


def mark_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print("Task is already completed.")
                return

            task["done"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task ID not found.")


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print("Task ID not found.")


def main():
    tasks = load_tasks()

    print("\n===== TO-DO MANAGER =====")
    print("Type 'help' to see available commands.")

    while True:
        try:
            command = shlex.split(input("\nEnter command: ").strip())
        except ValueError:
            print("Invalid command syntax.")
            continue

        if not command:
            continue

        action = command[0].lower()

        if action == "add":
            if len(command) < 2:
                print('Usage: add "Task title" [YYYY-MM-DD]')
                continue

            title = command[1]
            due_date = command[2] if len(command) > 2 else None

            if not title.strip():
                print("Task title cannot be empty.")
                continue

            if due_date:
                try:
                    date.fromisoformat(due_date)
                except ValueError:
                    print("Invalid date. Use YYYY-MM-DD.")
                    continue

            add_task(tasks, title, due_date)

        elif action == "list":
            list_tasks(tasks)

        elif action == "done":
            if len(command) != 2:
                print("Usage: done <id>")
                continue

            mark_done(tasks, command[1])

        elif action == "delete":
            if len(command) != 2:
                print("Usage: delete <id>")
                continue

            delete_task(tasks, command[1])

        elif action == "help":
            print("""
Available Commands:
  add "title" [date]  - Add a new task
  list                - Display all tasks
  done <id>           - Mark a task completed
  delete <id>         - Delete a task
  help                - Display commands
  quit                - Exit the application
""")

        elif action == "quit":
            print("Goodbye! Your tasks are saved.")
            break

        else:
            print("Unknown command. Type 'help' for commands.")


if __name__ == "__main__":
    main()
