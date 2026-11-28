
class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
        self.budget_limit = None

    def deposit(self, amount, description=""):
        self.ledger.append({
            "amount": amount,
            "description": description
        })

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False

        self.ledger.append({
            "amount": -amount,
            "description": description
        })
        return True

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False

        self.withdraw(amount, f"Transfer to {category.name}")
        category.deposit(amount, f"Transfer from {self.name}")
        return True

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def get_spending(self):
        """Return the total amount withdrawn from this category."""
        return sum(
            -item["amount"]
            for item in self.ledger
            if item["amount"] < 0
        )

    def set_budget(self, amount):
        """Set an optional spending limit for this category."""
        if amount < 0:
            raise ValueError("Budget cannot be negative.")
        self.budget_limit = amount

    def get_remaining_budget(self):
        """Return remaining budget, or None if no budget is set."""
        if self.budget_limit is None:
            return None

        return self.budget_limit - self.get_spending()

    def get_transactions(self):
        """Return a copy of the transaction history."""
        return [item.copy() for item in self.ledger]

    def __str__(self):
        title = self.name.center(30, "*")
        output = title + "\n"

        for item in self.ledger:
            description = item["description"][:23]
            amount = f"{item['amount']:.2f}"
            output += f"{description:<23}{amount:>7}\n"

        output += f"Total: {self.get_balance():.2f}"
        return output


def create_spend_chart(categories):
    output = "Percentage spent by category\n"

    total_spent = sum(category.get_spending() for category in categories)

    percentages = []

    for category in categories:
        if total_spent == 0:
            percentage = 0
        else:
            percentage = int(
                category.get_spending() / total_spent * 100
            )
            percentage = (percentage // 10) * 10

        percentages.append(percentage)

    # Draw the bars from 100 down to 0.
    for level in range(100, -1, -10):
        output += f"{level:>3}| "

        for percentage in percentages:
            if percentage >= level:
                output += "o  "
            else:
                output += "   "

        output += "\n"

    # Draw the horizontal line.
    output += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    # Write category names vertically.
    max_length = max(
        (len(category.name) for category in categories),
        default=0
    )

    for index in range(max_length):
        output += "     "

        for category in categories:
            if index < len(category.name):
                output += category.name[index] + "  "
            else:
                output += "   "

        if index < max_length - 1:
            output += "\n"

    return output.rstrip("\n")
