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
        

    def update_task(self,task_id,title,description,priority):
        """
        Update an existing task.
        """
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                task["title"]=title
                task["description"]=description
                task["priority"]=priority

                self._save_tasks(tasks)

                return task


        return None

    def delete_task(self,task_id):
        """
        Delete a task by its ID.
        """
        tasks = self.get_tasks()
        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                self._save_tasks(tasks)

                return True
        
        return False
    def _save_tasks(self, tasks):
        """
        Save all tasks to the JSON file.
        """

        with open(self.file_path, "w") as file:
            json.dump(tasks, file, indent=4) 

    def search_by_id(self, task_id):
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                return task

        return None
    
    def search_by_title(self, title):
        """
        Search tasks by title.
        """
        tasks = self.get_tasks()

        found_tasks = []

        for task in tasks:
            if title.lower() in task["title"].lower():
                found_tasks.append(task)

        return found_tasks
    
    def search_by_status(self, status):
        """
        Search tasks by status.
        """
        tasks = self.get_tasks()

        found_tasks = []

        for task in tasks:
            if task["status"].lower() == status.lower():
                found_tasks.append(task)

        return found_tasks
    
    def search_by_priority(self,priority):
        """
        Search tasks by priority.
        """
        tasks = self.get_tasks()

        found_tasks = []
        for task in tasks:
            if task["priority"].lower() == priority.lower():
                found_tasks.append(task)
            
        return found_tasks
    
    def mark_task_completed(self,task_id):
        """
        Mark a task as completed.
        """
        tasks = self.get_tasks()

        for task in tasks:
            if task["id"] == task_id:
                task["status"] = "Completed"
                self._save_tasks(tasks)
                return task
            
        return None