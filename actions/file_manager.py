"""
File and folder management.
"""

import os
import subprocess

def create_file(filename: str, content: str = "") -> str:
    """Create a new file"""
    try:
        with open(filename, "w") as f:
            f.write(content)
        return f"Created file {filename} Kriti! ✅"
    except Exception as e:
        return f"Couldn't create file: {str(e)}"

def open_file(filepath: str) -> str:
    """Open a file"""
    try:
        os.startfile(filepath)
        return f"Opening {filepath} bestie!"
    except Exception as e:
        return f"Couldn't open file: {str(e)}"

def delete_file(filepath: str) -> str:
    """Delete a file"""
    try:
        os.remove(filepath)
        return f"Deleted {filepath} Kriti!"
    except Exception as e:
        return f"Couldn't delete: {str(e)}"

def create_folder(folder_name: str) -> str:
    """Create a new folder"""
    try:
        os.makedirs(folder_name, exist_ok=True)
        return f"Created folder {folder_name} bestie! 📁"
    except Exception as e:
        return f"Couldn't create folder: {str(e)}"

def list_files(folder: str = ".") -> str:
    """List files in a folder"""
    try:
        files = os.listdir(folder)
        return "Files: " + ", ".join(files[:10])
    except Exception as e:
        return f"Couldn't list files: {str(e)}"