import json
import os

FILE_NAME = "tasks.json"

# Load tasks
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        tasks = json.load(file)
else:
    tasks = []


def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task():
    title = input("Task title: ")
    priority = input("Priority (low/medium/high): ")
    due_date = input("Due date (optional): ")

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "status": "pending"
    }

    tasks.append(task)
    save_tasks()
    print("Task added!")


def list_tasks():
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Priority: {task['priority']} | "
            f"Due: {task['due_date']} | "
            f"Status: {task['status']}"
        )


def complete_task():
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            save_tasks()
            print("Task completed!")
            return

    print("Task not found.")


def delete_task():
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks()
            print("Task deleted!")
            return

    print("Task not found.")


while True:
    print("\n--- TASK MANAGER ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        list_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")