# Списки

def sum_arrays(array_a, array_b): # начало функции
    a = list(map(int, array_a.split()))
    b = list(map(int, array_b.split()))

# Проверка соответствия длин списков
    if len(a) != len(b):
        print("Cписки A и B содержат разное количество элементов")
        return

    array_c = [] # Вводим в код список С

    for i in range(len(a)): # Объединяем списки А и Б через append (по-другому не получилось)
        array_c.append(a[i] + b[i])

    # Вводим значения максимума и минимума здесь, чтобы им потом не присвоились другие значения
    max_c = array_c[0] # Наибольший С. Первый элемент в списке С считается максимумом
    min_last_3_c = array_c[-3]  # Наименьший из последних 3 С.

    for value in array_c: # Идет перебор элементов списка С
        if value > max_c:
            max_c = value


    for value in array_c[-3:]: # Идет перебор элементов списка С начиная с [-3] до конца
        if value < min_last_3_c:
            min_last_3_c = value


    print("Array A:\n", a)
    print("Array B:\n", b)
    print("Array C:\n", array_c)
    print("MAX in array C = ", max_c)
    print("MIN of last 3 in array C = ", min_last_3_c)



array_a = input("1)Введите ряд чисел через пробел:")
array_b = input("2)Введите ряд чисел через пробел:")

sum_arrays(array_a, array_b)