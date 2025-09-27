import random
from player import Player


class Bot(Player):
    def make_move(self) -> None:
        while True:
            x,y = random.randint(0, 2), random.randint(0, 2)
            if self.field.board[x][y] == ' ':
                self.field.draw_symbol(self.symbol, (x,y))
                print(f"Бот ходит на клетку ({y}, {x})")
                break

