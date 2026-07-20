from utils.constants import VALID_PRIORITIES


def validate_title(title):
    """
    validate task title
    """
    if not title.strip():
        raise ValueError("Title cannot be empty.")
    
def validate_description(description):
    """
    Validate task description.
    """
    if not description.strip():
        raise ValueError("Description cannot be empty")
    
def validate_priority(priority):
    """
    Validate task priority.
    """
    if priority.lower() not in VALID_PRIORITIES:
        raise ValueError("Priority must be High, Medium or Low.")
    
def validate_task_id(task_id):
    """
    Validate task id.
    """
    if task_id <= 0:
        raise ValueError("Task ID must be greater than zero.")