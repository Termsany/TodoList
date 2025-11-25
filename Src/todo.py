from typing import List, Optional

class Task:
    def __init__(self, task_id: int, title: str, description: str, status: str = "todo"):
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status  

    def __repr__(self):
        return f"[{self.id}] {self.title} - {self.status}"

class TodoList:
    VALID_STATUSES = {"todo", "in_progress", "done"}

    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str) -> Task:
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def remove_task(self, task_id: int) -> bool:
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_status(self, task_id: int, status: str) -> bool:
        if status not in self.VALID_STATUSES:
            print("Invalid status! Use: todo, in_progress, done")
            return False

        task = self.get_task(task_id)
        if task:
            task.status = status
            return True
        return False

    def get_all_tasks(self) -> List[Task]:
        return self.tasks

    def filter_tasks(self, status: str) -> List[Task]:
        if status not in self.VALID_STATUSES:
            print("Invalid status! Use: todo, in_progress, done")
            return []
        return [task for task in self.tasks if task.status == status]


# -------------------------
# MENU LOOP
# -------------------------

def menu():
    todo = TodoList()

    while True:
        print("\n==== TODO LIST MENU ====")
        print("1. Add task")
        print("2. Remove task")
        print("3. Get task")
        print("4. Update task status")
        print("5. Show all tasks")
        print("6. Filter tasks by status")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter title: ")
            description = input("Enter description: ")
            task = todo.add_task(title, description)
            print(f"Task added: {task}")

        elif choice == "2":
            task_id = int(input("Enter task ID to remove: "))
            if todo.remove_task(task_id):
                print("Task removed.")
            else:
                print("Task not found.")

        elif choice == "3":
            task_id = int(input("Enter task ID: "))
            task = todo.get_task(task_id)
            print(task if task else "Task not found.")

        elif choice == "4":
            task_id = int(input("Enter task ID: "))
            status = input("Enter new status (todo, in_progress, done): ")
            if todo.update_status(task_id, status):
                print("Status updated.")
            else:
                print("Failed to update status.")

        elif choice == "5":
            tasks = todo.get_all_tasks()
            print("All Tasks:")
            for t in tasks:
                print(t)

        elif choice == "6":
            status = input("Enter status to filter by (todo, in_progress, done): ")
            tasks = todo.filter_tasks(status)
            print(f"Tasks with status '{status}':")
            for t in tasks:
                print(t)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


# Run the menu
if __name__ == "__main__":
    menu()
