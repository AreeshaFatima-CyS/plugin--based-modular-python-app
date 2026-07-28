from loader import PluginManager


def show_menu(manager):
    print("\n===== Plugin Dashboard =====")
    plugins = manager.plugins
    if not plugins:
        print("No plugins found in the plugins folder.")
    else:
        for key, data in plugins.items():
            status = "disabled" if key in manager.disabled else "enabled"
            print(f"- {key} (v{data['version']}) [{status}] - {data['description']}")

    print("\n1. Run a plugin")
    print("2. Enable/Disable a plugin")
    print("3. Reload plugins")
    print("4. Exit")


def main():
    manager = PluginManager()
    manager.discover()

    while True:
        show_menu(manager)
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            name = input("Enter plugin name to run: ").strip()
            manager.run(name)

        elif choice == "2":
            name = input("Enter plugin name to enable/disable: ").strip()
            if name in manager.plugins:
                manager.toggle(name)
            else:
                print("No plugin with that name.")

        elif choice == "3":
            manager.discover()
            print("Plugins reloaded.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Not a valid option, try again.")


if __name__ == "__main__":
    main()