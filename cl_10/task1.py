# Лабораторная работа 09.10.2024
# ВИСЕЛИЦА
import random
import time
from hangman_image import hangman_img

WORDS = ["python", "function", "homework", "pillow", "desktop",
         "number", "computer", "dynomite", "turtle", "movie"]


def return_random_word(remaining_words: list) -> str:
    """
    Выбирает случайное слово из списка. Пользователь должен его отгадать
    """
    return random.choice(remaining_words)


def func_user_input() -> str:
    """
    Ввод пользователем буковок
    """
    print("-" * 45)
    user_input = input("Введите букву (или <exit> чтобы выйти): ").lower()
    if user_input.lower() == 'exit':
        print("Выключение...")
        time.sleep(2)
        exit()
    if not (user_input.isalpha() and len(user_input) == 1):  # Проверка на буквы и длину
        return "Ввод не соответствует критериям."
    return user_input


def word_status(word: str, guessed_letters: set) -> str:
    """
    Функция проходит по каждой букве слова.
    Если буква была угадана, она добавляется в список
    Если не угадана, вместо неё стоит подчеркивание
    """
    result = ''
    for letter in word:  # за каждую букву в слове
        if letter in guessed_letters:  # Если буква находится среди угаданных
            result += letter  # то она добавляется к результату
        else:
            result += '_'  # иначе вместо нее в слове подчеркивание
    return result


def game_in_progress(word: str) -> bool:
    """
    Основная функция игры
    """
    guessed_letters = set()  # Храним угаданные буквы во множестве (чтобы дубликатов не было)
    attempts = 6  # Ограничение по количеству попыток
    total_attempts = 0  # Счетчик попыток игрока

    while attempts > 0:  # Создаем цикл/ Пока у игрока есть попытки
        print(hangman_img[6 - attempts])  # Выводим текущую стадию виселицы
        time.sleep(1)
        displayed_word = word_status(word, guessed_letters)
        print(f"Слово: {displayed_word}")
        print(f"Осталось попыток: {attempts}")

        if '_' not in displayed_word:  # Каждая буква слова угадана и больше нет прочерков
            print(f"Победа! Отгаданнок слово << {word} >>")
            print(f"Вам понадобилось {total_attempts} попыток. Впечатляет!")
            input()
            return True

        guess = func_user_input()  # Иначе игра продолжается

        if guess == "Ввод не соответствует критериям.":
            print(guess)
            time.sleep(1)
            continue

        if guess in guessed_letters:
            print("Эта буква уже была!")
            continue

        total_attempts += 1  # У счетчика одна работа - считать

        if guess not in word:  # Если буква неправильная
            attempts -= 1  # Минус попытка
            print(f"Буквы '{guess}' нет в слове!")

        guessed_letters.add(guess)

    if attempts == 0:
        print(hangman_img[6])  # Выводится последняя картинка с повешенным
        time.sleep(1)
        print(f"Вы проиграли. Загаданное слово было: {word}")
        input()


def start_game() -> None:
    """Запускает и перезапускает игру"""
    remaining_words = WORDS.copy()  # Метод копирования
    while remaining_words:  # Пока список оставшихся слов не опустел - игра продолжается
        word = return_random_word(remaining_words)  # Получаем случайное слово
        remaining_words.remove(word)  # Удаляем слово из оставшихся

        game_in_progress(word)  # Старт игры

        again = input("Хотите сыграть снова? (да(yes)/что угодно): ").lower()  # Спрашиваем, хочет ли игрок повторить
        if again not in ['да', 'yes', 'maybe']:
            print("Выключение...")
            time.sleep(2)
            break

    print("Спасибо за игру! Все слова отгаданы или игра завершена.")
    input()


print("HANGED MAN")
start_game()
