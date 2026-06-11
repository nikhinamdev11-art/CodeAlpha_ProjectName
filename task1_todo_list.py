# Task 1: To-Do List
tasks = []

while True:
    print("\n1. Add Task\n2. View Tasks\n3. Remove Task\n4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
    elif choice == "2":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
    elif choice == "3":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
        idx = int(input("Task number to remove: ")) - 1
        if 0 <= idx < len(tasks):
            tasks.pop(idx)
    elif choice == "4":
        break
