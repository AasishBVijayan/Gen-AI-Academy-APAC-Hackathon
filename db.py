import json
import os

DB_FILE = "database.json"

def init_db():
    """Creates the database file if it doesn't exist."""
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            # We initialize it with empty lists for our two tools
            json.dump({"tasks": [], "calendar": []}, f, indent=4)

def add_task(task_description: str):
    """Appends a new task to the database."""
    init_db()
    with open(DB_FILE, "r") as f:
        data = json.load(f)
    
    data["tasks"].append({"task": task_description, "status": "pending"})
    
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_event(event_title: str, time: str):
    """Appends a new event to the calendar."""
    init_db()
    with open(DB_FILE, "r") as f:
        data = json.load(f)
    
    data["calendar"].append({"title": event_title, "time": time})
    
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)