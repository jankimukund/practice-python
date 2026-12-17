import json
import os

# 1. Task Class (Blueprint for a single task)
class Task:
    def __init__(self, task_id, title, completed=False):
        self.task_id = task_id
        self.title = title
        self.completed = completed

    def mark_done(self):
        self.completed = True

    # Convert object to dictionary for saving as JSON
    def to_dict(self):
        return {
            "id": self.task_id,
            "title": self.title,
            "completed": self.completed
        }


# 2. TaskManager Class (Manages all tasks)
class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    # Load data from JSON file and convert back into Task objects
    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.tasks = [
                    Task(item["id"], item["title"], item["completed"])
                    for item in data
                ]

    # Convert all Task objects to dictionaries and save to JSON
    def save_tasks(self):
        with open(self.filename, "w") as file:
            data = [task.to_dict() for task in self.tasks]
            json.dump(data, file, indent=4)

    def add_task(self, title):
        new_id = max([task.task_id for task in self.tasks], default=0) + 1
        new_task = Task(new_id, title)
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"Task added successfully! (ID: {new_id})")

    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks added yet.")
            return

        print("\n--- Your Task List ---")
        for task in self.tasks:
            status = "✓" if task.completed else " "
            print(f"[{status}] ID: {task.task_id} | {task.title}")

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                task.mark_done()
                self.save_tasks()
                print(f"ID {task_id} marked as completed!")
                return
        print(f"ID {task_id} not found.")

    def delete_task(self, task_id):
        initial_length = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.task_id != task_id]

        if len(self.tasks) < initial_length:
            self.save_tasks()
            print(f"ID {task_id} deleted successfully.")
        else:
            print(f"ID {task_id} not found.")


# 3. Main Menu System
def main():
    manager = TaskManager()

    while True:
        print("\n=== OOP TASK MANAGER ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                manager.add_task(title)
            else:
                print("Error: Task title cannot be empty.")
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            try:
                task_id = int(input("Enter Task ID to mark as completed: "))
                manager.complete_task(task_id)
            except ValueError:
                print("Error: Please enter a valid number.")
        elif choice == "4":
            try:
                task_id = int(input("Enter Task ID to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("Error: Please enter a valid number.")
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
