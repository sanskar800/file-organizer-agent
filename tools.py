import os
import shutil

def list_files(directory="."):
    # List files in path
    try:
        return os.listdir(directory)
    except Exception as e:
        return f"Error: {e}"

def create_directory(name):
    # Create directory if missing
    try:
        os.makedirs(name, exist_ok=True)
        return f"Dir '{name}' ready."
    except Exception as e:
        return f"Error: {e}"

def move_file(source, destination):
    # Move file to target
    try:
        shutil.move(source, destination)
        return f"Moved {source} to {destination}."
    except Exception as e:
        return f"Error: {e}"
