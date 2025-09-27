numbers = [1, 2, 3]

# Пользователь устанавливает значения составных элементов таблицы
numbers[0] = int(input("Enter numeric value for first element: "))
numbers[1] = int(input("Enter numeric value for second element: "))
numbers[2] = int(input("Enter numeric value for third element: "))

print("-" * 40)

index = int(input("Enter key of element for comparison (0 - 2): ")) # Ввод индекса

while index < 0 or index > 2: # Цикл проверки индекса
    index = int(input("Invalid index! Enter key of element for comparison (0 - 2): "))

value = numbers[index]  # Выбранное число исходя из индекса

print("-" * 40)

print("Result:")

for i in range(3):
    result = value > numbers[i]
    print(f"{i + 1}) {value} > {numbers[i]} = {result}")

input()

