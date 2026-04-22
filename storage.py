import json
from task import Task

def save_tasks(tasks, filename="tasks.json"):
    data = [task.to_dict() for task in tasks]

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def load_tasks(filename="tasks.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return [Task.from_dict(task_data) for task_data in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []