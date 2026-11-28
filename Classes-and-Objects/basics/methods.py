class Calculator:
    operation_count = 0

    def add(self, a, b):
        Calculator.operation_count += 1
        return a + b

    def subtract(self, a, b):
        Calculator.operation_count += 1
        return a - b

    @classmethod
    def get_operation_count(cls):
        return cls.operation_count

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b


def demo():
    calculator = Calculator()

    print("Addition:", calculator.add(10, 5))
    print("Subtraction:", calculator.subtract(10, 5))
    print("Multiplication:", Calculator.multiply(10, 5))
    print("Division:", Calculator.divide(10, 5))

    print("Operations:", Calculator.get_operation_count())


if __name__ == "__main__":
    demo()