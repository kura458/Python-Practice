
from linked_list import SinglyLinkedList, DoublyLinkedList


def run_singly_linked_list():
    linked_list = SinglyLinkedList()

    while True:
        print("\n--- SINGLY LINKED LIST ---")
        print("1. Append")
        print("2. Prepend")
        print("3. Insert at index")
        print("4. Search")
        print("5. Get by index")
        print("6. Remove by value")
        print("7. Delete at index")
        print("8. Reverse")
        print("9. Display")
        print("10. Get length")
        print("0. Back to main menu")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                value = input("Enter value: ")
                linked_list.append(value)

            elif choice == "2":
                value = input("Enter value: ")
                linked_list.prepend(value)

            elif choice == "3":
                index = int(input("Enter index: "))
                value = input("Enter value: ")
                linked_list.insert_at(index, value)

            elif choice == "4":
                value = input("Enter value to search: ")
                print("Index:", linked_list.search(value))

            elif choice == "5":
                index = int(input("Enter index: "))
                print("Value:", linked_list.get(index))

            elif choice == "6":
                value = input("Enter value to remove: ")
                print("Removed:", linked_list.remove(value))

            elif choice == "7":
                index = int(input("Enter index: "))
                print("Deleted:", linked_list.delete_at(index))

            elif choice == "8":
                linked_list.reverse()
                print("List reversed.")

            elif choice == "9":
                linked_list.display()

            elif choice == "10":
                print("Length:", len(linked_list))

            elif choice == "0":
                break

            else:
                print("Invalid choice.")

        except (ValueError, IndexError) as error:
            print("Error:", error)


def run_doubly_linked_list():
    linked_list = DoublyLinkedList()

    while True:
        print("\n--- DOUBLY LINKED LIST ---")
        print("1. Append")
        print("2. Prepend")
        print("3. Insert at index")
        print("4. Search")
        print("5. Get by index")
        print("6. Remove by value")
        print("7. Delete at index")
        print("8. Reverse")
        print("9. Display forward")
        print("10. Display backward")
        print("11. Get length")
        print("0. Back to main menu")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                value = input("Enter value: ")
                linked_list.append(value)

            elif choice == "2":
                value = input("Enter value: ")
                linked_list.prepend(value)

            elif choice == "3":
                index = int(input("Enter index: "))
                value = input("Enter value: ")
                linked_list.insert_at(index, value)

            elif choice == "4":
                value = input("Enter value to search: ")
                print("Index:", linked_list.search(value))

            elif choice == "5":
                index = int(input("Enter index: "))
                print("Value:", linked_list.get(index))

            elif choice == "6":
                value = input("Enter value to remove: ")
                print("Removed:", linked_list.remove(value))

            elif choice == "7":
                index = int(input("Enter index: "))
                print("Deleted:", linked_list.delete_at(index))

            elif choice == "8":
                linked_list.reverse()
                print("List reversed.")

            elif choice == "9":
                linked_list.display()

            elif choice == "10":
                print(" <-> ".join(map(str, linked_list.to_reverse_list()))
                      + (" <-> None" if linked_list.size else "Empty linked list"))

            elif choice == "11":
                print("Length:", len(linked_list))

            elif choice == "0":
                break

            else:
                print("Invalid choice.")

        except (ValueError, IndexError) as error:
            print("Error:", error)


def main():
    while True:
        print("\n================================")
        print("   LINKED LIST ALGORITHMS TOOLKIT")
        print("================================")
        print("1. Singly Linked List")
        print("2. Doubly Linked List")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            run_singly_linked_list()
        elif choice == "2":
            run_doubly_linked_list()
        elif choice == "0":
            print("Thank you for using the toolkit!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
