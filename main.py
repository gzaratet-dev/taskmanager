from task_manager import TaskManager


def print_menu():
    print("\n--- Welcome to the Task Manager!--- \n")
    print("1. Add a task")
    print("2. Complete a task")
    print("3. Delete a task")
    print("4. List tasks")
    print("5. Exit")
def main():

    manager = TaskManager()
    
    while True:

        print_menu()

        try:

            choice = input("\nEnter your choice: ")

            match choice:
                case "1":
                    description = input("Enter task description: ")
                    manager.add_task(description)
                case "2":
                    id = int(input("Enter task id to complete: "))
                    manager.complete_task(id)
                case "3":
                    id = int(input("Enter task id to delete: "))
                    manager.delete_task(id)
                case "4":
                    manager.list_tasks()
                case "5":
                    print("Exiting Task Manager. Goodbye!")
                    exit()
                case _:
                    print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid task id.")

if __name__ == "__main__":
    main()