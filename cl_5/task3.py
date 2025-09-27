import random

def generate_random_numbers(n):
    # Генерация случайных чисел от 0 до 99
    random_numbers = [] # Создаем пустой список
    for _ in range(n):
        number = random.randint(0, 99) # Генерация случайных чисел от 0 до 99 в количестве "n"
        random_numbers.append(number) # Добавляем в конец списка

    groups = [0] *10 # Создаем 10 групп

    for number in random_numbers:
        index = number // 10 # Определение группы (0-9, 10-19, 20-29, ...) через целочисленное деление
        groups[index] += 1

    return groups # Конец функции


def print_group_counts(groups): # Вывод количества чисел в каждой группе

    for i in range(10):
        head = i * 10 # "от"
        end = head + 9 # "до"
        count = groups[i] # "Количество чисел в данной группе"
        print(f"Группа {head} - {end}: {count}") # Вывод


n = 10000

groups_of_random_numbers = generate_random_numbers(n)
print_group_counts(groups_of_random_numbers)

input()