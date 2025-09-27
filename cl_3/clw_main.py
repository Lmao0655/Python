# 23.09.2024

# hello = "Hello"
# world = "World"
#
# result = hello + " " + world
# print(result)

# print("-" * 12)
#
# name = input("Как вас зовут?").capitalize() # Теперь name выводится с большой буквы
#
# if name[0] == 'r': # 0 - в программировании это 1
#     name = name.capitalize()
#
# if 'r' in name:
#     name = name.capitalize()
#
# lenght = len(name) # Считает количество символов в строке
# quantity_indexes = lenght - 1
#
# print(lenght) #количество символов в строке
# print(name[5])
#
# name = input("Как вас зовут?").lower()
# name_true = "RUSLAN"
#
# name = input("Как вас зовут?").strip()

# some_string = "I love python".split(" ")
#
# print(some_string) # Создается список(list)

# lst = ["I", 1, "love", "python", True, int("5"), 10.5]
#
# # first_elem = lst[0]
# # last_elem = lst[2]
# #
# # print(first_elem, last_elem)
# # print(some_string == lst)
# #
# # lst.append("Very much")
# # print(lst)
#
# # len_lst = len(lst) - 1
# #
# # print(lst[2:len_lst:2])
# lst_2 = ["Something", "10", False, bool(1 == 1)]
#
# # lst_3 = lst + lst_2
# #
# # print(lst_3)
#
# if lst[0] == "I" and lst[-1] != 10.5: # [-1] - это последний элемент массива
#     lst.insert(2, "INSERT")
#     # lst.extend(lst_2)
#     # lst.append(lst_2[0])
#
# print(lst)
#
# # popped = lst.pop(4) # удаляет объект
# #
# # print("Deleted object is", popped)
#
# # lst.remove("INSERT")
#
# del lst[3:5]
#
# print(lst)
#
# numbers = [1, 5, 6, 22, 2, 10, 3]
#
# numbers.sort()
#
# print(numbers)
# counter = 0

# while counter < 5:
#     print("Итерация номер: ", counter)
#     counter += 1
#
# print("Цикл закончен")
# import time
# password = input("Придумайте пароль: ")
# print("-"*8)
# time.sleep(3)
# input_password = input("Введите пароль: ")
#
# while input_password != password:
#     input_password = input("Введите пароль: ")
#
# print("-"*8)
# print("Welcome!")

# total_sum = 0
#
# while True:
#     number = int(input("Для выхода введите 0\nВведите число: "))
#     if number == 0:
#         break # тормоз
#     total_sum += number
#
# print("Сумма введенных чисел: ", total_sum)

# numbers = [5, 6, 10, 12, 3, 25, 100]
# odds = []
# evens = []
#
# for num in numbers:
#    if num % 2 == 0:
#        evens.append(num)
#    else:
#        odds.append(num)
#
#
#     print("Четные", evens)
#     print("Нечетные", odds)
#
#    matrix = [
#        [1, 2, 3],
#        [4, 5, 6],
#        [7, 8, 9],
#    ]
#
#    row_sums = []
#
#    for row in matrix:
#        row_sums = 0
#
#        for i in row:
#            row_sums += i
#            row_sums.append(row_sums)
#
#            print(row_sums)

n = 5

for i in range(n):
    print(i)