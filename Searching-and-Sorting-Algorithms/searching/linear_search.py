
def linear_search(items, target):
    """
    Search for a target value in a list.

    Returns the index if found, otherwise returns -1.
    Works with unsorted and sorted lists.
    """

    for index, item in enumerate(items):
        if item == target:
            return index

    return -1


def main():
    print("===== LINEAR SEARCH =====")

    try:
        numbers = input("Enter numbers separated by commas: ")
        items = [int(number.strip()) for number in numbers.split(",")]

        target = int(input("Enter the number to search for: "))

        result = linear_search(items, target)

        if result != -1:
            print(f"Target {target} found at index {result}.")
        else:
            print(f"Target {target} was not found.")

    except ValueError:
        print("Please enter valid integers.")


if __name__ == "__main__":
    main()
