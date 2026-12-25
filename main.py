import tkinter as tk
from tkinter import messagebox

from Code.to_do_app_code import TaskManager
from GUI.home_window import TaskApp


def main():
    root = tk.Tk()
    try:
        manager = TaskManager()
    except (OSError, ValueError) as error:
        root.withdraw()
        messagebox.showerror("Cannot load tasks",
                             f"Check tasks.txt and reopen the app.\n\n{error}",
                             parent=root)
        root.destroy()
        return

    TaskApp(root, manager)
    root.mainloop()


if __name__ == "__main__":
    main()
