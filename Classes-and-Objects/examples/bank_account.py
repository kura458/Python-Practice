class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False

        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        return True

    def get_balance(self):
        return self.balance

    def display(self):
        return (
            f"Account owner: {self.owner}\n"
            f"Balance: {self.balance:.2f}"
        )


def demo():
    account = BankAccount("Kura", 1000)

    account.deposit(500)
    account.withdraw(200)

    print(account.display())


if __name__ == "__main__":
    demo()