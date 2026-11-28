class Person:
    def __init__(self, name, age=18):
        self.name = name
        self.age = age

    def display(self):
        return f"Name: {self.name}, Age: {self.age}"


def demo():
    person1 = Person("Kura", 22)
    person2 = Person("Alex")

    print(person1.display())
    print(person2.display())


if __name__ == "__main__":
    demo()