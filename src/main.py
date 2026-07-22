from database.database import initialize_database
from services.task_service import TaskService
from utils.helper import print_task, print_tasks
from utils.validator import (
    validate_description,
    validate_priority,
    validate_task_id,
    validate_title,
)

task_service = TaskService()


def show_menu() -> None:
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
    print("6. Mark Task as Completed")
    print("7. Dashboard")
    print("8. Sort Tasks")
    print("9. Exit")
    print("=" * 50)


def create_task() -> None:
    """
    Create a new task.
    """
    print("\nCreate New Task\n")

    try:
        title = input("Enter Task Title: ")
        validate_title(title)

        description = input("Enter Task Description: ")
        validate_description(description)

        priority = input("Enter Task Priority (High/Medium/Low): ")
        validate_priority(priority)
        priority = priority.capitalize()

        task = task_service.create_task(
            title=title,
            description=description,
            priority=priority,
        )

        print("\nTask Created Successfully!")
        print_task(task)

    except ValueError as error:
        print(f"\nError: {error}")


def view_tasks() -> None:
    """
    Display all tasks.
    """
    tasks = task_service.get_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    print("\nCurrent Tasks\n")
    print_tasks(tasks)


def update_task() -> None:
    """
    Update an existing task.
    """
    print("\nUpdate Task\n")

    try:
        task_id = int(input("Enter Task ID: "))
        validate_task_id(task_id)

        title = input("Enter New Title: ")
        validate_title(title)

        description = input("Enter New Description: ")
        validate_description(description)

        priority = input("Enter New Priority (High/Medium/Low): ")
        validate_priority(priority)
        priority = priority.capitalize()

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

    except ValueError as error:
        print(f"\nError: {error}")


def del_task() -> None:
    """
    Delete a task.
    """
    print("\nDelete Task\n")

    try:
        task_id = int(input("Enter Task ID: "))
        validate_task_id(task_id)

        success = task_service.delete_task(task_id)

        if success:
            print("\nTask deleted successfully.")
        else:
            print("\nTask not found.")

    except ValueError as error:
        print(f"\nError: {error}")


def search_task() -> None:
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

        try:
            task_id = int(input("Enter Task ID: "))
            validate_task_id(task_id)

            task = task_service.search_by_id(task_id)

            if task:
                print_task(task)
            else:
                print("\nTask not found.")

        except ValueError as error:
            print(f"\nError: {error}")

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
        priority = priority.capitalize()

        tasks = task_service.search_by_priority(priority)
        print_tasks(tasks)

    else:
        print("\nInvalid option.")


def mark_task_completed() -> None:
    """
    Mark a task as completed.
    """
    print("\nMark Task as Completed\n")

    try:
        task_id = int(input("Enter Task ID: "))
        validate_task_id(task_id)

        task = task_service.mark_task_completed(task_id)

        if task:
            print("\nTask marked as Completed.")
            print_task(task)
        else:
            print("\nTask not found.")

    except ValueError as error:
        print(f"\nError: {error}")


def dashboard() -> None:
    """
    Display task dashboard.
    """
    data = task_service.get_dashboard()

    print("\n" + "=" * 50)
    print("              TASK DASHBOARD")
    print("=" * 50)

    print(f"Total Tasks      : {data['total']}")
    print()
    print(f"Pending Tasks    : {data['pending']}")
    print(f"Completed Tasks  : {data['completed']}")
    print()
    print(f"High Priority    : {data['high']}")
    print(f"Medium Priority  : {data['medium']}")
    print(f"Low Priority     : {data['low']}")

    print("=" * 50)


def sort_tasks() -> None:
    """
    Sort tasks.
    """
    print("\nSort Tasks")
    print("1. ID")
    print("2. Title")
    print("3. Status")
    print("4. Priority")

    option = input("Choose an option: ")

    if option == "1":
        tasks = task_service.sort_tasks("id")

    elif option == "2":
        tasks = task_service.sort_tasks("title")

    elif option == "3":
        tasks = task_service.sort_tasks("status")

    elif option == "4":
        tasks = task_service.sort_tasks("priority")

    else:
        print("\nInvalid option.")
        return

    print_tasks(tasks)


def main() -> None:
    """
    Application entry point.
    """
    initialize_database()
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
            dashboard()

        elif choice == "8":
            sort_tasks()

        elif choice == "9":
            break

        else:
            print("\nInvalid choice. Please try again.")

    print("\nThank you for using Task Manager.")


if __name__ == "__main__":
    main()