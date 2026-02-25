import json
import os

FILE_NAME = "tasks.json"

# ---------- Load Tasks ----------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# ---------- Save Tasks ----------
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# ---------- Show Tasks ----------
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\nYour To-Do List:")
    for i, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else "✘"
        print(f"{i}. {task['title']} [{status}]")

# ---------- Add Task ----------
def add_task(tasks):
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added successfully!")

# ---------- Update Task ----------
def update_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to update: "))
        tasks[num - 1]["title"] = input("Enter new task name: ")
        save_tasks(tasks)
        print("Task updated!")
    except:
        print("Invalid choice.")

# ---------- Mark Complete ----------
def mark_complete(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to mark complete: "))
        tasks[num - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as completed!")
    except:
        print("Invalid choice.")

# ---------- Delete Task ----------
def delete_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)
        save_tasks(tasks)
        print("Task deleted!")
    except:
        print("Invalid choice.")

# ---------- Main Program ----------
def main():
    tasks = load_tasks()

    while True:
        print("\n====== TO-DO LIST ======")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Mark Task Complete")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            mark_complete(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

main()