# 7.Числовые отношения

def func(a, b):

    if a == b: # Если числа равные
       max_num = min_num = a
    else:
        if a > b: # Сравниваем
           max_num = a
           min_num = b
        else:
           max_num = b
           min_num = a

    median = (a + b) / 2 # Вычисляем среднее арифметическое

    # Результаты всех вычислений в списке
    results = [f"Max = {max_num}", f"Median = {median}", f"Min = {min_num}"]

    return results # конец функции. Возвращаем результат

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

results = func(a, b)

print(results)