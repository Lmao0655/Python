import time
from datetime import datetime

movies = [

    {'name': 'Interstellar',
     'ratings': {'John': 10,
                 'Jack': 3},
     'created_at': '2023-10-07',
     'updated_at': '2024-05-11',
     },

    {'name': 'Shrek',
     'ratings': {'Jack': 10,
                 'Jane': 10},
     'created_at': '2021-10-07',
     'updated_at': '2024-10-10',
     },

    {'name': 'Stalker',
     'ratings': {'Petruha': 9,
                 'Vova Vist': 3,
                 'Sidor': 7},
     'created_at': '2007-08-03',
     'updated_at': '2024-10-11',
     }
]


def get_current_time() -> str:
    """
    Возвращает текущую дату и время в формате строки
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def movie_exists(name: str) -> bool:
    """Проверяет есть ли фильм в списке. Возвращает булевое значение"""
    for movie in movies:
        if movie['name'].lower() == name.lower():
            return True
    return False


def add_movie(name: str) -> None:
    """Добавление фильма"""
    if movie_exists(name):
        print("Ошибка! Данный фильм уже в списке.")
        return
    else:
        current_time = get_current_time()
        new_movie = {
            'name': name,
            'ratings': {},
            'created_at': current_time,
            'updated_at': current_time,
        }
        movies.append(new_movie)
        print("Список обновлен")
        time.sleep(1)


def delete_movie(name: str) -> None:
    """Удаление фильма"""
    for movie in movies:
        if movie['name'].lower() == name.lower():
            movies.remove(movie)
            print("Фильм успешно удалён.")
            time.sleep(1)
            return
    print("Ошибка! Фильм не найден.")
    time.sleep(1)


def rate_movie(name: str, user: str, score: float) -> None:
    """Добавление или обновление оценки фильма"""
    if score < 0 or score > 10:
        print("Ошибка! Введите число от 1 до 10.")
        return

    for movie in movies:
        if movie['name'].lower() == name.lower():  # Нашли фильм
            if score == 0:
                if user in movie['ratings']:
                    del movie['ratings'][user]  # Удаление оценки
                    movie['updated_at'] = get_current_time()  # Обновляем время
                    print(f"Оценка пользователя '{user}' удалена.")
                else:
                    print(f"Ошибка! Пользователь '{user}' не оценивал этот фильм.")
                    return
            else:
                # Добавляем или обновляем оценку
                movie['ratings'][user] = score
                movie['updated_at'] = get_current_time()  # Обновляем время
                print(f"Оценка добавлена/обновлена")
                return  # Завершаем выполнение после добавления оценки
        else:
            print("Фильм не найден")


def list_movies() -> None:
    """Выводит список фильмов с их средними рейтингами"""
    print("_" * 35)
    print("Название фильма - Средний рейтинг")
    print("-" * 35)

    for movie in movies:
        if movie['ratings']:  # Фильм оценивался
            average_score = float(sum(movie['ratings'].values()) / len(movie['ratings']))
            print(f"{movie['name']} - - - {average_score}")
            print(f"Дата и время создания:    {movie['created_at']}")
            print(f"Дата и время изменения:   {movie['updated_at']}")
        else:  # Фильм не оценивался
            print(f"{movie['name']} - - - нет оценок")
    time.sleep(2)


def find_movie(name: str) -> None:
    """Поиск фильма по названию и вывод списка пользователей с оценками"""
    for movie in movies:
        if movie['name'].lower() == name.lower():
            print(f"Фильм: {movie['name']}")
            if movie['ratings']:
                print("Имя пользователя --- Оценка")
                print("-" * 25)
                for user, rating in movie['ratings'].items():
                    print(f"{user}  -  <{rating}> ")
                    average_score = float(sum(movie['ratings'].values()) / len(movie['ratings']))
                    print(f"Средняя оценка:  {average_score}")
                    print(f"Дата и время создания:   {movie['created_at']}")
                    print(f"Дата и время изменения:  {movie['updated_at']}")
            else:
                print("Фильм еще не оценивался")
                time.sleep(1.5)
    print("Фильм не найден :c")
    time.sleep(1.5)


def exit_func() -> None:
    """Выход"""
    print("Вы уверены? (Да/Нет)")
    sure = input(">>>").lower()
    if sure == "да":
        exit()
    else:
        return


def main() -> None:
    """Основной цикл. Так сказать... база"""

    while True:
        print("""
Выберите команду (введите соответствующую цифру):\n\
-------------------------------------------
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

main()
input()