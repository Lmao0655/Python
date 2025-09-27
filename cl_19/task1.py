import random
from abc import ABC, abstractmethod
from datetime import timedelta, datetime
from enum import Enum


class StoragePlace(Enum):
    ICEBOX = "Icebox"
    SHOWCASE = "Showcase"


class Product(ABC):
    def __init__(self, name: str, storage_life_days: int):
        self.name = name
        self.storage_life_days = storage_life_days
        self.delivery_timestamp = None
        self.storage_place = None

    def is_fresh(self) -> bool:
        if self.delivery_timestamp:

            if self.storage_place == StoragePlace.SHOWCASE:
                if self.name == "Milk":
                    storage_life = self.storage_life_days / 2
                elif self.name == "Fish":
                    storage_life = self.storage_life_days / 6
                else:
                    storage_life = self.storage_life_days
            else:
                storage_life = self.storage_life_days

            expiry_date = self.delivery_timestamp + timedelta(days=storage_life)
            return datetime.now() < expiry_date
        return False


class Milk(Product):
    def __init__(self):
        super().__init__("Milk", 4)


class Salt(Product):
    def __init__(self):
        super().__init__("Salt", 365)


class Fish(Product):
    def __init__(self):
        super().__init__("Fish", 2)


class Corn(Product):
    def __init__(self):
        super().__init__("Corn", 180)


class Stew(Product):
    def __init__(self):
        super().__init__("Stew", 720)


def get_random_delivery_time() -> datetime:
    random_number = random.randint(1, 200)
    return datetime.now() - timedelta(days=random_number)


def get_random_storage_place() -> StoragePlace:
    return random.choice(list(StoragePlace))


class Store:
    def __init__(self):
        self.products = []
        self.product_types = [Milk, Salt, Fish, Corn, Stew]

        for _ in range(20):
            product = random.choice(self.product_types)()
            product.delivery_timestamp = get_random_delivery_time()
            product.storage_place = get_random_storage_place()
            self.products.append(product)

    def do_inspection(self):
        print("-" * 84)
        print(f"| {'Product':<10} | {'Delivered at':<24} |\
{'Storage place':<10} | {'S. life days':<10} | {'Fresh':<10} |")
        print("-" * 84)

        for product in self.products:
            freshness = "Fresh" if product.is_fresh() else "Expired"
            print(f"| {product.name:<10} | {product.delivery_timestamp.strftime('%b %d, %Y')} \
            | {product.storage_place.value:<12} | {product.storage_life_days:<12} | {freshness:<10} |")
        print("-" * 84)


store = Store()
store.do_inspection()
input()
