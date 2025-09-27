from abc import ABC, abstractmethod
import random


class TruckState(ABC):
    """
    Абстрактный класс, представляющий состояние грузовика.
    Содержит абстрактные методы для смены водителя, начала рейса и начала ремонта.
    """
    @abstractmethod
    def change_driver(self, truck: 'Truck', new_driver: str) -> str:
        """
        Изменяет водителя грузовика.

        Параметры:
            truck (Truck): Объект грузовика.
            new_driver (str): Имя нового водителя.

        Возвращает:
            str: Сообщение о результате операции.
        """
        pass

    @abstractmethod
    def start_run(self, truck: 'Truck') -> str:
        """
        Начинает ремонт грузовика.

        Параметры:
            truck (Truck): Объект грузовика.

        Возвращает:
            str: Сообщение о результате операции.
        """
        pass

    @abstractmethod
    def start_repair(self, truck):
        pass



class InBaseState(TruckState):
    """
    Состояние, когда грузовик на базе.
    """
    def change_driver(self, truck: 'Truck', new_driver: str) -> str:
        truck.driver = new_driver
        return "Водителя сменили."

    def start_run(self, truck: 'Truck') -> str:
        truck.set_state(InRunState())
        return "Грузовик отправлен на маршрут."

    def start_repair(self, truck: 'Truck') -> str:
        truck.set_state(InRepairState())
        return "Грузовик отправлен на ремонт."



class InRunState(TruckState):
    """
    Состояние, когда грузовик на маршруте.
    """
    def change_driver(self, truck: 'Truck', new_driver: str) -> str:
        return "Ошибка: Нельзя сменить водителя в пути."

    def start_run(self, truck: 'Truck') -> str:
        return "Ошибка: Грузовик уже на маршруте."

    def start_repair(self, truck: 'Truck') -> str:
        truck.set_state(InRepairState())
        return "Грузовик отправлен на ремонт."



class InRepairState(TruckState):
    """
    Состояние, когда грузовик в ремонте.
    """
    def change_driver(self, truck: 'Truck', new_driver: str) -> str:
        truck.driver = new_driver
        return "Водитель успешно поменян."

    def start_run(self, truck: 'Truck') -> str:
        if random.choice([True, False]):
            truck.set_state(InRunState())
            return "Грузовик отправлен на маршрут."
        else:
            truck.set_state(InBaseState())
            return "Грузовик вернулся на базу."

    def start_repair(self: 'Truck') -> str:
        return "Ошибка: Грузовик уже в ремонте."
