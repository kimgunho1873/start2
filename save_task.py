def save_task(tasks):
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def load_task():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []
