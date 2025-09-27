name = input("Введите имя: ")
age = int(input("Возраст: "))

print(f"\nВаше имя: {name}\nВаш возраст: {age} лет")

print("Ваше имя: {}\nВаш возраст: {}".format(name, age))


numbers = [10, 20, 30, 40, 50, 60]
total_sum = 0

for index, value in enumerate(numbers):
    if index % 3 == 0:
        continue
    total_sum += value

# print(f"Сумма элементов, с учётом условия задачи равна {total_sum}")

for index, value in enumerate(numbers):
    if index % 2 == 0 and index + 1 < len(numbers):
        numbers[index], numbers[index + 1] = numbers[index + 1], numbers[index] # Множественное присваивание

print("Миксованный список - {}".format(numbers))

for i in range(0, 5):
