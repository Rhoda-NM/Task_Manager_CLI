from manager import TaskManager
from storage import save_tasks, load_tasks

from datetime import datetime

def  show_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return
    
    for task in tasks:
        status = "✓" if task.completed else "✗"
        due = f" | Due: {task.due_date}" if task.due_date else ""
        # print overdue if due date is past and task is not completed
        if task.isoverdue():
            due += " (Overdue)"

        print(f"ID: {task.id} | [{status}] {task.title}{due}")

def get_task_id():
    try:
        return int(input("Enter task ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None

def main():
    manager = TaskManager()
    existing_tasks = load_tasks()
    manager.load_tasks(existing_tasks)

    while True:
        print("\nTask Manager")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Mark Task Completed")
        print("4. Mark Task Incomplete")
        print("5. List Tasks")
        print("6. Search Tasks")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ").strip()
            due_date = input("Enter due date (DD/MM/YYYY)optional: ").strip()
            try:
                manager.add_task(title, due_date if due_date else None)
                print("Task added successfully.")
            except ValueError as e:
                print(e)
            save_tasks(manager.tasks)
        elif choice == "2":
            show_tasks(manager.list_tasks())
            task_id = get_task_id()
            if task_id is not None:
                if manager.remove_task(task_id):
                    print("Task removed successfully.")
                else:
                    print("Task not found.")
            save_tasks(manager.tasks)
        elif choice == "3":
            show_tasks(manager.list_tasks())
            task_id = get_task_id()
            if task_id is not None:
                if manager.mark_task_completed(task_id):
                    print("Task marked as completed.")
                else:
                    print("Task not found.")
            save_tasks(manager.tasks)
        elif choice == "4":
            show_tasks(manager.list_tasks())
            task_id = get_task_id()
            if task_id is not None:
                if manager.mark_task_incomplete(task_id):
                    print("Task marked as incomplete.")
                else:
                    print("Task not found.")
            save_tasks(manager.tasks)
        elif choice == "5":
            show_tasks(manager.list_tasks())
        elif choice == "6":
            keyword = input("Enter keyword to search: ")
            results = manager.search_tasks(keyword)
            show_tasks(results)
        elif choice == "7":
            save_tasks(manager.tasks)
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()