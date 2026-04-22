from task import Task
from datetime import datetime

class TaskManager:
    def __init__(self):
        # Initialize an empty list to store tasks
        self.tasks = []
        self.next_id = 1  # To keep track of the next task ID

    def load_tasks(self, tasks):
        self.tasks = tasks
        self.next_id = max((task.id for task in tasks), default=0) + 1

    def validate_due_date(self, due_date):
        if due_date is None:
            return None
        
        try:
            datetime.strptime(due_date, "%d/%m/%Y")
            return True
        except ValueError:
            raise ValueError("Invalid due date format. Please use DD/MM/YYYY.")
        

    def add_task(self, title, due_date=None):
        if not title.rstrip():
            raise ValueError("Task title cannot be empty.") 
        #validate due date format if provided
        due_date = self.validate_due_date(due_date)
        task = Task(task_id=self.next_id, title=title.rstrip(), due_date=due_date)
        self.tasks.append(task)
        self.next_id += 1

    def find_task_by_id(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    def remove_task(self, task_id):
        task = self.find_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task_completed(self, task_id):
        task = self.find_task_by_id(task_id)
        if task:
            task.mark_completed()
            return True
        return False

    def mark_task_incomplete(self, task_id):
        task = self.find_task_by_id(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False

    def list_tasks(self):
        return self.tasks

    def search_tasks(self, keyword):
        keyword = keyword.strip().lower()
        return [task for task in self.tasks if keyword in task.title.lower()]
    
    # Convert the list of Task instances to a list of dictionaries for serialization
    def to_dict_list(self):
        return [task.to_dict() for task in self.tasks]
    
    #Static method to create a TaskManager instance from a list of dictionaries
    @staticmethod
    def from_dict_list(data_list):
        manager = TaskManager()
        tasks = [Task.from_dict(data) for data in data_list]
        manager.load_tasks(tasks)
        return manager