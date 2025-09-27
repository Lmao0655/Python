
def avg_func(numbers): # функция поиска средрего числа
    func_lst = list(map(int, numbers))

    avg_value = sum(func_lst) / len(func_lst)

    return avg_value # Конец функции


def min_func(numbers): # функция поиска наименьшего числа
    func_lst = list(map(int, numbers))

    min_value = func_lst[0]
    for value in func_lst:
        if value < min_value:
            min_value = value

    return min_value # Конец функции


def max_func(numbers): # функция поиска наибольшего числа
    func_lst = list(map(int, numbers))

    max_value = func_lst[0]
    for value in func_lst:
        if value > max_value:
            max_value = value

    return max_value # Конец функции


# Вводим наш основной список
numbers = []

print("Input 10 numbers:")

for i in range(10): # 10 раз повторяем функцию ввода заполняя список
    number = int(input())
    numbers.append(number)

while True: # Цикл при случае ошибки при вводе названия команды
    print("Input one of command (avg, min, max):")
    commands = input()

    if commands == "avg".lower():
        result = avg_func(numbers) # запускает функцию avg_func и тормозит цикл
        print(f"Average value: {result}")
        break
    elif commands == "min".lower():
        result = min_func(numbers) # запускает функцию min_func и тормозит цикл
        print(f"Minimum value: {result}")
        break
    elif commands == "max".lower():
        result = max_func(numbers) # запускает функцию max_func и тормозит цикл
        print(f"Maximum value: {result}")
        break
    else:
        print("Invalid operation! Try again.") # цикл продолжает идти по кругу

input()