class Product:
    def __init__(self, name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total(self):
        return self.price * self.quantity

    def update_quantity(self, quantity):
        if quantity < 0:
            return False

        self.quantity = quantity
        return True

    def apply_discount(self, percentage):
        if not 0 <= percentage <= 100:
            return False

        self.price -= self.price * percentage / 100
        return True

    def display(self):
        return (
            f"Product: {self.name}\n"
            f"Price: {self.price:.2f}\n"
            f"Quantity: {self.quantity}\n"
            f"Total: {self.get_total():.2f}"
        )


def demo():
    product = Product("Laptop", 50000, 2)

    print(product.display())

    product.apply_discount(10)
    product.update_quantity(3)

    print("\nAfter updates:")
    print(product.display())


if __name__ == "__main__":
    demo()