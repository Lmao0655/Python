import json
from truck import Truck
from truck_state import InBaseState, InRunState, InRepairState

def load_trucks_from_file(file_path: str) -> list[Truck] | None:
    """
    Загружает данные о грузовиках из указанного файла и создает объекты Truck.

    Параметры:
        file_path (str): Путь к файлу с данными о грузовиках в формате JSON.

    Возвращает:
        list: Список объектов Truck, если файл найден и успешно загружен; иначе None.
    """
    trucks = []
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
        for item in data:
            state = get_state_from_name(item["state_name"])
            trucks.append(Truck(item["id"], item["name"], item["driver"], state))
        return trucks
    except FileNotFoundError:
        print("Файл не найден, проверьте путь и попробуйте снова.")
        return None

def save_trucks_to_file(file_path: str, trucks: list[Truck]) -> None:
    """
    Сохраняет данные о грузовиках в указанный файл.

    Параметры:
        file_path (str): Путь к файлу для сохранения данных о грузовиках.
        trucks (list): Список объектов Truck для сохранения.
    """
    data = []
    for truck in trucks:
        if isinstance(truck.state, InRunState):
            state_name = "run"
        elif isinstance(truck.state, InBaseState):
            state_name = "base"
        elif isinstance(truck.state, InRepairState):
            state_name = "repair"
        else:
            state_name = "unknown"

        truck_data = {
            "id": truck.id,
            "name": truck.name,
            "driver": truck.driver,
            "state_name": state_name
        }

        data.append(truck_data)

    try:
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)
        print("Данные успешно сохранены.")
    except Exception as e:
        print(f"При сохранении возникла ошибка: {e}")

def get_state_from_name(state_name: str) -> InBaseState | InRunState | InRepairState:
    """
    Возвращает объект состояния грузовика на основе имени состояния.

    Параметры:
        state_name (str): Имя состояния ("run", "repair" или "base").

    Возвращает:
        TruckState: Объект состояния (InRunState, InRepairState или InBaseState).
    """
    if state_name == "run":
        return InRunState()
    elif state_name == "repair":
        return InRepairState()
    else:
        return InBaseState()