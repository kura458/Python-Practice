class Person:
    def introduce(self):
        return "Hello, I am a person."


class Student:
    def introduce(self):
        return "Hello, I am a student."


def demo():
    person1 = Person()
    person2 = Person()
    student1 = Student()

    print(person1.introduce())
    print(person2.introduce())
    print(student1.introduce())

    print("Same class:", type(person1) == type(person2))
    print("Different classes:", type(person1) != type(student1))


if __name__ == "__main__":
    demo()