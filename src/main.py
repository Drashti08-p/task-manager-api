from services.task_service import TaskService


def main():
    task_service = TaskService()

    print("=" * 50)
    print("       Task Management System")
    print("=" * 50)

    print("\nCreate New Task\n")

    title=input("Enter Task Title:")
    description=input("Enter Task Description:")
    priority=input("Enter Task Priority:")

    tasks  = task_service.create_task(
        title=title,
        description=description,
        priority=priority
    )
    print("\nTask Created Successfully!")
    print(tasks)

    print("Current Tasks:")
    print(task_service.get_tasks())



if __name__ == "__main__":
    main()