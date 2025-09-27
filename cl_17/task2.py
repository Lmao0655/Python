from enum import Enum
import random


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
+---------------------------------------------------------+
| Чем будете кормить кота?                                |
| (Введите название на английском)                        |
|12  Рыба - FISH                                          |
|20  Мясо - MEAT                                          |
|15  Курица - CHICKEN                                     |
|5   Молоко - MILK                                        |
|8   Сухой корм - DRY_FOOD                                |
+---------------------------------------------------------+
 Или введите "STOP" чтобы остановиться"""


class Cat:
    """
    Класс, представляющий кота, которого можно кормить разными видами еды,
    повышающими его уровень сытости.

    Атрибуты:
        hungry_lvl (int): Текущий уровень сытости кота.
        max_hungry_lvl (int): Максимальный желаемый уровень сытости кота.
    """
    def __init__(self, hungry_lvl: int, max_hungry_lvl: int) -> None:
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
        print(f"Максимальный уровень сытости кота: {max_hungry}")

    def is_full(self) -> bool:
        """
        Проверяет, достиг ли кот максимального уровня сытости.

        Возвращает:
            bool: True, если кот наелся, иначе False.
        """
        return self.hungry_lvl >= self.max_hungry_lvl


if __name__ == "__main__":
    current_hungry = random.randint(0, 50)
    max_hungry = random.randint(20, 100)

    cat = Cat(current_hungry, max_hungry)
    print(f"Текущий уровень сытости кота: {current_hungry}")
    print(f"Максимальный уровень сытости кота: {max_hungry}")
    print(menu)

    if max_hungry < current_hungry:
        print("Вашему коту пора сесть на диету.")
        input()
    else:
        while not cat.is_full():

            food_input = input(">>>").strip().upper()

            if food_input == "STOP":
                print("Вы закончили кормить кота.")
                input()
                break

            try:
                food = Food[food_input]
                cat.feed(food)
            except KeyError:
                print("Этого нет в меню. Попробуйте снова.")

        if cat.hungry_lvl == max_hungry:
            print("Кот сыт  ≽^•⩊•^≼")
            input()
        elif cat.hungry_lvl > max_hungry:
            print("Кот перекормлет...")
            input()

        input()


