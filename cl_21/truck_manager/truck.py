class Truck:
    """
    Класс, представляющий грузовик с ID, Названием грузовика, водителем и состоянием(статусом).

    Атрибуты:
        id (int): Уникальный идентификатор грузовика.
        name (str): Название или модель грузовика.
        driver (str): Имя текущего водителя грузовика.
        state (State): Текущее состояние грузовика.
    """
    def __init__(self, truck_id: int, name: str, driver: str, state: str) -> None:
        """
        Инициализирует объект Truck с ID, Названием грузовика, водителем и состоянием(статусом).

        Параметры:
            truck_id (int): Уникальный идентификатор грузовика.
            name (str): Название или модель грузовика.
            driver (str): Имя текущего водителя грузовика.
            state (State): Начальное состояние грузовика.
        """
        self.id = truck_id
        self.name = name
        self.driver = driver
        self.state = state

    def change_driver(self, new_driver: str) -> bool:
        """
        Изменяет текущего водителя грузовика.

        Параметры:
            new_driver (str): Имя нового водителя.

        Возвращает:
            bool: True, если смена водителя прошла успешно; False в противном случае.
        """
        return self.state.change_driver(self, new_driver)

    def start_run(self) -> bool:
        """
        Начинает рейс грузовика, изменяя его состояние.

        Возвращает:
            bool: True, если рейс успешно начат; False в противном случае.
        """
        return self.state.start_run(self)

    def start_repair(self) -> bool:
        """
        Начинает ремонт грузовика, изменяя его состояние.

        Возвращает:
            bool: True, если ремонт успешно начат; False в противном случае.
        """
        return self.state.start_repair(self)

    def set_state(self, new_state) -> None:
        """
        Устанавливает новое состояние для грузовика.

        Параметры:
            new_state (State): Новое состояние грузовика.
        """
        self.state = new_state