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

    def _row_to_task(self, row):
        """
        Convert a SQLite row into a task dictionary.
        """
        return {
            "id": row["id"],
            "title": row["title"],
            "description": row["description"],
            "status": row["status"],
            "priority": row["priority"],
        }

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
        rows = cursor.fetchall()
        connection.close()
        tasks = []
        for row in rows:
            tasks.append(self._row_to_task(row))
        return tasks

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
            (title, description, TASK_STATUS_PENDING, priority),
        )
        connection.commit()
        task_id = cursor.lastrowid
        connection.close()

        return {
            "id": task_id,
            "title": title,
            "description": description,
            "status": TASK_STATUS_PENDING,
            "priority": priority,
        }

    def update_task(
        self,
        task_id: int,
        title: str,
        description: str,
        priority: str,
    ) -> dict:
        """
        Update an existing task.
        """
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE tasks
            SET
                title = ?,
                description = ?,
                priority = ?
            WHERE id = ?
            """,
            (title, description, priority, task_id),
        )

        connection.commit()

        if cursor.rowcount == 0:
            connection.close()
            return None

        cursor.execute(
            """
            SELECT *
            FROM tasks
            WHERE id = ?
            """,
            (task_id,),
        )

        row = cursor.fetchone()
        connection.close()

        return self._row_to_task(row)

    def delete_task(self, task_id):
        """
        Delete a task from SQLite.
        """
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """
            DELETE FROM tasks WHERE id = ?
            """,
            (task_id,),
        )
        connection.commit()
        deleted = cursor.rowcount > 0
        connection.close()
        return deleted

    def search_by_id(self, task_id):
        """
        Search a task by its ID.
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM tasks
            WHERE id = ?
            """,
            (task_id,),
        )

        row = cursor.fetchone()
        connection.close()

        if row is None:
            return None

        return self._row_to_task(row)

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
            ORDER BY id ASC
            """,
            (f"%{title}%",),
        )

        rows = cursor.fetchall()
        connection.close()

        tasks = []
        for row in rows:
            tasks.append(self._row_to_task(row))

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
            ORDER BY id ASC
            """,
            (status,),
        )

        rows = cursor.fetchall()
        connection.close()

        tasks = []
        for row in rows:
            tasks.append(self._row_to_task(row))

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
            ORDER BY id ASC
            """,
            (priority,),
        )

        rows = cursor.fetchall()
        connection.close()

        tasks = []
        for row in rows:
            tasks.append(self._row_to_task(row))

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

    def sort_tasks(self, sort_by):
        """
        Sort tasks using SQLite ORDER BY.
        """
        connection = get_connection()
        cursor = connection.cursor()

        if sort_by == "id":
            query = """
                SELECT *
                FROM tasks
                ORDER BY id ASC
                """
        elif sort_by == "title":
            query = """
            SELECT *
            FROM tasks
            ORDER BY title ASC
            """
        elif sort_by == "status":
            query = """
            SELECT *
            FROM tasks
            ORDER BY status ASC
            """
        elif sort_by == "priority":
            query = """
            SELECT *
            FROM tasks
            ORDER BY
            CASE priority
                WHEN 'High' THEN 1
                WHEN 'Medium' THEN 2
                WHEN 'Low' THEN 3
            END
            """
        else:
            connection.close()
            return []

        cursor.execute(query)
        rows = cursor.fetchall()
        connection.close()

        return [self._row_to_task(row) for row in rows]

    def mark_task_completed(self, task_id):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE tasks
            SET status = ?
            WHERE id = ?
            """,
            (TASK_STATUS_COMPLETED, task_id),
        )

        connection.commit()

        if cursor.rowcount == 0:
            connection.close()
            return None

        cursor.execute(
            """
            SELECT *
            FROM tasks
            WHERE id = ?
            """,
            (task_id,),
        )

        row = cursor.fetchone()
        connection.close()

        return self._row_to_task(row)
