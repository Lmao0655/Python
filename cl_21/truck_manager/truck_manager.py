import json
from truck import Truck
from truck_state import InBaseState, InRunState, InRepairState
from file_manager import load_trucks_from_file, save_trucks_to_file


class TruckManager:
    """
    Класс для управления данными о грузовиках, включая загрузку, отображение, обновление состояния и сохранение.
    """

    def __init__(self, file_path):
        """
        Инициализирует объект TruckManager с указанным путем к файлу.

        Параметры:
            file_path (str): Путь к файлу с данными о грузовиках
            (или просто название файла если он в той же папке).
        """
        self.file_path = file_path
        self.trucks = []

    def load_trucks(self):
        """
        Загружает данные о грузовиках из файла.

        Возвращает:
            bool: True, если данные успешно загружены, иначе False.
        """
        trucks = load_trucks_from_file(self.file_path)
        if trucks is not None:
            self.trucks = trucks
            return True
        return False

    def save_trucks(self) -> None:
        """
        Сохраняет текущее состояние грузовиков в файл.
        """
        save_trucks_to_file(self.file_path, self.trucks)

    def display_menu(self) -> None:
        """
         Отображает меню для взаимодействия с пользователем.
         """
        while True:
            print("""

  ------------------------------------------------           
                [Меню программы:]
  [1] - Отобразить текущее состояние грузовиков.
  [2] - Показать данные грузовика по ID.
  [3] - Обновить состояние грузовика.
  [4] - Завершить программу и сохранить изменения.
  ------------------------------------------------
            """)
            choice = input("Выберите действие: ")
            if choice == '1':
                self.display_trucks()
            elif choice == '2':
                self.show_truck_by_id()
            elif choice == '3':
                self.update_truck_state()
            elif choice == '4':
                self.save_trucks()
                break
            else:
                print("Неверный выбор, попробуйте снова.")

    def display_trucks(self) -> None:
        """
        Отображает список всех грузовиков с их состояниями, водителями и идентификаторами.
        """
        print(f"{'№':^5} | {'Грузовик':^20} | {'Водитель':^15} | {'Состояние':^10}")
        print("-" * 6 + "+" + "-" * 22 + "+" + "-" * 17 + "+" + "-" * 13)
        for i, truck in enumerate(self.trucks, start=1):
            if isinstance(truck.state, InBaseState):
                state_name = "На базе"
            else:
                if isinstance(truck.state, InRunState):
                    state_name = "На маршруте"
                else:
                    state_name = "В ремонте"
            print(f"{truck.id:^5} | {truck.name:^20} | {truck.driver:^15} | {state_name:^10}")

    def show_truck_by_id(self) -> None:
        """
          Отображает информацию о грузовике по его ID.
        """
        try:
            truck_id = int(input("Введите идентификационный номер(ID) грузовика: "))
            truck = None

            for t in self.trucks:
                if t.id == truck_id:
                    truck = t
                    break

            if truck:
                if isinstance(truck.state, InBaseState):
                    state_name = "На базе"
                elif isinstance(truck.state, InRunState):
                    state_name = "На маршруте"
                elif isinstance(truck.state, InRepairState):
                    state_name = "В ремонте"
                else:
                    state_name = "Неизвестное состояние"

                print(f"\nМарка: {truck.name}\nВодитель: {truck.driver}\nСостояние: {state_name}")
            else:
                print("Грузовик с таким номером не найден.")

        except ValueError:
            print("Неверный формат ID.")

    def update_truck_state(self) -> None:
        """
        Обновляет состояние грузовика по его идентификатору и заданному состоянию ('base', 'run', 'repair').
        """
        try:
            truck_id, new_state = input("\n\
Укажите номер грузовика и состояние через пробел ('base', 'run', 'repair'): ").split()
            truck_id = int(truck_id)

            new_state = new_state.lower()

            truck = None

            for t in self.trucks:
                if t.id == truck_id:
                    truck = t
                    break
            if truck:
                match new_state:
                    case "base":
                        truck.set_state(InBaseState())
                        print(f"Состояние грузовика '{truck.name}' обновлено. Грузовик на базе.")
                    case "run":
                        print(truck.start_run())
                    case "repair":
                        print(truck.start_repair())
                    case _:
                        print("Неизвестное состояние. Доступные состояния: 'base', 'run', 'repair'.")
                self.save_trucks()
            else:
                print("Грузовик с таким номером не найден.")
        except ValueError:
            print("Неверный формат ввода. Укажите ID грузовика и состояние через пробел (например, '1 run').")

