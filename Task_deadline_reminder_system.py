tasks = []

def add_task():
    task = input("Enter task description: ")
    deadline = input("Enter deadline: ")
    tasks.append({
        "task": task,
        "deadline": deadline
    })
    print("Task added successfully")

def view_tasks():
    if not tasks:
        print("No tasks found")
    else:
        for t in tasks:
            print("Task:", t["task"], "| Deadline:", t["deadline"])

def main():
    while True:
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

main()
