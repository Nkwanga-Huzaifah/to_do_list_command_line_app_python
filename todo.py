#to-do list console app
tasks = []

#function one
def display_menu():
    print("\n===TO-DO LIST===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

#function two
def view_tasks():
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


#function three
def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added Successfully.")

#funtction four
def delete_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number: "))
            removed = tasks.pop(number - 1)
            print(f"{removed} deleted successfully.")

        except:
            print("Invalid task number.")


while True:
    display_menu()

    choice = input("\nChoose an option: ")

    if choice == "1":
        view_tasks()

    elif choice == "2":
        add_task()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")