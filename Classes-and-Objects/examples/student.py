class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if not isinstance(grade, (int, float)):
            return False

        if not 0 <= grade <= 100:
            return False

        self.grades.append(grade)
        return True

    def get_average(self):
        if not self.grades:
            return 0

        return sum(self.grades) / len(self.grades)

    def get_status(self):
        if self.get_average() >= 50:
            return "Pass"

        return "Fail"

    def display(self):
        return (
            f"Student: {self.name}\n"
            f"ID: {self.student_id}\n"
            f"Grades: {self.grades}\n"
            f"Average: {self.get_average():.2f}\n"
            f"Status: {self.get_status()}"
        )


def demo():
    student = Student("Kura", "DBU001")

    student.add_grade(85)
    student.add_grade(90)
    student.add_grade(75)

    print(student.display())


if __name__ == "__main__":
    demo()