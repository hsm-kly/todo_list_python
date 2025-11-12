"""
A simple TODO list application that allows users to create, view, and remove tasks.
Each task has a name, description, and priority level. The tasks are saved to a CSV file.
"""

import csv


class Task():
    # Initialize a Task with name, description, and priority
    def __init__(self, name, description,  priority):
        self.name = name
        self.description = description
        self.priority = priority


class todo_list():
    # Initialize a todo_list with an empty list of tasks
    def __init__(self):
        self.list = []
    # Add a task to the todo_list
    def add_task(self, task):
        self.list.append(task)
    # Remove a task from the todo_list
    def remove_task(self, task):
        self.list.remove(task)
    # Get the list of tasks
    def get_tasks(self):
        return self.list
    # Save the tasks to a CSV file
    def save_to_file(self):
        with open('tasks.csv' , 'w', newline='') as csvfile:
            task_writer = csv.writer(csvfile, delimiter=' ', quotechar="|", quoting=csv.QUOTE_MINIMAL)

            for task in self.list:
                task_writer.writerow([task.name, task.description, task.priority])


if __name__ == "__main__":
    print("This is a TODO list module.")
    print("You can create Task objects and manage them using the todo_list class.")
    continue_running = True
    todo_list = todo_list()


    def create_task():
        # Prompt user for task details
        task_name = input("Enter task name: ")
        task_description = input("Enter task description: ")
        task_priority = input("Enter task priority (Low/Medium/High): ")
        task = Task(task_name, task_description, task_priority)
        print(f"Created task: {task.name}, {task.description}, {task.priority}")
        confirmation = input("Do you want to add this task to the todo list? (y/n): ")
        if confirmation.lower() == 'y':
            todo_list.add_task(task)
            print("Task added to the todo list.")
            todo_list.save_to_file()
            print("Todo list saved to tasks.csv.")
        else:
            print("Task not added.")


    def remove_task_from_list():
        # Prompt user for task name to remove
        task_name_to_remove = input("Enter the name of the task to remove: ")
        edit_mode = True
        while edit_mode:
            task_to_remove = None
            for task in todo_list.get_tasks():
                if task.name == task_name_to_remove:
                    task_to_remove = task
                    break
            if task_to_remove:
                todo_list.remove_task(task_to_remove)
                print(f"Task '{task_name_to_remove}' removed from the todo list.")
                todo_list.save_to_file()
                print("Todo list updated and saved to tasks.csv.")
                edit_mode = False
            elif task_name_to_remove.lower() == 'exit':
                edit_mode = False
            else:
                print(f"No task found with the name '{task_name_to_remove}'.")
                task_name_to_remove = input("Enter the name of the task to remove: ")


    def menu():
        print("Menu:")
        print("1. Create a new task")
        print("2. Remove a task")
        print("3. View all tasks")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        return choice


    while continue_running:
        choice = menu()
        if choice == '1':
            create_task()
        elif choice == '2':
            remove_task_from_list()
        elif choice == '3':
            print("Current todo list: ")
            for task in todo_list.get_tasks():
                print(f"- {task.name}: {task.description} (Priority: {task.priority})")
        elif choice == '4':
            continue_running = False
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
            choice = input("Enter your choice (1-4): ")
