
from datetime import datetime


def validate_task_title(title):
    if len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")

    if len(title.strip()) < 3:
        raise ValueError("Task title must contain at least 3 characters.")

    return True


def validate_task_description(description):
    if len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")

    if len(description.strip()) < 5:
        raise ValueError("Task description must contain at least 5 characters.")

    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Invalid due date. Use YYYY-MM-DD format.")
