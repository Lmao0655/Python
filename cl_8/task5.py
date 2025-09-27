def list_1() -> list[int]:
    user_input = input("Список 1\nВведите целые числа через запятую:\n>>>")
    numbers = list(map(int, user_input.split(',')))  # Преобразуем ввод в список целых чисел
    return numbers


def list_2() -> list[int]:
    user_input = input("Список 2\nВведите целые числа через запятую:\n>>>")
    numbers = list(map(int, user_input.split(',')))  # Преобразуем ввод в список целых чисел
    return numbers


def func(a: list[int], b: list[int]) -> list[int]:

    common_numbers = list(filter(lambda x: x in a, b))
    return list(set(common_numbers))

a = list_1()

b = list_2()

print("Список 1: ", a)
print("Список 2: ", b)
print("Список общих элементов: ", func(a, b))

input()
