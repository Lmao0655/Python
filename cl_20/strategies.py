from abc import ABC, abstractmethod

class AgeStrategy(ABC):
    @abstractmethod
    def increase(self, attribute: int) -> int:
        pass

    @abstractmethod
    def decrease(self, attribute: int) -> int:
        pass


class YoungStrategy(AgeStrategy):
    def increase(self, attribute: int) -> int:
        return attribute + 10

    def decrease(self, attribute: int) -> int:
        return max(0, attribute - 2)


class MiddleStrategy(AgeStrategy):
    def increase(self, attribute: int) -> int:
        return attribute + 5

    def decrease(self, attribute: int) -> int:
        return max(0, attribute - 5)


class OldStrategy(AgeStrategy):
    def increase(self, attribute: int) -> int:
        return attribute + 2

    def decrease(self, attribute: int) -> int:
        return max(0, attribute - 10)