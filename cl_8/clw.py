
#
# f = lambda x: x * x
#
# print(type(f))
#
# f = lambda x: x * x
# print(f(5))  # Выведет: 25
#
# sum = lambda a, b: a + b
# print(sum(3, 4))  # Выведет: 7


numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))
# map Работает только при значении функции True
print(squares)  # [1, 4, 9, 16, 25]


# def func(x):
#     if x % 2 == 0:
#         return True
#
#     return False

numbers = [1, 2, 10, 20, 8, 0, -3]

# filtered = list(filter(func, numbers))
# фильтр(функция, список)
filtered = list(filter(lambda x: x % 2 == 0, numbers)) # Заметно сокращает код

print("до", numbers)
print("после", filtered)

numbers.sort(reverse=True)
print(numbers)
print(sorted(numbers))

pairs = [("Fifth", 5), ("Third", 3), ("First", 1), ("Fourth", 4), ("Second", 2),]

print(sorted(pairs, key=lambda pair: pair[1]))

p = "Python"

print(sorted(p, reverse=True))
print(sorted(p))

print(ord(p[0]))
print(ord(p[1]))
print(chr(80))


products = {
    "Milk": 50,
    "Bread": 10,
    "Butter": 65,
    "Tomatoes": 15,
}

print(sorted(products))

sorted_items = sorted(products.items(), key=lambda product: product[1])


# Создание списка
lst = []
for i in range(1, 10):
    lst.append(i)

print(lst)

# Генерация списка
gen_lst = [i for i in range(1, 10)] # сокращает код

print(gen_lst)

numbers = [2, 3, -30, -2, 8, 0, -3]
gen_lst = [i*2 for i in numbers]

print(numbers)
print(gen_lst)

dct = {1: 10, 2:20, 3:30}
gen_lst = [[i, dct[i]] for i in dct]
# new_gen_lst = [j for i in gen_lst for j in i]

new_gen_lst = []

for i in gen_lst:
    for j in i:
        new_gen_lst.append(j)


_str = "fdsufs d2341234 dfub 1"
gen_lst = [int(i) for i in _str if '0' <= i <= '6']

print(_str)
print(gen_lst)