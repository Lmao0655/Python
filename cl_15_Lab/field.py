
class Field:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]


    def draw_symbol(self, symbol: str, coordinates: [int, int]) -> None:
            x, y = coordinates
            if not (0 <= x <= 2 and 0 <= y <= 2):
                print("Неверные координаты")
                return
            if self.board[x][y] != ' ':
                print("Клетка уже занята.")
                return
            self.board[x][y] = symbol

    def display(self) -> None:
        print("    0    1    2")
        for i in range(3):
            row = f"{i}  "+"   |".join(self.board[i])
            print(row)
            if i < 2:
                print("  ", "-"*14)


field = Field()