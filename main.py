# Simple Command-Line To-Do List App

tasks = []

def add_task(task):
    tasks.append({"task": task, "done": False})
    print(f"Added: {task}")

def view_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        for i, t in enumerate(tasks):
            status = "Done" if t["done"] else "Not Done"
            print(f"{i+1}. {t['task']} [{status}]")

def mark_done(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print("Marked as done!")
    else:
        print("Invalid task number.")

def delete_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"Deleted: {removed['task']}")
    else:
        print("Invalid task number.")

while True:
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark done")
    print("4. Delete task")
    print("5. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        view_tasks()
        index = int(input("Task number to mark done: ")) - 1
        mark_done(index)
    elif choice == "4":
        view_tasks()
        index = int(input("Task number to delete: ")) - 1
        delete_task(index)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
