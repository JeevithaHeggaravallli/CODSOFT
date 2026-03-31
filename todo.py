tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available")
    else:
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == '2':
        show_tasks()

    elif choice == '3':
        show_tasks()
        num = int(input("Enter task number to update: "))
        if 0 < num <= len(tasks):
            tasks[num - 1] = input("Enter new task: ")
            print("Task updated!")
        else:
            print("Invalid number")

    elif choice == '4':
        show_tasks()
        num = int(input("Enter task number to delete: "))
        if 0 < num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted!")
        else:
            print("Invalid number")

    elif choice == '5':
        print("Exiting...")
        break

    else:
        print("Invalid choice")