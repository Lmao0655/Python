class Good:
    def __init__(self, name: str, price: float, amount=1):
        self.name = name
        self.price = price
        self.amount = amount

    def total_price(self) -> float:
        return self.price * self.amount

    def display(self) -> None:
        name_display = f"{self.name:<20}"
        price_display = f"{self.price:>7.2f}"
        amount_display = f"{self.amount:>3}"
        total_display = f"{self.total_price():>7.2f}"
        print(f"{name_display}{price_display} * {amount_display} = {total_display}")


class DiscountGood(Good):
    def __init__(self, name: str, price: float, amount=1, discount: int = 0):
        super().__init__(name, price, amount)
        self.discount = discount

    def discounted_price(self) -> float:
        discount_amount = Good.total_price(self) * (self.discount / 100)
        return Good.total_price(self) - discount_amount

    def display(self) -> None:
        name_display = f"{self.name:<20}"
        price_display = f"{self.price:>7.2f}"
        amount_display = f"{self.amount:>3}"
        discounted_total_price = f"{self.discounted_price():>7.2f}"
        discount_percent = self.discount
        print(f"{name_display}{price_display} * {amount_display} = {discounted_total_price} (-{discount_percent}%)")


class Cart:
    def __init__(self):
        self.goods = []

    def add_good(self, good: Good) -> None:
        self.goods.append(good)

    def total(self) -> float:
        total_goods = 0
        for good in self.goods:
            total_goods += good.total_price()
        return total_goods

    def receipt(self) -> None:
        print(f"{'Name':<20}{'PPU':>7}{'CNT':>8}{'Price':>8}{'Disc.':>7}")
        print("=" * 50)

        for good in self.goods:
            good.display()

        total_display = f"{self.total():>10.2f}"
        print("=" * 50)
        print(f"{'Total':<32}{total_display}")


bread = Good('Bread', 17.49, 3)
black_bread = DiscountGood('Black Bread', 25.49, 3, 25)
water = Good('Water', 19.00, 2)
juice = DiscountGood('Juice', 20.00, 2, 20)
toilet_paper = Good('Toilet Paper', 4.49, 10)

cart = Cart()

cart.add_good(bread)
cart.add_good(black_bread)
cart.add_good(water)
cart.add_good(juice)
cart.add_good(toilet_paper)

cart.receipt()
input()

