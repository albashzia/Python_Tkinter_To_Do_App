from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    description: str
    completed: bool = False


class TaskManager:
    def __init__(self):
        self.tasks = []

    def validate(self, description, index=None):
        text = description.strip()
        if not text:
            raise ValueError("Enter a task description.")
        if any(task.description == text and i != index
               for i, task in enumerate(self.tasks)):
            raise ValueError("That task already exists.")
        return text

    def add(self, description):
        self.tasks.append(Task(self.validate(description)))

    def edit(self, index, description):
        text = self.validate(description, index)
        self.tasks[index] = Task(text, self.tasks[index].completed)

    def delete(self, index):
        del self.tasks[index]

    def toggle(self, index):
        task = self.tasks[index]
        self.tasks[index] = Task(task.description, not task.completed)

    def filtered(self, choice):
        for index, task in enumerate(self.tasks):
            if choice == "All" or task.completed == (choice == "Completed"):
                yield index, task

    def counts(self):
        total = len(self.tasks)
        completed = sum(task.completed for task in self.tasks)
        return total, total - completed, completed
