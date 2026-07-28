import os

PLUGIN_INFO = {
    "name": "File Info",
    "version": "1.0",
    "author": "you",
    "description": "Shows details about a file on your computer",
}


def run():
    print("\nFile Info Plugin")
    path = input("Enter a file path: ").strip()

    if not os.path.exists(path):
        print("That file doesn't exist.")
        return

    size = os.path.getsize(path)
    modified = os.path.getmtime(path)

    print(f"Path: {os.path.abspath(path)}")
    print(f"Size: {size} bytes")
    print(f"Last modified (timestamp): {modified}")
    print(f"Is directory: {os.path.isdir(path)}")