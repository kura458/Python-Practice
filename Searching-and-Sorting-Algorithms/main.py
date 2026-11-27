
from searching import SEARCH_ALGORITHMS
from sorting import SORT_ALGORITHMS


def get_numbers():
    while True:
        try:
            user_input = input(
                "\nEnter integers separated by commas: "
            )

            if not user_input.strip():
                print("Please enter at least one number.")
                continue

            return [
                int(number.strip())
                for number in user_input.split(",")
            ]

        except ValueError:
            print("Invalid input. Enter integers separated by commas.")


def searching_menu():
    print("\n========== SEARCHING ALGORITHMS ==========")

    for key, (name, _) in SEARCH_ALGORITHMS.items():
        print(f"{key}. {name}")

    choice = input("\nChoose a searching algorithm: ").strip()

    if choice not in SEARCH_ALGORITHMS:
        print("Invalid searching choice.")
        return

    name, algorithm = SEARCH_ALGORITHMS[choice]

    numbers = get_numbers()

    try:
        target = int(input("Enter the number to search for: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    result = algorithm(numbers, target)

    print(f"\nAlgorithm: {name}")

    if result == -1:
        print(f"{target} was not found.")
    elif choice == "1":
        print(f"{target} found at original index {result}.")
    else:
        print(f"{target} found at index {result} in the sorted copy.")


def sorting_menu():
    print("\n========== SORTING ALGORITHMS ==========")

    for key, (name, _) in SORT_ALGORITHMS.items():
        print(f"{key}. {name}")

    choice = input("\nChoose a sorting algorithm: ").strip()

    if choice not in SORT_ALGORITHMS:
        print("Invalid sorting choice.")
        return

    name, algorithm = SORT_ALGORITHMS[choice]

    numbers = get_numbers()
    original = numbers.copy()

    result = algorithm(numbers)

    print(f"\nAlgorithm: {name}")
    print(f"Original list: {original}")
    print(f"Sorted list:   {result}")


def main():
    while True:
        print("\n==========================================")
        print("  PYTHON SEARCHING AND SORTING TOOLKIT")
        print("==========================================")
        print("1. Searching Algorithms")
        print("2. Sorting Algorithms")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            searching_menu()

        elif choice == "2":
            sorting_menu()

        elif choice == "3":
            print("\nThank you for using the toolkit!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
