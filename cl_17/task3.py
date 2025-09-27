from enum import Enum
import random
import time


class Food(Enum):
    """
    Перечисление для представления видов еды и их значений насыщения.
    Каждый элемент соответствует виду еды и уровню сытости, который он добавляет.
    """
    FISH = 12
    MEAT = 20
    CHICKEN = 15
    MILK = 5
    DRY_FOOD = 8


menu = """
    +--------------------------+
    |    +++++  МЕНЮ  +++++    |
    |   Рыба        -     12   |
    |   Мясо        -     20   |
    |   Курица      -     15   |
    |   Молоко      -      5   |
    |   Сухой корм  -      8   |
    +--------------------------+
"""


class Cat:
    """
    Класс, представляющий кота, которого можно кормить разными видами еды,
    повышающими его уровень сытости.

    Атрибуты:
        hungry_lvl (int): Текущий уровень сытости кота.
        max_hungry_lvl (int): Максимальный желаемый уровень сытости кота.
    """
    def __init__(self, hungry_lvl: int, max_hungry_lvl: int):
        """
        Инициализация объекта кота с заданными уровнями сытости.

        Параметры:
            hungry_lvl (int): Начальный уровень сытости кота.
            max_hungry_lvl (int): Желаемый максимальный уровень сытости кота.
        """
        self.hungry_lvl = hungry_lvl
        self.max_hungry_lvl = max_hungry_lvl

    def feed(self, food: Food) -> None:
        """
        Кормит кота определенным видом еды и увеличивает его уровень сытости.

        Параметры:
            food (Food): Вид еды, которой кормят кота.

        Вывод:
            Уведомление об уровне сытости кота после кормления.
        """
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

    def is_full(self) -> bool:
        """
        Проверяет, достиг ли кот максимального уровня сытости.

        Возвращает:
            bool: True, если кот наелся, иначе False.
        """
        return self.hungry_lvl >= self.max_hungry_lvl


if __name__ == "__main__":
    while True:
        try:
            current_hungry = int(input("Укажите уровень сытости кота на данный момент: "))
            break
        except ValueError:
            print("Пожалуйста, введите целое числовое значение.")

    while True:
        try:
            max_hungry = int(input("Укажите желаемый уровень сытости кота: "))
            break
        except ValueError:
            print("Пожалуйста, введите целое числовое значение.")

    cat = Cat(current_hungry, max_hungry)

    print(f"Текущий уровень сытости кота: {current_hungry}")
    print(f"Желаемый уровень сытости кота: {max_hungry}")
    print(menu)

    if max_hungry < current_hungry:
        print("Вашему коту пора сесть на диету.")
    else:
        while not cat.is_full():

            food = random.choice(list(Food))
            cat.feed(food)
            time.sleep(1)

        if cat.hungry_lvl == max_hungry:
            print("Кот сыт  ≽^•⩊•^≼")
            input()
        else:
            print("Кот переел...")
            input()


