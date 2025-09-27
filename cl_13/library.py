class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def borrow(self):
        if self.is_available:
            self.is_available = False

            return True

        return False

    def return_book(self):
        self.is_available = True

    def __sstr__(self):
        return f"{self.title} by {self.author} - {'Available' if self.is_available else 'Unavailable'}"


class Library:

    def __init__(self):
        self.book = []

    def add_book(self, book):
        self.book.append(book)

    def list_books(self):
        if not self.books:
            return "Library is empty"

        for book in self.books:
            print(book)

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book

        return

    def borrow_book(self, title):
        book = self.find_book(title)
        if book:
            if book.borrow():
                print(f"{title} book returned")
            else:
                print(f"{title} book is not found")


library = Library()

book_1 = Book("Mumu", "That_dude")
book_2 = Book("Metro 2033", "Gluhovsky")

library.add_book(book_1)
library.add_book(book_2)

library.list_books()

library.borrow_book("Mumu")


