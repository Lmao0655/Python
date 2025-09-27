import time
from datetime import datetime
from movies_data import movies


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

    print("Фильм не найден")


def list_movies() -> None:
    """Выводит список фильмов с их средними рейтингами"""
    print("_" * 35)
    print("Название фильма --- Средний рейтинг")
    print("-" * 35)

    for movie in movies:
        if movie['ratings']:  # Фильм оценивался
            average_score = float(sum(movie['ratings'].values()) / len(movie['ratings']))
            print(f"\n  {movie['name']} - - - - - {average_score}")
            print(f"Дата создания:     {movie['created_at']}")
            print(f"Дата изменения:    {movie['updated_at']}")
        else:  # Фильм не оценивался
            print(f"\n  {movie['name']} - - - - - нет оценок")
            print(f"Дата создания:     {movie['created_at']}")
            print(f"Дата изменения:    {movie['created_at']}")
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
                    print(f"{user}  ---  < {rating} > ")
                average_score = float(sum(movie['ratings'].values()) / len(movie['ratings']))
                print(f"Средняя оценка:  {average_score}")
                print(f"Дата создания:   {movie['created_at']}")
                print(f"Дата изменения:  {movie['updated_at']}")
            else:
                print("Фильм еще не оценивался")
                time.sleep(1.5)
            return
    print("Фильм не найден :c")
    time.sleep(1.5)
