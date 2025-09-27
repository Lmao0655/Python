from abc import ABC, abstractmethod


class AbsFigure(ABC):
    @abstractmethod
    def get_area(self):
        pass


class AbsSquare(ABC):
    @abstractmethod
    def get_side(self):
        pass


class AbsDoubleSquare(AbsFigure):
    @abstractmethod
    def build_double_square(self, square_1: AbsSquare, square_2: AbsSquare):
        pass


class AbstractDoubleSquare(AbsDoubleSquare):
    _area: float = 0

    @abstractmethod
    def build_double_square(self, square_1: AbsSquare, square_2: AbsSquare):
        pass

    @abstractmethod
    def calculate_area(self):
        pass

    def get_area(self):
        if self._area == 0:
            self._area = self.calculate_area()
        return self.calculate_area()


class Square(AbsSquare):
    def __init__(self, side: float):
        self._side = side

    def get_side(self):
        return self._side


class DoubleSquare(AbstractDoubleSquare):
    def __init__(self):
        self.square_1 = square_1
        self.square_2 = square_2

    def build_double_square(self, square_1: AbsSquare, square_2: AbsSquare):
        self.square_1 = square_1
        self.square_2 = square_2

    def calculate_area(self):
        area_1 = self.square_1.get_side() ** 2
        area_2 = self.square_2.get_side() ** 2
        return area_1 + area_2


square_1 = Square(10)
square_2 = Square(12)

double_square = DoubleSquare()
double_square.build_double_square(square_1, square_2)

print(f"Площадь double_square = {double_square.get_area()}")
input()
