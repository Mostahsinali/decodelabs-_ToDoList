"""
DecodeLabs Industrial Training Kit — Project 1
The To-Do List
------------------------------------------------
Goal   : Build a program where users can add tasks to a list and view them.
Skill  : Lists (append & print loops), enumerate()
Bonus  : Persistence — tasks saved to a JSON file so they survive
         between runs (RAM is volatile, disk is not).
"""

import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from disk (persistence). Returns an empty list if no file exists."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save the current task list to disk."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(tasks):
    """Add a new task to the list."""
    task = input("Enter the task: ").strip()
    if task == "":
        print("⚠️  Task cannot be empty.\n")
        return
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task added: '{task}'\n")


def view_tasks(tasks):
    """Display all tasks using enumerate() — the professional way."""
    if not tasks:
        print("📭 Your to-do list is empty.\n")
        return
    print("\n📋 YOUR TASKS:")
    for index, task in enumerate(tasks, start=1):
        print(f"  {index}. {task}")
    print()


def delete_task(tasks):
    """Remove a task by its displayed number."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"🗑️  Removed: '{removed}'\n")
        else:
            print("⚠️  Invalid task number.\n")
    except ValueError:
        print("⚠️  Please enter a valid number.\n")


def show_menu():
    print("=" * 40)
    print("       📝  TO-DO LIST — DecodeLabs")
    print("=" * 40)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")


def main():
    tasks = load_tasks()  # my_tasks = [] on first run, or loaded from disk

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("👋 Goodbye! Your tasks are saved.")
            break
        else:
            print("⚠️  Invalid option. Please choose 1-4.\n")


if __name__ == "__main__":
    main()
