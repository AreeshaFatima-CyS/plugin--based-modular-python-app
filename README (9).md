# Plugin-Based Modular Python App

A small CLI app that loads its features from separate plugin files instead of
having everything baked into one script. Drop a new plugin file into the
`plugins` folder and it shows up in the menu automatically, no need to touch
the core code.

## Folder Structure

```
plugin_app/
  main.py
  core/
    loader.py
  plugins/
    calculator.py
    file_info.py
    text_tools.py
  plugin_activity.log   (created automatically once you run something)
```

## Running It

```
cd plugin_app
python3 main.py
```

You'll see a menu listing every plugin that was found, whether it's
currently enabled, and a short description. From there you can run a
plugin, enable/disable one, reload the plugin list, or exit.

## Writing Your Own Plugin

Every plugin is just a normal `.py` file sitting in the `plugins` folder.
Two things are required:

1. A `run()` function - this is what gets called when someone picks your
   plugin from the menu.
2. A `PLUGIN_INFO` dictionary (optional but recommended) with `name`,
   `version`, `author`, and `description`.

Example:

```python
PLUGIN_INFO = {
    "name": "Hello World",
    "version": "1.0",
    "author": "your_name",
    "description": "Prints a friendly greeting",
}


def run():
    name = input("What's your name? ")
    print(f"Hello, {name}!")
```

Save that as `plugins/hello.py`, restart the app (or pick "Reload plugins"
from the menu), and it'll show up right away.

## Notes

- If a plugin file has an error or is missing `run()`, the app just skips
  it and writes a line to `plugin_activity.log` instead of crashing.
- Disabling a plugin doesn't remove the file, it just blocks it from being
  run until you enable it again.
- Everything that happens (loading, running, errors, enable/disable) gets
  logged with a timestamp in `plugin_activity.log`.
