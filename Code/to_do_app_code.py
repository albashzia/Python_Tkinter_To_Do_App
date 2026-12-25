from dataclasses import dataclass

from Code.file_handler import TASK_FILE, load_tasks, save_tasks


@dataclass(frozen=True)
class Task:
    description: str
    completed: bool = False


class TaskManager:
    def __init__(self, path=TASK_FILE):
        self.path = path
        self.tasks = [Task(*record) for record in load_tasks(path)]

    def save(self, tasks):
        save_tasks(self.path, tasks)
        self.tasks = tasks

    def validate(self, description, index=None):
        text = description.strip()
        if not text:
            raise ValueError("Enter a task description.")
        if "\n" in text or "\r" in text or "\0" in text:
            raise ValueError("Use a single line for each task.")
        if any(task.description == text and i != index
               for i, task in enumerate(self.tasks)):
            raise ValueError("That task already exists.")
        return text

    def add(self, description):
        self.save(self.tasks + [Task(self.validate(description))])

    def edit(self, index, description):
        text = self.validate(description, index)
        tasks = self.tasks.copy()
        tasks[index] = Task(text, tasks[index].completed)
        self.save(tasks)

    def delete(self, index):
        tasks = self.tasks.copy()
        del tasks[index]
        self.save(tasks)

    def toggle(self, index):
        task = self.tasks[index]
        tasks = self.tasks.copy()
        tasks[index] = Task(task.description, not task.completed)
        self.save(tasks)

    def filtered(self, choice):
        for index, task in enumerate(self.tasks):
            if choice == "All" or task.completed == (choice == "Completed"):
                yield index, task

    def counts(self):
        total = len(self.tasks)
        completed = sum(task.completed for task in self.tasks)
        return total, total - completed, completed
