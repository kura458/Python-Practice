
from config_manager import (
    add_setting,
    update_setting,
    delete_setting,
    view_settings
)


def main():
    test_settings = {
        "theme": "dark",
        "language": "english",
        "notifications": "enabled"
    }

    while True:
        print("\n===== USER CONFIGURATION MANAGER =====")
        print("1. Add setting")
        print("2. Update setting")
        print("3. Delete setting")
        print("4. View settings")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            key = input("Enter setting name: ")
            value = input("Enter setting value: ")

            print(add_setting(test_settings, (key, value)))

        elif choice == "2":
            key = input("Enter setting name: ")
            value = input("Enter new value: ")

            print(update_setting(test_settings, (key, value)))

        elif choice == "3":
            key = input("Enter setting name to delete: ")

            print(delete_setting(test_settings, key))

        elif choice == "4":
            print(view_settings(test_settings))

        elif choice == "5":
            print("Thank you for using User Configuration Manager!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
