import json
from pathlib import Path

from database.database import get_connection
from utils.constants import (
    PRIORITY_HIGH,
    PRIORITY_LOW,
    PRIORITY_MEDIUM,
    TASK_STATUS_COMPLETED,
    TASK_STATUS_PENDING,
)


class TaskService:
    """
    Handles all business logic related to tasks.
    """

    def __init__(self):
        self.file_path = Path("src/storage/tasks.json")

    def get_tasks(self) -> list:
        """
        Read all tasks from the JSON file.
        """
        if not self.file_path.exists():
            return []

        with open(self.file_path, "r") as file:
            return json.load(file)

    def _save_tasks(self, tasks: list) -> None:
        """
        Save tasks to the JSON file.
        """
        with open(self.file_path, "w") as file:
            json.dump(tasks, file, indent=4)

    def _generate_task_id(self) -> int:
        """
        Generate the next unique task ID.
        """
        tasks = self.get_tasks()

        if not tasks:
            return 1

        max_id = max(task["id"] for task in tasks)
        return max_id + 1

    def create_task(
        self,
        title: str,
        description: str,
        priority: str,
    ) -> dict:
        """
        Create a new task in the SQLite database
        """

        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """
                INSERT INTO tasks
                (
                title,
                description,
                status,
                priority
                )
                VALUES(?,?,?,?)
            """,
            (
                title,description,TASK_STATUS_PENDING,priority
            )
        )
        connection.commit()
        task_id=cursor.lastrowid
        connection.close()

        return {
            "id":task_id,
            "title":title,
            "description":description,
            "status":TASK_STATUS_PENDING,
            "priority": priority,
        }

    def update_task(
        self,
        task_id: int,
        title: str,
        description: str,
        priority: str,
    ) -> dict :
        """
        Update an existing task.
        """
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                task["title"] = title
                task["description"] = description
                task["priority"] = priority

                self._save_tasks(tasks)
                return task

        return None

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.
        """
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                self._save_tasks(tasks)
                return True

        return False

    def search_by_id(self, task_id: int) -> dict:
        """
        Search task by ID.
        """
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                return task

        return None

    def search_by_title(self, title: str) -> list:
        """
        Search tasks by title.
        """
        tasks = self.get_tasks()

        return [
            task
            for task in tasks
            if title.lower() in task["title"].lower()
        ]

    def search_by_status(self, status: str) -> list:
        """
        Search tasks by status.
        """
        tasks = self.get_tasks()

        return [
            task
            for task in tasks
            if task["status"].lower() == status.lower()
        ]

    def search_by_priority(self, priority: str) -> list:
        """
        Search tasks by priority.
        """
        tasks = self.get_tasks()

        return [
            task
            for task in tasks
            if task["priority"].lower() == priority.lower()
        ]

    def mark_task_completed(self, task_id: int) -> dict :
        """
        Mark a task as completed.
        """
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                task["status"] = TASK_STATUS_COMPLETED
                self._save_tasks(tasks)
                return task

        return None

    def get_dashboard(self) -> dict:
        """
        Return dashboard statistics.
        """
        tasks = self.get_tasks()

        dashboard = {
            "total": len(tasks),
            "pending": 0,
            "completed": 0,
            "high": 0,
            "medium": 0,
            "low": 0,
        }

        for task in tasks:

            if task["status"] == TASK_STATUS_PENDING:
                dashboard["pending"] += 1

            elif task["status"] == TASK_STATUS_COMPLETED:
                dashboard["completed"] += 1

            if task["priority"] == PRIORITY_HIGH:
                dashboard["high"] += 1

            elif task["priority"] == PRIORITY_MEDIUM:
                dashboard["medium"] += 1

            elif task["priority"] == PRIORITY_LOW:
                dashboard["low"] += 1

        return dashboard

    def sort_tasks(self, sort_by: str) -> list:
        """
        Sort tasks by the given field.
        """
        tasks = self.get_tasks()

        if sort_by == "id":
            return sorted(tasks, key=lambda task: task["id"])

        if sort_by == "title":
            return sorted(tasks, key=lambda task: task["title"].lower())

        if sort_by == "status":
            return sorted(tasks, key=lambda task: task["status"])

        if sort_by == "priority":

            priority_order = {
                PRIORITY_HIGH: 1,
                PRIORITY_MEDIUM: 2,
                PRIORITY_LOW: 3,
            }

            return sorted(
                tasks,
                key=lambda task: priority_order[task["priority"]],
            )

        return tasks