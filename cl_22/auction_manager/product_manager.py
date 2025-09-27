import json
from product import Product

class ProductManager:
    def __init__(self, filename: str = "data.json") -> None:
        """
        Инициализирует менеджер продуктов с указанием файла для сохранения данных.
        :param filename: str
                Имя файла для сохранения данных (по умолчанию "data.json").
        """
        self.filename = filename
        self.products = []
        self.next_id = 1

    def get_products(self):
        """
        Возвращает список продуктов(товаров), загружая их из файла, если они еще не загружены.
        :return: List[Product]: Список объектов Product.
        """
        if not self.products:
            self.load_products()
        return self.products

    def load_products(self) -> None:
        """
        Загружает список продуктов из файла JSON.
        Если файл не найден, инициализирует пустой список продуктов.
        """
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.products = [Product.from_dict(item) for item in data]
                if self.products:
                    self.next_id = max(product.id for product in self.products) + 1
        except FileNotFoundError:
            print("Файл не найден.")
            self.products = []

    def save_products(self) -> None:
        """
         Сохраняет текущий список продуктов в файл JSON.
         """
        with open(self.filename, "w") as f:
            json.dump([product.to_dict() for product in self.products], f)

    def add_product(self, name: str, price: int) -> Product:
        """
        Добавляет новый продукт с заданными именем и ценой, присваивая уникальный ID.
        :param name: str
                Название продукта.
        :param price: int
                Цена продукта.
        :return:
                Product: Новый объект Product, добавленный в список.
        """
        product = Product(self.next_id, name, price)
        self.next_id += 1
        self.products.append(product)
        return product

    def override_file(self) -> None:
        """
        Перезаписывает файл данных с текущим состоянием всех продуктов.
        """
        self.save_products()