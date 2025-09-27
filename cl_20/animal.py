from strategies import YoungStrategy, MiddleStrategy, OldStrategy
import random
import time

class Animal:
    def __init__(self, name: str, age: int):
        """
        Инициализирует объект класса Animal.

        Параметры:
            name : str
                Имя/название животного.
            age : int
                Возраст животного.
        """
        self.name = name
        self.age = age
        self.hunger = 0
        self.mood = 0
        self.health = 0
        self.strategy = self.choose_strategy()

    def is_alive(self) -> bool:
        """
        Проверяет, живо ли животное.

        :returns:
            bool : True, если животное живо, иначе False.
        """
        if self.health < 0:
            return False
        elif self.hunger < 0:
            return False
        elif self.mood < 0:
            return False
        return True


    def choose_strategy(self):
        """
        Определяет стратегию изменения характеристик в зависимости от возраста животного.

        :returns:
            Объект стратегии, соответствующий возрастной группе животного.
        """
        if self.age <= 5:
            return YoungStrategy()
        elif 6 <= self.age <= 10:
            return MiddleStrategy()
        else:
            return OldStrategy()

    def feed(self):
        """
        Кормит животное, увеличивая его характеристики или вызывая отравление.
        """
        time.sleep(1)
        if random.random() < 0.4:
            print(f"{self.name} отравился!")
            self.mood = self.mood - 10
            self.health = self.health - 30
        else:
            self.hunger = self.strategy.increase(self.hunger)
            self.mood = self.strategy.increase(self.mood)
            self.health = self.strategy.increase(self.health)

        if self.is_alive():
            self.display()


    def play(self):
        """
        Игры с животным, что может повысить его характеристики или привести к травме.
        """
        time.sleep(1)
        if random.random() < 0.4:
            print(f"{self.name} травмировался во время игры!")
            self.mood = max(0, self.mood - 20)
            self.health = max(0, self.health - 50)
        else:
            self.hunger = self.strategy.decrease(self.hunger)
            self.mood = self.strategy.increase(self.mood)
            self.health = self.strategy.increase(self.health)

        if self.is_alive():
            self.display()

    def heal(self):
        """
        Лечит животное, повышая его здоровье и настроение.
        """
        time.sleep(1)
        self.mood = self.strategy.increase(self.mood)
        self.health = self.strategy.increase(self.health)

        if self.is_alive():
            self.display()


    def display(self):
        """
        Отображает текущие характеристики животного.
        """
        print(f"{self.name:>10} | Возраст: {self.age:>5} | Сытость: {self.hunger:>5} |\
         Настроение: {self.mood:>5} | Здоровье: {self.health:>5}")



def add_animal(animals: list) -> None:
    """
    Добавляет новое животное в список.

    Параметры:
        animals : List[Animal]
            Список животных, в который добавляется новое животное.
    """
    try:
        name = input("Введите название животного(любого): ")
        if name.isdigit() or not name:
            print("Некорректный ввод.")
            return

        age = int(input("Введите возраст животного: "))
        if name and 0 <= age <= 200:
            new_animal = Animal(name, age)
            animals.append(new_animal)
            print(f"\n{name} теперь часть Зоопарка")
        else:
            print("Некорректный ввод, попробуйте снова.")
    except ValueError:
        print("Некорректный ввод, попробуйте снова.")
