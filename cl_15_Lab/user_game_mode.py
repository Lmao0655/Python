import time


def user_game_mode():
    print("<<<КРЕСТИКИ-НОЛИКИ>>>")
    while True:
        mode = int(input("\
Выберите режим игры (введите число 1-3):\n\
1) Игра против бота\n\
2) Игрок против Игрока\n\
3) Выход из игры.\n>>> "))

        if mode in [1, 2, 3]:
            return mode
        else:
            print("Некорректный ввод. Попробуйте снова.")
            time.sleep(1)
            continue