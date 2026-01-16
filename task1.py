import json

class Task:
    def __init__(self, title, status="Pending"):
        self.title = title
        self.status = status

    def mark_complete(self):
        self.status = "Completed"

class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))

    def show_tasks(self):
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task.title} - {task.status}")

    def save_tasks(self, filename="tasks.json"):
        with open(filename, "w") as f:
            json.dump([task.__dict__ for task in self.tasks], f)

# Example usage
todo = ToDoList()
todo.add_task("Finish Python project")
todo.add_task("Read a book")
todo.show_tasks()
todo.tasks[0].mark_complete()
todo.show_tasks()
todo.save_tasks()
