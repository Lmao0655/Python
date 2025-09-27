def invert(before):
    b = list(map(float, before.split()))

    after = [] # Создаем список для инвертированных чисел

    for i in range(len(b)):
        if b[i] == 0: # На случай ввода нуля
            after.append(float(0))
        else:
            after.append(b[i] * -1) # Инвертируем умножением на -1

    return after


before = input("Введите ряд чисел через пробел:")

after = invert(before)

before_list = list(map(float, before.split()))
print(f"before invert: {before_list}")
print(f"after invert: {after}")

input()