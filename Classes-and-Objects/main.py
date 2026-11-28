from basics.class_and_object import demo as class_demo
from basics.constructors import demo as constructor_demo
from basics.attributes import demo as attributes_demo
from basics.methods import demo as methods_demo
from basics.object_operations import demo as object_demo

from examples.student import demo as student_demo
from examples.rectangle import demo as rectangle_demo
from examples.bank_account import demo as bank_demo
from examples.product import demo as product_demo


def main():
    print("\n===== 1. CLASSES AND OBJECTS =====")
    class_demo()

    print("\n===== 2. CONSTRUCTORS =====")
    constructor_demo()

    print("\n===== 3. INSTANCE AND CLASS ATTRIBUTES =====")
    attributes_demo()

    print("\n===== 4. METHODS =====")
    methods_demo()

    print("\n===== 5. OBJECT OPERATIONS =====")
    object_demo()

    print("\n===== 6. STUDENT EXAMPLE =====")
    student_demo()

    print("\n===== 7. RECTANGLE EXAMPLE =====")
    rectangle_demo()

    print("\n===== 8. BANK ACCOUNT EXAMPLE =====")
    bank_demo()

    print("\n===== 9. PRODUCT EXAMPLE =====")
    product_demo()


if __name__ == "__main__":
    main()