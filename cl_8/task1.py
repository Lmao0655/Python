# Ничего кроме пузырьковой сортировки не осилил

def sort_list(unsorted_list: list[int], is_reversed: bool = False) -> list[int]:

    n = len(unsorted_list)
    for i in range(n): # диапазон от второго числа до (длина списка)
        for j in range(0, n - i - 1):
            # Проверяем порядок сортировки
            if not is_reversed:
                # Если текущий элемент больше следующего, меняем их местами
                if unsorted_list[j] > unsorted_list[j + 1]:
                    unsorted_list[j], unsorted_list[j + 1] = unsorted_list[j + 1], unsorted_list[j]
            # Если сортируем по убыванию
            else:
                # Если текущий элемент меньше следующего, меняем их местами
                if unsorted_list[j] < unsorted_list[j + 1]:
                        unsorted_list[j], unsorted_list[j + 1] = unsorted_list[j + 1], unsorted_list[j]


    return unsorted_list


user_input = input("Введите целые числа через пробел: ")  # Например: 0 -8 5 -7 10 0
numbers = list(map(int, user_input.split(' ')))  # Преобразуем ввод в список целых чисел

while True:
    sort_order = input("Сортировать по возрастанию (введите 'asc') или по убыванию (введите 'desc')?\n").lower()
    if sort_order == 'asc':
        is_reversed = False
        break
    elif sort_order == 'desc':
        is_reversed = True
        break
    else:
        print("Ошибка ввода! Пожалуйста, введите 'asc' или 'desc'.")

print("Введенные числа:", numbers)
print("Сортированные числа:", (sort_list(numbers, is_reversed)))

input()