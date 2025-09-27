class Library:
    def __init__(self, name: str, books_list: list = None):
        self.name = name
        if books_list is not None:
            self.books_list = books_list
        else:
            self.books_list = []

    def list(self) -> None:
        print(f"{self.name}\n")
        print(f"{'Название':<30}{'Автор':<20}{'Год':>5}")
        print("-" * 55)
        for book in self.books_list:
            book.display()

    def filter(self, title: str = '', author: str = '', year: int = None) -> list:
        result = []
        for book in self.books_list:
            if title and book.title != title:
                continue
            if author and book.author != author:
                continue
            if year and book.year != year:
                continue
            result.append(book)
        return result

    def add_book(self, book: 'Book') -> None:
        self.books_list.append(book)

    def delete_book(self, book: 'Book') -> None:
        if book in self.books_list:
            self.books_list.remove(book)

    @staticmethod
    def as_table(book_list: list) -> None:
        print(f"{'Название':<30}{'Автор':<20}{'Год':>5}")
        print("-" * 55)
        for book in book_list:
            book.display()


class Book:
    def __init__(self, title: str, author: str = None, year: int = None):
        self.title = title
        self.author = author
        self.year = year

    def display(self) -> None:
        title_str = f"{self.title:<30}"
        if self.author:
            author_str = f"{self.author:<20}"
        else:
            author_str = f"{'':<20}"

        if self.year:
            year_str = f"{self.year:>5}"
        else:
            year_str = f"{'':>5}"

        print(f"{title_str}{author_str}{year_str}")


def get_user_book() -> Book:
    title = input("Введите название книги: ")
    author = input("Введите автора книги: ")
    year_input = input("Введите год издания книги: ")

    year = int(year_input) if year_input else None  # Преобразуем год в число, если введено
    return Book(title, author, year)


def add_book_to_library(library: Library) -> None:
    new_book = get_user_book()
    library.add_book(new_book)
    print("Книга успешно добавлена!")


def filter_books_in_library(library: Library) -> None:
    title = input("Введите название для поиска (оставьте пустым для пропуска): ")
    author = input("Введите автора для поиска (оставьте пустым для пропуска): ")
    year_input = input("Введите год для поиска (оставьте пустым для пропуска): ")

    year = int(year_input) if year_input else None  # Преобразуем год в число, если введено

    found_books = library.filter(title=title, author=author, year=year)
    if found_books:
        Library.as_table(found_books)
    else:
        print("Книг не найдено.")


def delete_book_from_library(library: Library) -> None:
    title = input("Введите название книги для удаления: ")
    author = input("Введите автора книги для удаления: ")
    year_input = input("Введите год издания книги для удаления: ")

    year = int(year_input) if year_input else None

    found_books = library.filter(title=title, author=author, year=year)
    if found_books:
        library.delete_book(found_books[0])
        print("Книга успешно удалена!")
    else:
        print("Книга не найдена.")


library = Library('Домашняя библиотека')
book_1 = Book('Чистый код', 'Дядя Боб', 2017)
book_2 = Book('От 2 до 5', 'Корней Чуковский', 1958)
book_3 = Book('Идеальный программист', 'Дядя Боб', 2018)
book_4 = Book('Рецепты татарской кухни', year=2018)

library.add_book(book_1)
library.add_book(book_2)
library.add_book(book_3)
library.add_book(book_4)

# print(library.name)
library.list()


while True:
    print("""
Меню библиотеки
1 - Добавить книгу в библиотеку
2 - Удалить книгу из библиотеки
3 - Отфильтровать книгу
4 - Показать библиотеку
    """)
    command = input("Введите номер команды\n>>>")
    if command == '1':
        add_book_to_library(library)
    elif command == '2':
        delete_book_from_library(library)
    elif command == '3':
        filter_books_in_library(library)
    elif command == '4':
        library.list()
    else:
        print("Некорректный ввод. попробуйте снова")
