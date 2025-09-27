class Book:
    def __init__(self, title: str, author: str=None, year: int=None):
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



print(f"{'Название':<30}{'Автор':<20}{'Год издания':>5}")

book_1 = Book('Sapiens', 'Й.Харари', 2011)
book_1.display()

book_2 = Book('Пикник на обочине', year=1972)
book_2.display()

book_3 = Book('Апгрейд обезьяны', 'А.Никонов')
book_3.display()




