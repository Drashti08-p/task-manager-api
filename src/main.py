from services.task_service import TaskService


def main():
    task_service = TaskService()

    print("=" * 50)
    print("       Task Management System")
    print("=" * 50)

    tasks = task_service.get_tasks()

    print("Current Tasks:")
    print(tasks)


if __name__ == "__main__":
    main()