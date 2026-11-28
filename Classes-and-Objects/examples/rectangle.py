class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def update_dimensions(self, width, height):
        self.width = width
        self.height = height

    def display(self):
        return (
            f"Width: {self.width}\n"
            f"Height: {self.height}\n"
            f"Area: {self.area()}\n"
            f"Perimeter: {self.perimeter()}"
        )


def demo():
    rectangle = Rectangle(10, 5)

    print(rectangle.display())
    print("Is square:", rectangle.is_square())

    rectangle.update_dimensions(6, 6)
    print("Updated area:", rectangle.area())
    print("Is square:", rectangle.is_square())


if __name__ == "__main__":
    demo()