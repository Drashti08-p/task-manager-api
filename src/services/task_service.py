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

    def create_task(self,title,description,priority):
        tasks = self.get_tasks()
        task_id=len(tasks)+1

        # Create new task
        task = {
            "id": task_id,
            "title": title,
            "description": description,
            "status": "Pending",
            "priority": priority,
        }
        tasks.append(task)
        
        self._save_tasks(tasks)

        return task
        

    def update_task(self):
        pass

    def delete_task(self):
        pass
    def _save_tasks(self, tasks):
        """
        Save all tasks to the JSON file.
        """

        with open(self.file_path, "w") as file:
            json.dump(tasks, file, indent=4) 