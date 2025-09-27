# var_1 = int(input("Число 1: "))
# var_2 = int(input("Число 2: "))
#
# # age = int(input("Сколько лет: "))
# #
# # if age > 10: # True (условие истинно)
# #     print("Вам больше 10 лет")
# #
# # if age < 10: print("Вам меньше 10 лет")
#
# if var_1 == 10:
#     print("Введеное число равно 10")
# elif var_1 >= 10:
#     print("Веденное число не равно 10")
# else:
#     print("Верхние два условия не сработали")

# AND OR NOT
# var_1 = int(input("Число 1: "))
# var_2 = int(input("Число 2: "))

# if 20 >= var_1 >= 10:
#     # Условие выполняется только когда два операнда равны TRUE
#     # if TRUE + FALSE + FALSE ----- TRUE + FALSE = FALSE
#     # Условие выполняется только когда два оператора равны TRUE
#     print("Условие сработало")
# else:
#     print("Условие не сработало")

# if var_1 >= 10 or var_1 == 5:
#   # OR - логическое умножение.Хотя бы один оператор должен быть TRUE # TRUE * FALSE * FALSE = TRUE
#    print("Условие выполнилось")
# else:
#     print("Условие не выполнилось")
#
# if (2 < 3) and 2 == 2 or 2 == 3 and (3 > 4) or 5 == 5: # TRUE
#     print("TRUE")
# else:
#     print("FALSE")

# flag = True
#
# if flag:
#     print("TRUE")
#     flag = False
# if not flag:
#     print("False")

# var = 10 # Всё что не равно 0 - это TRUE
#
# if var: # Является ли переменная var истинной? Да, потому что она не равна 0
#     print(var)
#     var = 0
#
# if not var:
#     print(var)
#
# string = "Hello World!"
# if string:
#     print(string)
#     #string = ""
#     string = None
#
# if not string:
#     print(string)
#
# var_1 = 1
# var_2 = 2
#
# if var_1 == 1:
#     if var_2 == 2:
#         print("Условие выполнилось.Устанавливаем значение var_2 на 0")
#         var_2 = 0
#     elif var_2 >= 3:
#         print("Устанавливаем значение var_2 на 3")
#     else:
#         print("Вложение условия не сработало")
# else:
#     print("Условие верхнего уровня не сработало")
#
# banana = "bananaBANANA"
#
# letter = "a"
# is_letter_in_string = letter in banana
#
# if is_letter_in_string:
#     print("Буква есть в объекте banana")
# else:
#     print("Такой буквы нет")

# age = int(input("Возраст:"))
# # type()
# gender = "Male" if age >= 25 else "Female" # тернарный оператор экономит строки кода
#
# # То же самое что и тернарный оператор
# # if age >= 25:
# #     type = "Male"
# #     else:
# #     type = "Female"
#
# print(gender)
name = "John"
surname = "Doe"

# gender = None
gender = ""


if name == "John" and surname == "Doe":
    gender = "Male" # "Зона видимости питона. Не желательно задавать объект здесь"

print(gender)
