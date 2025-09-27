from truck_manager import TruckManager

def main() -> None:
    """
    Основная функция для запуска программы по управлению данными о грузовиках.

    Пользователь вводит путь к файлу с данными о грузовиках (truck_data.json).
    Если данные успешно загружены, вызывается меню взаимодействия с пользователем.

    :returns: None
    """
    file_path = input('Введите путь к файлу с данными о грузовиках (truck_data.json): ')
    trucks_manager = TruckManager(file_path)

    if trucks_manager.load_trucks():
        trucks_manager.display_menu()
    else:
        print("Не удалось загрузить данные. Проверьте путь к файлу.")

if __name__ == "__main__":
    main()