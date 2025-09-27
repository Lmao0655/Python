from field import Field


class Player:
    def __init__(self, symbol: str, field: Field):
        self.symbol = symbol
        self.field = field

    def make_move(self) -> None:
        while True:
            try:
                y = int(input("Введите координату X (0-2): "))
                x = int(input("Введите координату Y (0-2): "))
                if 0 <= x <= 2 and 0 <= y <= 2:
                    if self.field.board[x][y] == ' ':
                        self.field.draw_symbol(self.symbol, (x, y))
                        break
                    else:
                        print("Клетка уже занята. Попробуйте снова.")
                else:
                    print("Неверные координаты. Попробуйте снова.")
            except ValueError:
                print("Некорректный ввод")
