from field import Field
from player import Player


class Checker:
    def __init__(self, field: Field):
        self.field = field

    def check_win(self, player: Player) -> bool:
        symbol = player.symbol

        for row in self.field.board:
            if all(cell == symbol for cell in row):
                return True

        for col in range(3):
            if all(self.field.board[row][col] == symbol for row in range(3)):
                return True

        if all(self.field.board[i][i] == symbol for i in range(3)):
            return True
        if all(self.field.board[i][2 - i] == symbol for i in range(3)):
            return True

        return False
