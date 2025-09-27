import func
from func import add_movie, delete_movie, list_movies, rate_movie, find_movie

def main() -> None:
    """Основной цикл. Так сказать... база"""

    while True:
        print("""
 ------------------------------------------------------
|   Выберите команду (введите соответствующую цифру):  |\n\
 ------------------------------------------------------
  1) Добавить фильм\n\
  2) Удалить фильм\n\
  3) Показать список фильмов\n\
  4) Добавить/обновить оценку\n\
  5) Найти фильм\n\
  6) Выход""")
        user_input = input(">>>").strip()
        try:
            user_input = int(user_input)
        except ValueError:
            print("Ошибка! Введите число.")
            continue

        if user_input == 1:  # Добавить фильм
            name = input("Введите название фильма: ").strip()
            add_movie(name)

        elif user_input == 2:  # 2) Удалить фильм
            name = input("Введите название фильма: ").strip()
            delete_movie(name)

        elif user_input == 3:  # 3) Показать список фильмов
            list_movies()
        elif user_input == 4:  # 4) Добавить/обновить оценку
            name = input("Введите название фильма: ").strip()
            user = input("Введите имя пользователя: ").strip()
            try:
                score = float(input("Введите оценку от 1 до 10: "))
                rate_movie(name, user, score)
            except ValueError:
                print("Ошибка: Оценка должна быть числом!")
        elif user_input == 5:  # 5) Найти фильм
            name = input("Введите название фильма: ").strip()
            find_movie(name)

        elif user_input == 6:  # 6) Выход
            print("Выход из программы.")
            exit_func()
        else:
            print("Ошибка: Неверная команда!")


def exit_func() -> None:
    """Выход"""
    print("Вы уверены? (Да/Нет) / (Yes/No)")
    sure = input(">>>").lower()
    if sure == "да" or sure == "yes":
        exit()
    else:
        return


main()
input()
