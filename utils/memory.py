"""
Memory system — stores user data in a JSON file.
JARVIS can remember things about Kriti across sessions!
"""

import json
import os
from datetime import datetime

MEMORY_FILE = "jarvis_memory.json"

def load_memory() -> dict:
    """Load memory from JSON file"""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {
        "user_name": "Kriti",
        "conversations": [],
        "preferences": {},
        "notes": [],
        "created": str(datetime.now())
    }

def save_memory(data: dict):
    """Save memory to JSON file"""
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)

def remember(key: str, value):
    """Store a specific piece of info"""
    memory = load_memory()
    memory["preferences"][key] = value
    save_memory(memory)

def recall(key: str):
    """Retrieve a specific piece of info"""
    memory = load_memory()
    return memory["preferences"].get(key)

def add_conversation(user_msg: str, jarvis_reply: str):
    """Save a conversation exchange"""
    memory = load_memory()
    memory["conversations"].append({
        "time": str(datetime.now()),
        "user": user_msg,
        "jarvis": jarvis_reply
    })
    # Keep only last 50 conversations
    memory["conversations"] = memory["conversations"][-50:]
    save_memory(memory)

def add_note(note: str):
    """Save a note"""
    memory = load_memory()
    memory["notes"].append({
        "time": str(datetime.now()),
        "note": note
    })
    save_memory(memory)

def get_notes() -> list:
    """Get all saved notes"""
    memory = load_memory()
    return memory["notes"]