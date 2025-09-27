from field import Field
from player import Player
from bot import Bot
from checker import Checker
from user_game_mode import user_game_mode
import random
import time


class Game:
    def __init__(self):
        self.start_new_game()

    def start_new_game(self):
        self.field = Field()
        self.checker = Checker(self.field)

    def start(self):
        while True:
            mode = user_game_mode()
            if mode == 3:
                print("Выход...")
                time.sleep(1)
                exit()

            player1_symbol, player2_symbol = self.symbols_choice()
            player1 = Player(player1_symbol, self.field)

            if mode == 1:
                player2 = Bot(player2_symbol, self.field)
            else:
                player2 = Player(player2_symbol, self.field)

            self.play_game(player1, player2)

            if not self.play_again():
                print("Спасибо за игру!")
                break

    @staticmethod
    def symbols_choice() -> tuple[str, str]:
        if random.choice([True, False]):
            return 'X', 'O'
        else:
            return 'O', 'X'

    def play_game(self, player1, player2):
        while True:
            self.field.display()
            time.sleep(1)
            print(f"Ход игрока {player1.symbol}:")
            time.sleep(1)
            player1.make_move()

            if self.check_winner(player1):
                break
            if self.is_draw():
                self.field.display()
                print("Ничья!")
                break

            self.field.display()
            time.sleep(1)
            print(f"Ход игрока {player2.symbol}:")
            time.sleep(1)
            player2.make_move()

            if self.check_winner(player2):
                break
            if self.is_draw():
                self.field.display()
                print("Ничья!")
                break

    def check_winner(self, player):
        if self.checker.check_win(player):
            self.field.display()
            time.sleep(1)
            print(f"Игрок {player.symbol} победил!")
            return True
        return False

    def is_draw(self):
        return all(cell != ' ' for row in self.field.board for cell in row)

    def play_again(self):
        while True:
            print("Сыграть еще?(Введите число (1-2)\n 1) да\n 2) нет")
            play_again = int(input(">>>"))
            if play_again == 1:
                self.start_new_game()
                return True
            elif play_again == 2:
                return False
            else:
                print("Некорректный ввод. Попробуйте снова.")
