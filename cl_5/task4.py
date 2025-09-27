def pyramid_height():
    print("Введите высоту пирамиды:")
    while True:
        user_h = input()

        if user_h.isdigit():
            height = int(user_h) # Если инпут числовой, то работаем дальше
            if height > 0:
                return height
            else:
                print("Неверное значение: Число должно быть положительным.")
        else:
            print("Неверное значение: Значение должно быть числовым и положительным.")


def building_a_pyramid(height):
    for i in range(height):
        stars = "*" * (2 * i + 1)
        print(stars.center(height * 2 - 1)) # Добавляем центровку


height = pyramid_height()
print("Ваша пирамида, сэр:")
building_a_pyramid(height)

input()