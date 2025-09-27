from enum import Enum


class Food(Enum):
    """
    Перечисление для представления видов еды и их значений насыщения.
    """
    FISH = 12
    MEAT = 20
    CHICKEN = 15
    MILK = 5
    DRY_FOOD = 8


class Cat:
    def __init__(self):
        self.hungry_lvl = 0

    def feed(self, food: Food):
        self.hungry_lvl += food.value
        match food:
            case Food.FISH:
                print(f"Кот съел рыбку, уровень сытости {self.hungry_lvl}")
            case Food.MEAT:
                print(f"Кот поел мяса, уровень сытости {self.hungry_lvl}")
            case Food.CHICKEN:
                print(f"Кот съел курицу, уровень сытости {self.hungry_lvl}")
            case Food.MILK:
                print(f"Кот выпил молоко, уровень сытости {self.hungry_lvl}")
            case Food.DRY_FOOD:
                print(f"Кот неохотно похрустел кормом, уровень сытости {self.hungry_lvl}")


if __name__ == "__main__":
    cat = Cat()

    while True:
        food_input = input("""
+---------------------------------------------------------+
| Чем будете кормить кота?                                |
| (Введите название на английском)                        |
|    Рыба - FISH                                          |
|    Мясо - MEAT                                          |
|    Курица - CHICKEN                                     |
|    Молоко - MILK                                        |
|    Сухой корм - DRY_FOOD                                |
+---------------------------------------------------------+
 Или введите "STOP" чтобы остановиться 
 >>>""").strip().upper()

        if food_input == "STOP":
            print("Вы закончили кормить кота.")
            input()
            break

        try:
            food = Food[food_input]
            cat.feed(food)
        except KeyError:
            print("Такого в меню нет. Попробуйте снова.")
