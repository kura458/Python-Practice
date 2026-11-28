import unittest

from basics.class_and_object import Person, Student as BasicStudent
from basics.constructors import Person as ConstructorPerson
from basics.attributes import Student as AttributeStudent
from basics.methods import Calculator
from basics.object_operations import Book

from examples.student import Student
from examples.rectangle import Rectangle
from examples.bank_account import BankAccount
from examples.product import Product


class TestClassesAndObjects(unittest.TestCase):

    def test_create_person_object(self):
        person = Person()
        self.assertIsInstance(person, Person)

    def test_create_multiple_objects(self):
        person1 = Person()
        person2 = Person()
        self.assertIsNot(person1, person2)

    def test_constructor_name(self):
        person = ConstructorPerson("Kura", 22)
        self.assertEqual(person.name, "Kura")

    def test_constructor_age(self):
        person = ConstructorPerson("Kura", 22)
        self.assertEqual(person.age, 22)

    def test_constructor_default_age(self):
        person = ConstructorPerson("Alex")
        self.assertEqual(person.age, 18)

    def test_instance_attributes(self):
        student = AttributeStudent("Kura", "Software Engineering")
        self.assertEqual(student.name, "Kura")
        self.assertEqual(student.department, "Software Engineering")

    def test_class_attribute(self):
        self.assertEqual(
            AttributeStudent.school,
            "Debre Berhan University"
        )

    def test_student_count(self):
        before = AttributeStudent.student_count
        AttributeStudent("Test Student", "Testing")
        self.assertEqual(AttributeStudent.student_count, before + 1)

    def test_calculator_add(self):
        self.assertEqual(Calculator().add(10, 5), 15)

    def test_calculator_subtract(self):
        self.assertEqual(Calculator().subtract(10, 5), 5)

    def test_calculator_multiply(self):
        self.assertEqual(Calculator.multiply(10, 5), 50)

    def test_calculator_divide(self):
        self.assertEqual(Calculator.divide(10, 5), 2)

    def test_calculator_divide_by_zero(self):
        with self.assertRaises(ValueError):
            Calculator.divide(10, 0)

    def test_book_update(self):
        book = Book("Python Basics", "Alex", 200)
        book.update_title("Python Advanced")
        self.assertEqual(book.title, "Python Advanced")

    def test_student_add_grade(self):
        student = Student("Kura", "DBU001")
        self.assertTrue(student.add_grade(85))
        self.assertFalse(student.add_grade(120))

    def test_student_average(self):
        student = Student("Kura", "DBU001")
        student.add_grade(80)
        student.add_grade(90)
        self.assertEqual(student.get_average(), 85)

    def test_rectangle_area(self):
        self.assertEqual(Rectangle(10, 5).area(), 50)

    def test_rectangle_perimeter(self):
        self.assertEqual(Rectangle(10, 5).perimeter(), 30)

    def test_rectangle_square(self):
        self.assertTrue(Rectangle(5, 5).is_square())
        self.assertFalse(Rectangle(5, 3).is_square())

    def test_bank_deposit(self):
        account = BankAccount("Kura", 100)
        self.assertTrue(account.deposit(50))
        self.assertEqual(account.get_balance(), 150)

    def test_bank_withdraw(self):
        account = BankAccount("Kura", 100)
        self.assertTrue(account.withdraw(40))
        self.assertEqual(account.get_balance(), 60)

    def test_bank_insufficient_funds(self):
        account = BankAccount("Kura", 100)
        self.assertFalse(account.withdraw(200))

    def test_product_total(self):
        product = Product("Laptop", 1000, 2)
        self.assertEqual(product.get_total(), 2000)

    def test_product_discount(self):
        product = Product("Laptop", 1000, 2)
        self.assertTrue(product.apply_discount(10))
        self.assertEqual(product.price, 900)

    def test_product_invalid_discount(self):
        product = Product("Laptop", 1000, 2)
        self.assertFalse(product.apply_discount(150))


if __name__ == "__main__":
    unittest.main()