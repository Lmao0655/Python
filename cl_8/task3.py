
def digits() -> list[int]:
    user_input = input("Введите целые числа через запятую: ")
    numbers = list(map(int, user_input.split(',')))  # Преобразуем ввод в список целых чисел
    # не знаю как сделать нормальную проверку число ли ввёл пользователь или текст
    return numbers

result = digits()
print(result)

input()
