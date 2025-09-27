import json
import os

employees = []
FILE_PATH = "input.json"


def load_employees() -> list:
    """
    Функция загружает контакты из файла json
    """
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Файл {FILE_PATH} не найден.")
        return None


def save_employees(file_name: str, data: list) -> None:
    """
    сохраняет файл c отфильтрованными сотрудниками
    """
    with open(file_name, "w+") as file:
        json.dump(data, file, indent=4)
    print(f"Список сохранен в файл {file_name}.")


def filter_employees(employees: list, position: str) -> list:
    filtered = []
    for employee in employees:
        if employee['position'].lower() == position.lower():
            filtered.append(employee)

    if not filtered:
        raise ValueError(f"Нет сотрудников с должностью: {position}")

    return filtered


def print_table(employees_list: list) -> None:
    """
    Печатает таблицу сотрудников
    """
    print("-" * 63)
    print(f"| {'Номер':<6} | {'ФИО':<25} | {'Должность':<10} | {'Год':<10} |")
    print("|-" + "-" * 6 + "-|-" + "-" * 25 + "-|-" + "-" * 10 + "-|-" + "-" * 10 + "-|")
    for i, emp in enumerate(employees_list, start=1):
        full_name = f"{emp['name']} {emp['lastname']}"
        print(f"| {i:<6} | {full_name:<25} | {emp['position']:<10} | {emp['begin_year']:<10} |")
    print("-" * 63)


def main() -> None:
    """
    Основная функция программы
    """
    data = load_employees()

    if data is None:
        return

    print(" " * 17, "Список всех сотрудников")
    print_table(data)
    while True:
        position = input("Введите должность для фильтрации: ").strip()

        try:
            filtered_employees = filter_employees(data, position)
            print("\n", " " * 20, "Результат")
            print_table(filtered_employees)
            print("-" * 63)
            save_employees("out.json", filtered_employees)
            break
        except ValueError as e:
            print(e)
            continue


main()
input()
