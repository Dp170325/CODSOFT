def main():
    print("TODO App — welcome!")
    print("This program will manage your tasks.")

if __name__ == "__main__":
    main()



from todo import add_task, get_tasks, mark_complete, update_task, delete_task

print("TODO App — welcome!")

add_task("Learn Python")
add_task("Make App")

print("All tasks:", get_tasks())

mark_complete(1)
print("After completing task 1:", get_tasks())

update_task(2, "Make a Simple To-Do App")
print("After updating task 2:", get_tasks())

delete_task(1)
print("After deleting task 1:", get_tasks())

from todo import add_task, get_tasks, update_task, delete_task, mark_complete

def show_menu():
    print("\n--- TO-DO APP MENU ---")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Mark Task Complete")
    print("5. Delete Task")
    print("6. Exit")

def main():
    print("Welcome to Simple To-Do App!")

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)
            print("Task added!")

        elif choice == "2":
            tasks = get_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for t in tasks:
                    status = "✔️" if t["completed"] else "❌"
                    print(f"{t['id']}. {t['title']} [{status}]")

        elif choice == "3":
            task_id = int(input("Enter task ID to update: "))
            new_title = input("Enter new title: ")
            if update_task(task_id, new_title):
                print("Task updated!")
            else:
                print("Task not found.")

        elif choice == "4":
            task_id = int(input("Enter task ID to mark complete: "))
            if mark_complete(task_id):
                print("Task marked as complete!")
            else:
                print("Task not found.")

        elif choice == "5":
            task_id = int(input("Enter task ID to delete: "))
            if delete_task(task_id):
                print("Task deleted!")
            else:
                print("Task not found.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
