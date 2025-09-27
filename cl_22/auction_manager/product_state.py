from abc import ABC, abstractmethod

class ProductState(ABC):
    @abstractmethod
    def raise_price(self, product, amount: int) -> str:
        pass

    @abstractmethod
    def set_up(self, product) -> str:
        pass

    @abstractmethod
    def set_off(self, product) -> str:
        pass

    @abstractmethod
    def give_to_the_winner(self, product) -> str:
        pass


class InStockState(ProductState):
    def raise_price(self, product, amount: int) -> str:
        return "Невозможно поднять цену, товар не участвует в торгах"

    def set_up(self, product) -> str:
        product.state = ForSaleState()
        return "Товар успешно выставлен на торги."

    def set_off(self, product) -> str:
        return "Невозможно снять с торгов, товар не участвует в торгах"

    def give_to_the_winner(self, product) -> str:
        return "Невозможно выдать товар со склада"


class ForSaleState(ProductState):
    def raise_price(self, product, amount: int) -> str:
        product.price += amount
        return f"Цена продукта увеличена на {amount} $. Новая цена: {product.price} $."

    def set_up(self, product) -> str:
        return "Продукт уже на торгах. Невозможно выставить повторно."

    def set_off(self, product) -> str:
        product.state = InStockState()
        return "Продукт снят с торгов и возвращен на склад."

    def give_to_the_winner(self, product) -> str:
        if product.price <= 0:
            return "Недопустимая стоимость товара."
        product.state = SoldState()
        product.honorary_code = product.generate_honorary_code()
        return f"Товар продан. Почетный код: {product.honorary_code}"

class SoldState(ProductState):
    def raise_price(self, product, amount: int) -> str:
        return "Товар уже продан."

    def set_up(self, product) -> str:
        return "Товар уже продан."

    def set_off(self, product) -> str:
        return "Нельзя снять с торгов. Товар уже продан."

    def give_to_the_winner(self, product) -> str:
        return "Товар уже продан."


