class Task:
    def __init__(self,task_id, title, due_date=None, completed=False):
        self.id = task_id
        self.title = title
        self.due_date = due_date
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def mark_incomplete(self):
        self.completed = False

    def is_overdue(self):
        if self.due_date and not self.completed:
            from datetime import datetime
            due_date_obj = datetime.strptime(self.due_date, "%d/%m/%Y")
            return datetime.now() > due_date_obj
        return False

    def __str__(self):
        status = "✔" if self.completed else "✘"
        due = f" | Due: {self.due_date}" if self.due_date else ""
        return f"[{status}] (ID: {self.id}) {self.title}{due}"
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "due_date": self.due_date,
            "completed": self.completed
        }
    
    #Static method to create a Task instance from a dictionary
    @staticmethod
    def from_dict(data):
        return Task(
            data["id"],
            data["title"],
            data.get("due_date"),
            data.get("completed", False)
        )
    
