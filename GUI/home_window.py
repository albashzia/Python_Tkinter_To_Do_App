import tkinter as tk
from tkinter import messagebox, simpledialog, ttk


class TaskApp:
    def __init__(self, root, manager):
        self.root = root
        self.manager = manager
        root.title("My Tasks | To-Do App")
        root.geometry("720x520")
        root.minsize(580, 380)

        panel = ttk.Frame(root, padding=20)
        panel.pack(fill="both", expand=True)
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(3, weight=1)
        ttk.Label(panel, text="My tasks", font="TkHeadingFont").grid(row=0, sticky="w")

        entry_row = ttk.Frame(panel)
        entry_row.grid(row=1, sticky="ew", pady=12)
        self.entry = ttk.Entry(entry_row)
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry.bind("<Return>", self.add_to_list)
        self.entry.focus_set()
        ttk.Button(entry_row, text="Add Task", command=self.add_to_list).pack()

        self.list_box = ttk.Treeview(panel, columns=("task", "status"),
                                     show="headings", selectmode="browse")
        self.list_box.heading("task", text="Task", anchor="w")
        self.list_box.heading("status", text="Status", anchor="w")
        self.list_box.column("status", width=125, stretch=False)
        self.list_box.grid(row=3, column=0, sticky="nsew")
        scroll = ttk.Scrollbar(panel, command=self.list_box.yview)
        scroll.grid(row=3, column=1, sticky="ns")
        self.list_box.configure(yscrollcommand=scroll.set)

        self.actions = ttk.Frame(panel)
        self.actions.grid(row=4, sticky="ew", pady=12)
        self.message = ttk.Label(panel)
        self.message.grid(row=5, sticky="w")
        self.refresh()

    def refresh(self):
        self.list_box.delete(*self.list_box.get_children())
        for index, task in self.manager.filtered("All"):
            status = "Completed" if task.completed else "Pending"
            self.list_box.insert("", "end", iid=str(index),
                                 values=(task.description, status), tags=(status,))

    def change(self, message, operation, *args):
        try:
            operation(*args)
        except ValueError as error:
            messagebox.showwarning("Check task", str(error))
            return False
        except OSError as error:
            messagebox.showerror("Could not save tasks", str(error))
            return False
        self.refresh()
        self.message.configure(text=message)
        return True

    def add_to_list(self, event=None):
        if self.change("Task added.", self.manager.add, self.entry.get()):
            self.entry.delete(0, "end")
            self.list_box.yview_moveto(1)
