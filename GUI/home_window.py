import tkinter as tk
from tkinter import font
from tkinter import messagebox, simpledialog, ttk


class TaskApp:
    def __init__(self, root, manager):
        self.root = root
        self.manager = manager
        root.title("My Tasks | To-Do App")
        root.geometry("720x520")
        root.minsize(600, 400)
        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure(".", background="#f1f5f9", foreground="#183047")
        style.configure("TButton", width=16, padding=7)
        style.configure("Accent.TButton", background="#14665e", foreground="white")
        style.map("Accent.TButton", background=[("active", "#104f49")])
        style.configure("TEntry", padding=7)
        self.heading = font.nametofont("TkDefaultFont").copy()
        self.heading.configure(size=18, weight="bold")
        self.done_font = font.nametofont("TkDefaultFont").copy()
        self.done_font.configure(overstrike=True)
        style.configure("Treeview", rowheight=self.done_font.metrics("linespace") + 14,
                        background="white", fieldbackground="white")
        style.map("Treeview", background=[("selected", "#245981")],
                  foreground=[("selected", "white")])

        panel = ttk.Frame(root, padding=20)
        panel.pack(fill="both", expand=True)
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(3, weight=1)
        ttk.Label(panel, text="My tasks", font=self.heading).grid(row=0, sticky="w")

        entry_row = ttk.Frame(panel)
        entry_row.grid(row=1, sticky="ew", pady=12)
        self.entry = ttk.Entry(entry_row)
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry.bind("<Return>", self.add_to_list)
        self.entry.focus_set()
        ttk.Button(entry_row, text="Add Task", style="Accent.TButton",
                   command=self.add_to_list).pack()

        filters = ttk.Frame(panel)
        filters.grid(row=2, sticky="ew", pady=(0, 10))
        self.choice = tk.StringVar(value="All")
        for choice in ("All", "Pending", "Completed"):
            ttk.Radiobutton(filters, text=choice, value=choice, variable=self.choice,
                            command=self.refresh).pack(side="left", padx=(0, 14))
        self.stats = ttk.Label(panel)
        self.stats.grid(row=0, sticky="e")

        self.list_box = ttk.Treeview(panel, columns=("task", "status"),
                                     show="headings", selectmode="browse")
        self.list_box.heading("task", text="Task", anchor="w")
        self.list_box.tag_configure("Completed", foreground="#39665e",
                                    background="#e8f5ef", font=self.done_font)
        self.list_box.heading("status", text="Status", anchor="w")
        self.list_box.column("status", width=125, stretch=False)
        self.list_box.grid(row=3, column=0, sticky="nsew")
        scroll = ttk.Scrollbar(panel, command=self.list_box.yview)
        scroll.grid(row=3, column=1, sticky="ns")
        self.list_box.configure(yscrollcommand=scroll.set)

        self.actions = ttk.Frame(panel)
        self.actions.grid(row=4, sticky="ew", pady=12)
        for label, command in (("Edit Task", self.edit), ("Delete Task", self.delete)):
            ttk.Button(self.actions, text=label, command=command).pack(side="left", padx=(0, 8))
        self.toggle_button = ttk.Button(self.actions, text="Mark Completed", command=self.toggle)
        self.toggle_button.pack(side="right")
        self.list_box.bind("<<TreeviewSelect>>", self.update_button)
        self.message = ttk.Label(panel, foreground="#14665e")
        self.message.grid(row=5, sticky="w")
        self.refresh()

    def refresh(self):
        self.list_box.delete(*self.list_box.get_children())
        self.message.configure(text="")
        total, pending, completed = self.manager.counts()
        self.stats.configure(text=f"Total {total}     Pending {pending}     Completed {completed}")
        for index, task in self.manager.filtered(self.choice.get()):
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
            if self.choice.get() == "Completed":
                self.choice.set("Pending")
                self.refresh()
                self.message.configure(text="Task added.")
            self.list_box.yview_moveto(1)

    def selected(self):
        selection = self.list_box.selection()
        if not selection:
            messagebox.showwarning("No task selected", "Select a task first.")
            return None
        return int(selection[0])

    def edit(self):
        index = self.selected()
        if index is not None:
            text = simpledialog.askstring("Edit Task", "Task description",
                                          initialvalue=self.manager.tasks[index].description,
                                          parent=self.root)
            if text is not None:
                self.change("Task updated.", self.manager.edit, index, text)

    def delete(self):
        index = self.selected()
        if index is not None and messagebox.askyesno("Delete Task", "Delete the selected task?"):
            self.change("Task deleted.", self.manager.delete, index)

    def update_button(self, event):
        selection = self.list_box.selection()
        completed = selection and self.manager.tasks[int(selection[0])].completed
        self.toggle_button.configure(text="Mark Pending" if completed else "Mark Completed")

    def toggle(self):
        index = self.selected()
        if index is not None:
            self.change("Status updated.", self.manager.toggle, index)
