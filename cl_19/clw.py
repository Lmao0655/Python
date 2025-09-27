from abc import ABC, abstractmethod

class Car(ABC):
    @abstractmethod
    def sale(self, *args, **kwargs):
        pass

    @abstractmethod
    def expiry(self, *args, **kwargs):
        pass


class ElectroCar(Car):
    category = "electro"

    def __init__(self, name, description, buy_price, discount):
        self.name = name
        self.description = description
        self.buy_price = buy_price
        self.discount = discount

    def sale(self):
        print(f"Buy - {self.name}, {self.description}, for the price of: ${self.buy_price - self.discount}\n")

    def expiry(self):
        print("This is a new car\n")


class ClassicCar(Car):
    category = "fuel"

    def __init__(self, name, description, buy_price, volume, discount, distance):
        self.name = name
        self.description = description
        self.buy_price = buy_price
        self.volume = volume
        self.discount = discount
        self.distance = distance

    def sale(self):
        print(f"Buy {self.name}, volume {self.volume}, of {self.description}, "
              f"at the discounted price of ${self.buy_price - self.discount}\n")

    def expiry(self):
        if self.distance > 0:
            print(f"This car requires repair in service every {self.distance} km.")
        else:
            print("Distance must be greater than zero for expiry check.\n")


# Примеры использования
tesla = ElectroCar(name="Tesla", description="electroCar", buy_price=5000, discount=1000)
tesla.sale()
tesla.expiry()

ford = ClassicCar(name="Ford", description="Mustang", buy_price=10000, volume=5, discount=500, distance=10000)
ford.sale()
ford.expiry()