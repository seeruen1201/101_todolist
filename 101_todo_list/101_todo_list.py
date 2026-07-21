print("I amde a mistake")
import sys
tasks = []

def view_tasks(tasks):
    print("Your Tasks:  ")
    if not tasks:
        print("No Task Yet")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def add_tasks(tasks):
    task = input("Enter a task:  ")
    tasks.append(task)

def delete_tasks(tasks):
    if not tasks:
        print("No Task to Delete")
    else:
        print("Your Tasks: ")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
        try:
            delete=int(input("Which Task U Want to Delete:  "))
        except ValueError:
            print("Please Type a Valid Number!")
            return
        if 1 <= delete <= len(tasks):
            confirm=input((f"Are U Sure to Delete {tasks[delete-1]}? [Y/N]"))
            if confirm.upper() == "Y":
                tasks.pop(delete-1)
                print("Task Deleted!")
        else:
            print("Invalid Task Number!")

def quit_program():
    print("Have a Good Day! Byeee :)") 
    sys.exit()

def show_menu():
    print("===== My To Do List =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Quit")
    print("========================")

def main():
    while True:
        show_menu()

        choice = input("Choose an option:  ")

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_tasks(tasks)

        elif choice == "3":
            delete_tasks(tasks)

        elif choice == "4":
            quit_program()

        print()

if __name__ =="__main__":
    main()