from pathlib import Path


TASK_FILE = Path(__file__).resolve().parent.parent / "tasks.txt"


def load_tasks(path):
    records = []
    try:
        with open(path, encoding="utf-8") as source:
            for line in source:
                status, _, text = line.rstrip("\n").partition("\t")
                if status not in ("0", "1") or not text.strip():
                    raise ValueError("Invalid task record on line " + str(len(records) + 1))
                records.append((text, status == "1"))
    except FileNotFoundError:
        pass
    return records


def save_tasks(path, tasks):
    # Replace only after a complete write so a failed save keeps the old file.
    temporary = path.with_name(path.name + ".tmp")
    with open(temporary, "w", encoding="utf-8") as output:
        for task in tasks:
            output.write(f"{int(task.completed)}\t{task.description}\n")
    temporary.replace(path)
