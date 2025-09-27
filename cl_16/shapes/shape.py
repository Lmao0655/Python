import turtle


class Shape:
    def __init__(self, name: str, border: str, fill: str, coordinates: tuple[int, int], heading: int):
        self.name = name
        self.border = border
        self.fill = fill
        self.coordinates = coordinates
        self.heading = heading

    def draw(self):
        t = turtle.Turtle()
        t.penup()
        t.goto(self.coordinates)
        t.setheading(self.heading)
        t.pendown()
        t.color(self.border, self.fill)
        t.begin_fill()

    def __str__(self) -> str:
        return (f"""
Фигура: {self.name}
Координаты фигуры: {self.coordinates}
Направление: {self.heading} градусов
Цвет обводки: {self.border}
Цвет заливки: {self.fill}
""")


class GreenTriangle(Shape):
    def draw(self):
        t = turtle.Turtle()
        t.penup()
        t.goto(self.coordinates)
        t.setheading(self.heading)
        t.pendown()
        t.color(self.border, self.fill)
        t.begin_fill()
        for _ in range(3):
            t.forward(120)
            t.left(120)

        t.end_fill()
        t.hideturtle()


class YellowSquare(Shape):
    def draw(self):
        t = turtle.Turtle()
        t.penup()
        t.goto(self.coordinates)
        t.setheading(self.heading)
        t.pendown()
        t.color(self.border, self.fill)
        t.begin_fill()
        for _ in range(4):
            t.forward(100)
            t.right(90)

        t.end_fill()
        t.hideturtle()


class RedPentagon(Shape):
    def draw(self):
        t = turtle.Turtle()
        t.penup()
        t.goto(self.coordinates)
        t.setheading(self.heading)
        t.pendown()
        t.color(self.border, self.fill)
        t.begin_fill()
        for _ in range(5):
            t.forward(70)
            t.right(72)

        t.end_fill()
        t.hideturtle()


screen = turtle.Screen()

triangle = GreenTriangle(name="Треугольник", border="black", fill="#009966", coordinates=(0, -100), heading=0)
triangle.draw()
print(triangle)

square = YellowSquare(name="Квадрат", border="yellow", fill="yellow", coordinates=(130, 0), heading=0)
square.draw()
print(square)

pentagon = RedPentagon(name="Пятиугольник", border="black", fill="#b30000", coordinates=(270, 0), heading=0)
pentagon.draw()
print(pentagon)

screen.mainloop()
