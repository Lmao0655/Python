class Burger:
    def __init__(self):
        self.ingredients = []

    @staticmethod
    def bread(func):
        def wrapper(self, *args, **kwargs):
            print("</::::::::::\>")
            func(self, *args, **kwargs)
            print("<\__________/>")

        return wrapper

    @staticmethod
    def filling(*ingredients):
        def decorator(func):
            def wrapper(self, *args, **kwargs):
                self.ingredients.extend(ingredients)

                mid_index = len(self.ingredients) // 2
                for ingredient in self.ingredients[:mid_index]:
                    print(f"{ingredient.center(13)}")

                func(*args, **kwargs)

                for ingredient in self.ingredients[mid_index:]:
                    print(f"{ingredient.center(13)}")

            return wrapper

        return decorator

    @bread
    @filling("~Зелень~", "~Cheese~", "~Лучок~", "~Помидор~", "~Огурчики~", "~Кетчуп~")
    def create_burger(self, food="КОТЛЕТА"):
        print(f"({food.center(12)})")

    def __str__(self):
        return "\nНачинка бургера: " + ", ".join(self.ingredients)


burger = Burger()
burger.create_burger("КОТЛЕТА")
print(burger)
input()
