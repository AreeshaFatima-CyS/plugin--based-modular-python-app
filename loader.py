import os
import importlib
import datetime

PLUGIN_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plugins")
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plugin_activity.log")


def log(message):
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{stamp}] {message}\n")


class PluginManager:
    def __init__(self):
        self.plugins = {}
        self.disabled = set()

    def discover(self):
        import sys
        if PLUGIN_FOLDER not in sys.path:
            sys.path.insert(0, PLUGIN_FOLDER)

        self.plugins = {}
        found_files = [f for f in os.listdir(PLUGIN_FOLDER) if f.endswith(".py") and not f.startswith("_")]

        for filename in found_files:
            name = filename[:-3]
            try:
                module = importlib.import_module(name)
                importlib.reload(module)
            except Exception as error:
                log(f"Failed to load plugin '{name}': {error}")
                continue

            if not hasattr(module, "run"):
                log(f"Skipped '{name}' - no run() function found")
                continue

            info = getattr(module, "PLUGIN_INFO", {})
            self.plugins[name] = {
                "module": module,
                "name": info.get("name", name),
                "version": info.get("version", "1.0"),
                "author": info.get("author", "unknown"),
                "description": info.get("description", "No description provided"),
            }
            log(f"Loaded plugin '{name}'")

        return self.plugins

    def toggle(self, key):
        if key in self.disabled:
            self.disabled.remove(key)
            log(f"Enabled plugin '{key}'")
        else:
            self.disabled.add(key)
            log(f"Disabled plugin '{key}'")

    def run(self, key):
        if key in self.disabled:
            print("That plugin is currently disabled. Enable it first.")
            return

        plugin = self.plugins.get(key)
        if not plugin:
            print("Plugin not found.")
            return

        try:
            plugin["module"].run()
            log(f"Ran plugin '{key}'")
        except Exception as error:
            print(f"Something went wrong while running '{key}': {error}")
            log(f"Error running plugin '{key}': {error}")