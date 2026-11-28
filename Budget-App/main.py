
from budget import Category, create_spend_chart


def display_menu():
    print("\n========== BUDGET APP ==========")
    print("1. Show category balances")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Transfer money")
    print("5. Show spending chart")
    print("6. Show transaction history")
    print("7. Set category budget")
    print("8. Show budget summary")
    print("9. Exit")
    print("================================")


def choose_category(categories):
    if not categories:
        print("No categories available.")
        return None

    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category.name}")

    try:
        choice = int(input("Choose category: "))
        if 1 <= choice <= len(categories):
            return categories[choice - 1]
    except ValueError:
        pass

    print("Invalid category.")
    return None


def main():
    categories = [
        Category("Food"),
        Category("Clothing"),
        Category("Entertainment")
    ]

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            for category in categories:
                print(f"{category.name}: ${category.get_balance():.2f}")

        elif choice == "2":
            category = choose_category(categories)
            if category:
                try:
                    amount = float(input("Deposit amount: "))
                    description = input("Description: ")
                    category.deposit(amount, description)
                    print("Deposit successful.")
                except ValueError:
                    print("Please enter a valid amount.")

        elif choice == "3":
            category = choose_category(categories)
            if category:
                try:
                    amount = float(input("Withdrawal amount: "))
                    description = input("Description: ")

                    if category.withdraw(amount, description):
                        print("Withdrawal successful.")
                    else:
                        print("Insufficient funds.")
                except ValueError:
                    print("Please enter a valid amount.")

        elif choice == "4":
            print("Select source category:")
            source = choose_category(categories)

            if source:
                print("Select destination category:")
                destination = choose_category(categories)

                if destination:
                    try:
                        amount = float(input("Transfer amount: "))

                        if source.transfer(amount, destination):
                            print("Transfer successful.")
                        else:
                            print("Insufficient funds.")
                    except ValueError:
                        print("Please enter a valid amount.")

        elif choice == "5":
            print(create_spend_chart(categories))

        elif choice == "6":
            category = choose_category(categories)
            if category:
                print(category)

        elif choice == "7":
            category = choose_category(categories)
            if category:
                try:
                    amount = float(input("Enter budget limit: "))
                    category.set_budget(amount)
                    print("Budget limit saved.")
                except ValueError as error:
                    print(f"Invalid budget: {error}")

        elif choice == "8":
            for category in categories:
                remaining = category.get_remaining_budget()

                print(f"\n{category.name}")
                print(f"Total spent: ${category.get_spending():.2f}")

                if remaining is None:
                    print("No budget limit set.")
                else:
                    print(f"Remaining budget: ${remaining:.2f}")

        elif choice == "9":
            print("Thank you for using Budget App!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
