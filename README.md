# Python Tkinter To-Do App

A desktop task list that saves changes locally. It uses Python, Tkinter, ttk and the Python standard library.

## Getting started

Use Python 3.7 or newer with Tkinter and a graphical desktop. Run `python -m tkinter` to check that Tkinter opens a window. No third-party Python packages are required.

Clone the repository with Git and start the app from its root folder.

```bash
git clone https://github.com/albashzia/Python_Tkinter_To_Do_App.git
cd Python_Tkinter_To_Do_App
python main.py
```

## Using the app

- Type a single-line description and press Enter or click **Add Task**. Empty descriptions and exact duplicates are rejected.
- Select a row and click **Edit Task** to rename it or **Delete Task** to remove it after confirmation.
- Use **Mark Completed** or **Mark Pending** to change the selected task's status.
- Choose **All**, **Pending** or **Completed** to filter the list. The counts always cover all tasks.

## Local storage

The first successful change creates `tasks.txt` beside `main.py`. Each change writes a temporary file and replaces the saved list. The project folder must be writable. Use one app window at a time to avoid conflicting saves.

Each UTF-8 line contains a status (`0` for pending or `1` for completed), a tab and the task description. Only the first tab separates fields. The app loads the file at startup. If it cannot read the file or finds an invalid record, it shows an error and exits to protect the data. Back up the file before correcting it, then reopen the app.

Git ignores both personal tasks and temporary saves. Cloning the repository starts you with an empty list.

## Project structure

```text
Python_Tkinter_To_Do_App/
|-- Code/
|   |-- file_handler.py     # Local file operations
|   `-- to_do_app_code.py   # Task operations and validation
|-- GUI/
|   `-- home_window.py      # Tkinter interface
|-- main.py                 # Entry point
|-- tasks.txt               # Created locally on first save
|-- .gitignore
`-- README.md
```

## Author

[albashzia](https://github.com/albashzia)
