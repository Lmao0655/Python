from product_state import ProductState, InStockState, ForSaleState, SoldState
from generator import Generator


class Product:
    def __init__(self, id: int, name: str, price: int, honorary_code: str = "", state: str = "in_stock") -> None:
        self.id = id
        self.name = name
        self.price = price
        self.honorary_code = honorary_code
        self.state = self._get_state_instance(state)

    def raise_price(self, amount: int) -> str:
        """
        Поднимает цену продукта, если состояние позволяет это сделать.
        """
        return self.state.raise_price(self, amount)

    def set_up(self) -> str:
        """
        Выставляет продукт на торги, если состояние позволяет это сделать.
        """
        return self.state.set_up(self)

    def set_off(self) -> str:
        """
        Отдает продукт победителю, если состояние позволяет это сделать.
        """
        return self.state.set_off(self)

    def give_to_the_winner(self) -> str:
        """
        Отдает продукт победителю, если состояние позволяет это сделать.
        """
        return self.state.give_to_the_winner(self)

    def generate_honorary_code(self) -> str:
        """
        Генерирует почетный код в зависимости от цены продукта.
        """
        generator = Generator()
        if self.price >= 1000:
            return generator.generate_code("Gold", self.id)
        elif self.price >= 500:
            return generator.generate_code("Silver", self.id)
        else:
            return generator.generate_code("Bronze", self.id)

    def _get_state_instance(self, state_name: str) -> ProductState:
        """
        Преобразует строковое имя состояния в экземпляр класса состояния.
        (Каким-то образом это работает)
        :param state_name: str
                Строка, обозначающая состояние продукта.
        :return:
            ProductState: Экземпляр состояния.
        """
        if state_name == "InStockState" or state_name == "in_stock":
            return InStockState()
        elif state_name == "ForSaleState" or state_name == "for_sale":
            return ForSaleState()
        elif state_name == "SoldState" or state_name == "sold":
            return SoldState()
        else:
            print(f"Недопустимое состояние продукта: {state_name}, \
            используется состояние по умолчанию 'in_stock'/'InStockState'.")
            return InStockState()

    def to_dict(self) -> dict[str, int | str]:
        """
        Преобразует объект Product в словарь для сохранения в JSON.

        :return:
            dict[str, int | str]: Словарь, представляющий объект продукта.
        """
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "honorary_code": self.honorary_code,
            "state": self.state.__class__.__name__
        }

    @classmethod
    def from_dict(cls, data: dict[str, int | str]) -> "Product":
        """
        Создает объект Product из словаря данных.
        :param data: dict[str, int | str]
                Словарь с данными о продукте.
        :return:
            Product: Новый объект продукта.
        """
        return cls(
            id=data["id"],
            name=data["name"],
            price=data["price"],
            honorary_code=data.get("honorary_code", ""),
            state=data["state"]
        )
