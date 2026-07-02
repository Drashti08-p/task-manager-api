import json
from pathlib import Path


class TaskService:
    """
    Handles all business logic related to tasks.
    """

    def __init__(self):
        self.file_path = Path("src/storage/tasks.json")

    def get_tasks(self):
        """
        Read all tasks from the JSON file.
        """

        # If the file doesn't exist, return an empty list
        if not self.file_path.exists():
            return []

        # Read tasks from the JSON file
        with open(self.file_path, "r") as file:
            tasks = json.load(file)

        return tasks

    def create_task(self):
        pass

    def update_task(self):
        pass

    def delete_task(self):
        pass