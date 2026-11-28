class Student:
    school = "Debre Berhan University"
    student_count = 0

    def __init__(self, name, department):
        self.name = name
        self.department = department
        Student.student_count += 1

    def display(self):
        return (
            f"Name: {self.name}, "
            f"Department: {self.department}, "
            f"School: {Student.school}"
        )


def demo():
    student1 = Student("Kura", "Software Engineering")
    student2 = Student("Alex", "Computer Science")

    print(student1.display())
    print(student2.display())

    print("School:", Student.school)
    print("Total students:", Student.student_count)


if __name__ == "__main__":
    demo()