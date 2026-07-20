def print_task(task):
    """
    Display a single task.
    """
    print("-" * 40)
    print(f"Task ID     : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Status      : {task['status']}")
    print(f"Priority    : {task['priority']}")
    print("-" * 40)


def print_tasks(tasks):
    """
    Display a list of tasks.
    """
    if not tasks:
        print("\nNo tasks found.")
        return

    for task in tasks:
        print_task(task)