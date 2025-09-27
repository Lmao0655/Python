# Функции


# def add(a, b):
#    result = a + b
#    return result # Return всегда в конце
#
# def print_hello():
#     print(func_1)


# def add(a: int, b: int, c: int) -> int: # Типизация как знак хорошего тона
#     """
#     Функция возвращает сумму всех аргументов
#     Args:
#         a:
#             Число 1
#         b:
#             Число 2
#         c:
#             Число 3
#     Return:
#             Сумму чисел
#     """
#     return a + b + c
#
# print(add(1, 2, 3))
#
# def func(a="First", b="Second", **kwargs):
#     result = f"a = {a}, b = {b}"
#     for k, v in kwargs.items():
#         result += f", {k} - {v}"
#     return result
#
# print(func(c="Third", d="Fourth"))


number = 10

def func():
    number = 20
    return number

print(f"number - {number}")
print("func -", func())

