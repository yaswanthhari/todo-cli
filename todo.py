"""Console to-do list manager with priorities and file storage."""

import os

# Keep tasks.txt next to this script, wherever it is run from
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.txt")

CYAN, GREEN, YELLOW = "\033[96m", "\033[92m", "\033[93m"
RED, GREY, BOLD, RESET = "\033[91m", "\033[90m", "\033[1m", "\033[0m"

PRIORITIES = {"1": "High", "2": "Medium", "3": "Low"}
COLOURS = {"High": RED, "Medium": YELLOW, "Low": GREEN}


# ---------- File handling ----------

def load_tasks():
    """Read tasks from the file. Each line is: status|priority|title"""
    tasks = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|", 2)
                if len(parts) == 3 and parts[1] in COLOURS:
                    status, priority, title = parts
                    tasks.append({"done": status == "1",
                                  "priority": priority,
                                  "title": title})
    except FileNotFoundError:
        pass  # first run: no file yet
    return tasks


def save_tasks(tasks):
    """Write to a temporary file first, so a crash cannot wipe the list."""
    temp_name = FILE_NAME + ".tmp"
    with open(temp_name, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(f"{int(task['done'])}|{task['priority']}|{task['title']}\n")
    os.replace(temp_name, FILE_NAME)


# ---------- Helpers ----------

def success(message):
    print(f"{GREEN}{message}{RESET}")


def error(message):
    print(f"{RED}{message}{RESET}")


def view_tasks(tasks, keyword=""):
    """Show all tasks, or only those containing the keyword."""
    if not tasks:
        print(f"{YELLOW}Your list is empty. Add your first task!{RESET}")
        return

    print(f"\n{BOLD}  No.  Status  Priority  Task{RESET}")
    print(f"{GREY}  {'-' * 44}{RESET}")
    found = False
    for number, task in enumerate(tasks, start=1):
        if keyword.lower() not in task["title"].lower():
            continue
        found = True
        mark = f"{GREEN}[x]{RESET}" if task["done"] else "[ ]"
        colour = COLOURS[task["priority"]]
        title = f"{GREY}{task['title']}{RESET}" if task["done"] else task["title"]
        print(f"  {number:<5}{mark}     {colour}{task['priority']:<10}{RESET}{title}")

    if not found:
        print(f"{YELLOW}  No matching tasks.{RESET}")

    done = sum(task["done"] for task in tasks)
    filled = done * 20 // len(tasks)
    print(f"\n  Progress: {CYAN}{'#' * filled}{'-' * (20 - filled)}{RESET} "
          f"{done}/{len(tasks)} done")


def choose_task(tasks, action):
    """Return the index of the chosen task, or None if the input is invalid."""
    view_tasks(tasks)
    if not tasks:
        return None
    text = input(f"\nTask number to {action}: ").strip()
    if text.isdecimal() and 1 <= int(text) <= len(tasks):
        return int(text) - 1
    error("Invalid task number.")
    return None


# ---------- Features ----------

def add_task(tasks):
    title = input("Task description: ").strip()
    if not title:
        error("Task cannot be empty.")
        return
    choice = input("Priority (1=High, 2=Medium, 3=Low) [2]: ").strip() or "2"
    if choice not in PRIORITIES:
        error("Invalid priority. Task not added.")
        return
    tasks.append({"done": False, "priority": PRIORITIES[choice], "title": title})
    save_tasks(tasks)
    success("Task added.")


def complete_task(tasks):
    index = choose_task(tasks, "mark as done")
    if index is not None:
        tasks[index]["done"] = True
        save_tasks(tasks)
        success("Task completed. Well done!")


def edit_task(tasks):
    index = choose_task(tasks, "edit")
    if index is None:
        return
    title = input("New description: ").strip()
    if not title:
        error("Task cannot be empty.")
        return
    tasks[index]["title"] = title
    save_tasks(tasks)
    success("Task updated.")


def remove_task(tasks):
    index = choose_task(tasks, "remove")
    if index is None:
        return
    if input(f"Remove '{tasks[index]['title']}'? (y/n): ").strip().lower() == "y":
        tasks.pop(index)
        save_tasks(tasks)
        success("Task removed.")
    else:
        print("Cancelled.")


def search_tasks(tasks):
    view_tasks(tasks, input("Search for: ").strip())


# ---------- Main loop ----------

def show_menu():
    line = "=" * 36
    print(f"\n{CYAN}{line}\n{BOLD}          TO-DO LIST MANAGER{RESET}")
    print(f"{CYAN}{line}{RESET}")
    options = ["Add task", "View tasks", "Mark as done", "Edit task",
               "Remove task", "Search tasks"]
    for number, label in enumerate(options, start=1):
        print(f"  {YELLOW}[{number}]{RESET} {label}")
    print(f"  {YELLOW}[q]{RESET} Quit")
    print(f"{CYAN}{'-' * 36}{RESET}")


def main():
    os.system("")  # enables ANSI colours in the Windows terminal
    tasks = load_tasks()
    actions = {"1": add_task, "2": view_tasks, "3": complete_task,
               "4": edit_task, "5": remove_task, "6": search_tasks}

    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()
        if choice == "q":
            break
        if choice in actions:
            actions[choice](tasks)
        else:
            error("Invalid choice. Try again.")

    print(f"{CYAN}Your tasks are saved. Goodbye!{RESET}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
