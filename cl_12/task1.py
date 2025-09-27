def user_number(user_input: str) -> int:
    """
    Функция применяет ввод пользователя и пробует преобразовать его в число
    Иначе функция обрабатывает ошибку ValueError
    Args:
        user_input (str): Ввод пользователя в виде строки
    Returns:
        int: Результат преобразования строки в число, иначе ошибку о неверном вводе
    """
    try:
        return int(user_input)
    except ValueError:
        print("Некорректный ввод")
        input()
        exit()


def division(x: int, y: int) -> float:
    """
    Функция делит два числа

    Эта функция принимает два целых числа и возвращает результат их деления.
    Если деление на ноль, функция обрабатывает ошибку и возвращает None.
     Args:
        x (int): Делимое.
        y (int): Делитель.

    Returns:
        float: Результат деления x на y, или None, если деление на ноль.

    Raises:
        ZeroDivisionError: Если y равно нулю.
    """
    try:
        return x / y
    except ZeroDivisionError:
        print("Обнаружено деление на ноль")
        input()
        return None


x = user_number(input("Введите число: "))
y = user_number(input("Введите число: "))
result = division(x, y)
if result is not None:
    print(f"Ответ: {result}")
    input()
