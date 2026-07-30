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

        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT * FROM tasks ORDER BY id ASC
            """
        )
        rows=cursor.fetchall()
        connection.close()
        tasks = []
        for row in rows:
            tasks.append(
                {
                    "id":row["id"],
                    "title":row["title"],
                    "description": row["description"],
                    "status": row["status"],
                    "priority": row["priority"],
                }
            )
        return tasks
     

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
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE tasks SET title = ?, description = ?, priority = ? WHERE id = ?  
            """,
            (
            title,
            description,
            priority,
            task_id,
        ),
        )
        connection.commit()

        if cursor.rowcount == 0:
            connection.close()
            return None

        connection.close()
        return {
            "id": task_id,
            "title": title,
            "description": description,
            "status": "Pending",
            "priority": priority,
        }

    def delete_task(self,task_id):
        """
        Delete a task from SQLite.
        """
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """
            DELETE FROM tasks WHERE id = ?
            """,(task_id,),
        )
        connection.commit()
        deleted = cursor.rowcount > 0
        connection.close()
        return deleted
    def search_by_id(self, task_id: int):
        """
        Search task by ID.
        """
        connection= get_connection()
        cursor= connection.cursor()

        cursor.execute(
            """
            SELECT * FROM tasks WHERE id = ? 
            """,
            (task_id,),
        )

        row = cursor.fetchone()
        connection.close()

        if row is None:
            return None

        return {
            "id":row["id"],
            "title":row["title"],
            "description":row["description"],
            "status": row["status"],
            "priority": row["priority"],
        }

    def search_by_title(self, title):
        """
        Search tasks by title.
        """

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
        """
        SELECT *
        FROM tasks
        WHERE title LIKE ?
        """,
        (f"%{title}%",),
        )

        rows = cursor.fetchall()

        connection.close()

        tasks = []

        for row in rows:
            tasks.append(
                {
                    "id": row["id"],
                    "title": row["title"],
                    "description": row["description"],
                    "status": row["status"],
                    "priority": row["priority"],
                }
        )

        return tasks    

    def search_by_status(self, status):
        """
        Search tasks by status.
        """

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
        """
        SELECT *
        FROM tasks
        WHERE status = ?
        """,
        (status,),
            )

        rows = cursor.fetchall()

        connection.close()

        tasks = []

        for row in rows:
            tasks.append(
            {
                "id": row["id"],
                "title": row["title"],
                "description": row["description"],
                "status": row["status"],
                "priority": row["priority"],
            }
        )

        return tasks        

    def search_by_priority(self, priority):
        """
        Search tasks by priority.
        """

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
        """
        SELECT *
        FROM tasks
        WHERE priority = ?
        """,
        (priority,),
        )

        rows = cursor.fetchall()

        connection.close()

        tasks = []

        for row in rows:
            tasks.append(
            {
                "id": row["id"],
                "title": row["title"],
                "description": row["description"],
                "status": row["status"],
                "priority": row["priority"],
            }
        )

        return tasks

    def get_dashboard(self):
        """
        Return dashboard statistics from SQLite.
        """

        connection = get_connection()
        cursor = connection.cursor()

        dashboard = {}

        cursor.execute("SELECT COUNT(*) FROM tasks")
        dashboard["total"] = cursor.fetchone()[0]

        cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = ?",
        (TASK_STATUS_PENDING,),
        )
        dashboard["pending"] = cursor.fetchone()[0]

        cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = ?",
        (TASK_STATUS_COMPLETED,),
        )
        dashboard["completed"] = cursor.fetchone()[0]

        cursor.execute( 
        "SELECT COUNT(*) FROM tasks WHERE priority = ?",
        (PRIORITY_HIGH,),
        )
        dashboard["high"] = cursor.fetchone()[0]

        cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE priority = ?",
        (PRIORITY_MEDIUM,),
        )
        dashboard["medium"] = cursor.fetchone()[0]

        cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE priority = ?",
        (PRIORITY_LOW,),
        )
        dashboard["low"] = cursor.fetchone()[0]

        connection.close()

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