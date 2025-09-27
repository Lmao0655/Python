class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def perimeter(self) -> int:
        return (self.length + self.width) * 2

    def area(self) -> int:
        return self.length * self.width

    def description(self) -> None:
        print(f"Получился прямоугольник с длиной {self.length} и шириной {self.width}.")
        print(f"Периметр равен {self.perimeter()}")
        print(f"Площадь равна {self.area()}")


while True:
    try:
        length = int(input("Введите значение длины прямоугольника:\n>>>"))
        break
    except ValueError:
        print("Значение должно быть числовым. Попробуйте снова.")

while True:
    try:
        width = int(input("Введите значение ширины прямоугольника:\n>>>"))
        break
    except ValueError:
        print("Значение должно быть числовым.")


user_rectangle = Rectangle(length, width)

user_rectangle.description()
