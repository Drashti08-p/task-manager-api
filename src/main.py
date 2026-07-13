from services.task_service import TaskService

task_service = TaskService()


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


def show_menu():
    """
    Display the application menu.
    """
    print("\n" + "=" * 50)
    print("         Task Management System")
    print("=" * 50)
    print("1. Create Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Mark Task as completed")
    print("7. Exit")

    print("=" * 50)


def create_task():
    """
    Get task details from the user and create a task.
    """
    print("\nCreate New Task\n")

    title = input("Enter Task Title: ")
    description = input("Enter Task Description: ")
    priority = input("Enter Task Priority (High/Medium/Low): ")

    task = task_service.create_task(
        title=title,
        description=description,
        priority=priority,
    )

    print("\nTask Created Successfully!")
    print_task(task)


def view_tasks():
    """
    Display all tasks.
    """
    tasks = task_service.get_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    print("\nCurrent Tasks\n")
    print_tasks(tasks)


def update_task():
    """
    Update an existing task.
    """
    print("\nUpdate Task\n")

    task_id = int(input("Enter Task ID: "))
    title = input("Enter New Title: ")
    description = input("Enter New Description: ")
    priority = input("Enter New Priority: ")

    task = task_service.update_task(
        task_id,
        title,
        description,
        priority,
    )

    if task:
        print("\nTask Updated Successfully!")
        print_task(task)
    else:
        print("\nTask Not Found.")


def del_task():
    """
    Delete a task.
    """
    print("\nDelete Task\n")

    task_id = int(input("Enter Task ID: "))
    success = task_service.delete_task(task_id)

    if success:
        print("\nTask deleted successfully.")
    else:
        print("\nTask not found.")


def search_task():
    """
    Search tasks by different fields.
    """
    print("\nSearch Task")
    print("1. Search by ID")
    print("2. Search by Title")
    print("3. Search by Status")
    print("4. Search by Priority")

    option = input("Choose an option: ")

    if option == "1":
        task_id = int(input("Enter Task ID: "))
        task = task_service.search_by_id(task_id)

        if task:
            print_task(task)
        else:
            print("\nTask not found.")

    elif option == "2":
        title = input("Enter Title: ")
        tasks = task_service.search_by_title(title)
        print_tasks(tasks)

    elif option == "3":
        status = input("Enter Status (Pending/Completed): ")
        tasks = task_service.search_by_status(status)
        print_tasks(tasks)

    elif option == "4":
        priority = input("Enter Priority (High/Medium/Low): ")
        tasks = task_service.search_by_priority(priority)
        print_tasks(tasks)

    else:
        print("\nInvalid option.")
    print("6. Exit")
def mark_task_completed():
    """
    Mark a task as completed.
    """
    print("\nMark Task as Completed\n")

    task_id = int(input("Enter Task ID: "))

    task = task_service.mark_task_completed(task_id)

    if task:
        print("\nTask marked as Completed.\n")
        print_task(task)
    else:
        print("\nTask not found.")

def main():
    """
    Application entry point.
    """
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            create_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            del_task()

        elif choice == "5":
            search_task()

        elif choice == "6":
            mark_task_completed()

        elif choice == "7":
            print("\nThank you for using Task Manager.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()