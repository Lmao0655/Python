numbers = [] # пустой список

print("Enter numbers:") # По ТЗ сначала стоит "Enter numbers:", а под ним уже ввод чисел.

while True: # Бесконечный цикл. Очень долго до этого доходил
    input_num = input() # Ввод чисел
    if input_num.lower() == 'end':  # Условие для остановки бесконечного цикла - ввод "end" (любым регистром)
        break

    # Вводим "number" - целые числа в составе списка, равные введенным ранее "инпутам"
    number = int(input_num)
    numbers.append(number) # добавляет number в конец списка

total = 0 # Вводим переменную total и даем ей значение по-умолчанию 0

for number in numbers: # За каждую составляющую списка:
    total += number # total поочередно прибавляет каждый элемент списка

average = total / len(numbers) # среднее значение = уже известная сумма / длина списка

# Вывод
print(f"You entered: {numbers}")
print(f"Total: {total}")
print(f"Average: {average}")

input()