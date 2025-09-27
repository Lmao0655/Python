class Book:
    def __init__(self, title, author, year=None):
        self.title = title  # Название книги
        self.author = author  # Автор книги
        self.year = year  # Год издания

    @classmethod
    def reprint(cls, original_book, new_year):
        return cls(original_book.title, original_book.author, new_year)


# Создаем объект книги
original_book = Book("1984", "George Orwell", 1949)

# Переиздаем книгу в новом году
new_edition = Book.reprint(original_book, 2024)

print(new_edition.title)  # Выведет "1984"
print(new_edition.author)  # Выведет "George Orwell"
print(new_edition.year)    # Выведет "2024"