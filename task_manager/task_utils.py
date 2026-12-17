
from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    # Validate task details
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    # Create task dictionary
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function

def mark_task_as_complete(index, tasks=tasks):
    if index < 1 or index > len(tasks):
        print("Invalid task index.")
        return

    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        task for task in tasks if not task["completed"]
    ]

    if not pending_tasks:
        print("No pending tasks.")
        return

    print("Pending Tasks:")

    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"\nTask {index}:")
            print("Title:", task["title"])
            print("Description:", task["description"])
            print("Due Date:", task["due_date"])


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed_tasks = sum(
            1 for task in tasks if task["completed"]
        )

        progress = (completed_tasks / len(tasks)) * 100

    return progress
