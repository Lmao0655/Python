class Cat:  # CamelCase - принцип наименования класса. Слова слитно и с большой буквы

    def __init__(self, name, age=None, color="Black"):
        self.name = name
        self.age = age
        self.color = color

    @classmethod
    def born_cat(cls, parent, name):
        return cls(name, 0, parent.color)


barsik = Cat("Barsik", 5, "Gray")

murka = Cat.born_cat(barsik, "Murka")

print(murka.name)


#     def meow(self, name: str):
#         print(f"Кот по имени {self.name} - мяукает")
#
#     def ask_food(self, name):
#         for i in range(3):
#             self.meow(name)
#
# barsik.name = "Barsik"
#
# print(Cat.name)


# barsik = Cat()
# sharik = Cat()
# smoothy = Cat()
#
# barsik.meow()
