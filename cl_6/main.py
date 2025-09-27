# def func(a, b):
#     return a, b
#
# _func = func(1, 2) # кортеж
#
# print(type(_func))
# print(_func)

# def add_num(seq, num):
#     seq = list(seq) # (2, 4, 6, 8) применим list = [2, 4, 6, 8]
#     for i in range(len(seq)):
#         seq[i] += num
#
#     return seq
#
#
# origin = (2, 4, 6, 8) # неизменяемый кортеж
# func_add_num = add_num(origin, 2)
#
# print("origin -", origin)
# print("func -", func_add_num)

# СЛОВАРЬ - dict
# Набор пар "Ключ-значение"
# [] - list, () - tuple, {} - dict
empty_dict = {}
user = {
    "name": "Ruslan",
    "age": 25,
    "height": 185,
}

print("Name is", user["name"])

user["hair"] = "dark"

for key, value in user.items():
    print(f"{key} - {value}")

print(user)


# set - множества

letters = {'a', 'a', 'a'}

print(letters)

lst = [1, 2, 1, 1, 4, 5, 4, 1, 5, 6]

letters1 = set(lst)  # Преобразуем список в множество, убирая дубликаты

letters1.add(6)  # Добавляем элемент 6 в множество
letters1.remove(5)  # Удаляем элемент 5 из множества

print(letters1)  # Выводим множество


lst = [1, 2, 1, 1, 3, 4, 2, 4, 5, 5]

my_set = frozenset(lst)  # Используем множество, которое нельзя изменять

print(my_set)  # Выводим множество

