tasks = []


name = input("Enter your name:")
print(f"Welcome, {name}!")

def add_task():
    task = input("Enter a task:")
    tasks.append(task)
    print(f"{name}, Your task is: {tasks}")
    

def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("Your tasks:")
        for task in tasks:
            print(task)


while True:
    print("\n TO DO LIST ")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    try:
        choice = int(input("Choose an option:"))

        if choice == 1:
            add_task()

        elif choice == 2:
            view_tasks()

        elif choice == 3:
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose 1-3.")
    except ValueError:
        print("Please  enter numbers only.")



        
    