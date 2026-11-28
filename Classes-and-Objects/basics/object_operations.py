class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def update_title(self, new_title):
        self.title = new_title

    def update_author(self, new_author):
        self.author = new_author

    def display(self):
        return (
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Pages: {self.pages}"
        )

    def __str__(self):
        return f"{self.title} by {self.author}"


def demo():
    book = Book("Python Basics", "Alex", 250)

    print("Original:", book)
    book.update_title("Advanced Python Practice")
    book.update_author("Sara")

    print("Updated:", book)
    print(book.display())

    print("Object type:", type(book))
    print("Is Book object:", isinstance(book, Book))


if __name__ == "__main__":
    demo()