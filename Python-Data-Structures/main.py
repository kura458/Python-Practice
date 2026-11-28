
from dictionaries.dictionary_operations import (
    create_dictionary,
    add_item as add_dictionary_item,
    merge_dictionaries,
)
from tuples.tuple_operations import (
    create_tuple,
    slice_tuple,
    concatenate_tuples,
)
from sets.set_operations import (
    create_set,
    union,
    intersection,
    difference,
    symmetric_difference,
)
from lists.list_operations import (
    create_list,
    append_item,
    sort_list,
    reverse_list,
)
from strings.string_operations import (
    reverse_string,
    is_palindrome,
    word_count,
)
from collections_tools.counter_examples import (
    count_items,
    most_common_items,
)
from collections_tools.deque_examples import (
    create_deque,
    add_left,
    add_right,
)


def dictionary_demo():
    print("\n--- DICTIONARY OPERATIONS ---")

    student = create_dictionary()
    print("Original:", student)

    add_dictionary_item(student, "grade", "A")
    print("After adding grade:", student)

    print("Merged:", merge_dictionaries(student, {"city": "Debre Birhan"}))


def tuple_demo():
    print("\n--- TUPLE OPERATIONS ---")

    numbers = create_tuple([10, 20, 30, 40, 50])

    print("Tuple:", numbers)
    print("Slice:", slice_tuple(numbers, 1, 4))
    print("Concatenation:", concatenate_tuples(numbers, (60, 70)))


def set_demo():
    print("\n--- SET OPERATIONS ---")

    first = create_set([1, 2, 3, 4])
    second = create_set([3, 4, 5, 6])

    print("First set:", first)
    print("Second set:", second)
    print("Union:", union(first, second))
    print("Intersection:", intersection(first, second))
    print("Difference:", difference(first, second))
    print("Symmetric difference:", symmetric_difference(first, second))


def list_demo():
    print("\n--- LIST OPERATIONS ---")

    numbers = create_list([5, 2, 8, 1, 3])

    print("Original:", numbers)
    append_item(numbers, 10)
    print("After append:", numbers)
    print("Sorted:", sort_list(numbers))
    print("Reversed:", reverse_list(numbers))


def string_demo():
    print("\n--- STRING OPERATIONS ---")

    text = "Python Data Structures"

    print("Original:", text)
    print("Reversed:", reverse_string(text))
    print("Word count:", word_count(text))
    print("Is 'madam' a palindrome?", is_palindrome("madam"))


def collections_demo():
    print("\n--- COLLECTIONS MODULE ---")

    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

    print("Counter:", count_items(numbers))
    print("Most common:", most_common_items(numbers, 2))

    queue = create_deque([20, 30])
    add_left(queue, 10)
    add_right(queue, 40)

    print("Deque:", queue)


def main():
    demonstrations = {
        "1": ("Dictionaries", dictionary_demo),
        "2": ("Tuples", tuple_demo),
        "3": ("Sets", set_demo),
        "4": ("Lists", list_demo),
        "5": ("Strings", string_demo),
        "6": ("Collections", collections_demo),
    }

    while True:
        print("\n========== PYTHON DATA STRUCTURES ==========")

        for number, (name, _) in demonstrations.items():
            print(f"{number}. {name}")

        print("7. Run all demonstrations")
        print("8. Exit")

        choice = input("Choose an option (1-8): ").strip()

        if choice in demonstrations:
            demonstrations[choice][1]()

        elif choice == "7":
            for _, function in demonstrations.values():
                function()

        elif choice == "8":
            print("Thank you for learning Python Data Structures!")
            break

        else:
            print("Invalid choice. Please select 1-8.")


if __name__ == "__main__":
    main()
