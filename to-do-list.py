import json
import os
from datetime import datetime

# --- Configuration ---
DATA_FILE = "todo_tasks.json"

# --- Task Management Logic ---
def load_tasks():
    """Load tasks from a JSON file on startup."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_tasks(tasks):
    """Save the current task list to a JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(tasks):
    """Add a new task with title, priority, and due date."""
    print("\n--- Add New Task ---")
    title = input("Task description: ").strip()
    if not title:
        print("❌ Task title cannot be empty.")
        return

    print("Priority: [1] High, [2] Medium, [3] Low")
    p_choice = input("Select (default 2): ").strip()
    priority = {"1": "High", "2": "Medium", "3": "Low"}.get(p_choice, "Medium")
    
    due_date = input("Due Date (YYYY-MM-DD) or enter for none: ").strip()
    
    task = {
        "id": len(tasks) + 1 if not tasks else max(t['id'] for t in tasks) + 1,
        "title": title,
        "priority": priority,
        "due_date": due_date if due_date else "N/A",
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully!")

def display_tasks(tasks, filter_type="all"):
    """Display tasks with filtering and ID system."""
    filtered = tasks
    if filter_type == "pending":
        filtered = [t for t in tasks if not t['completed']]
    elif filter_type == "completed":
        filtered = [t for t in tasks if t['completed']]

    if not filtered:
        print(f"\nNo {filter_type} tasks found.")
        return

    print(f"\n--- {filter_type.upper()} TASKS ---")
    header = f"{'ID':<4} | {'Status':<10} | {'Priority':<8} | {'Task':<25} | {'Due Date'}"
    print(header)
    print("-" * len(header))
    
    for t in filtered:
        status = "[DONE]" if t['completed'] else "[PENDING]"
        print(f"{t['id']:<4} | {status:<10} | {t['priority']:<8} | {t['title']:<25} | {t['due_date']}")

def update_task_status(tasks):
    """Mark a task as completed/pending."""
    try:
        task_id = int(input("\nEnter Task ID to toggle status: "))
        for t in tasks:
            if t['id'] == task_id:
                t['completed'] = not t['completed']
                save_tasks(tasks)
                state = "Completed" if t['completed'] else "Pending"
                print(f"✅ Task {task_id} marked as {state}.")
                return
        print("❌ Task ID not found.")
    except ValueError:
        print("❌ Please enter a valid numerical ID.")

def delete_task(tasks):
    """Remove a task from the list."""
    try:
        task_id = int(input("\nEnter Task ID to delete: "))
        for i, t in enumerate(tasks):
            if t['id'] == task_id:
                tasks.pop(i)
                save_tasks(tasks)
                print(f"✅ Task {task_id} deleted.")
                return
        print("❌ Task ID not found.")
    except ValueError:
        print("❌ Invalid input.")

def edit_task(tasks):
    """Edit an existing task's title or priority."""
    try:
        task_id = int(input("\nEnter Task ID to edit: "))
        for t in tasks:
            if t['id'] == task_id:
                new_title = input(f"New title (leave blank to keep '{t['title']}'): ").strip()
                if new_title: t['title'] = new_title
                
                print("New Priority: [1] High, [2] Medium, [3] Low")
                p_choice = input("Select (leave blank to skip): ").strip()
                if p_choice in ["1", "2", "3"]:
                    t['priority'] = {"1": "High", "2": "Medium", "3": "Low"}[p_choice]
                
                save_tasks(tasks)
                print("✅ Task updated.")
                return
        print("❌ Task ID not found.")
    except ValueError:
        print("❌ Invalid input.")

def search_tasks(tasks):
    """Search for tasks by keyword in the title."""
    query = input("\nEnter search keyword: ").lower().strip()
    results = [t for t in tasks if query in t['title'].lower()]
    display_tasks(results, f"Search Results for '{query}'")

# --- Main Interface ---
def main():
    tasks = load_tasks()
    
    while True:
        print("\n" + "═"*40)
        print("📝 PRO TO-DO LIST MANAGER")
        print("═"*40)
        print("1. View All Tasks      5. Mark Done/Pending")
        print("2. Add New Task        6. Filter: Pending")
        print("3. Edit Task           7. Filter: Completed")
        print("4. Delete Task         8. Search Tasks")
        print("9. Exit")
        
        choice = input("\nAction (1-9): ").strip()
        
        if choice == '1': display_tasks(tasks)
        elif choice == '2': add_task(tasks)
        elif choice == '3': edit_task(tasks)
        elif choice == '4': delete_task(tasks)
        elif choice == '5': update_task_status(tasks)
        elif choice == '6': display_tasks(tasks, "pending")
        elif choice == '7': display_tasks(tasks, "completed")
        elif choice == '8': search_tasks(tasks)
        elif choice == '9':
            print("💾 Data saved. Goodbye!")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
