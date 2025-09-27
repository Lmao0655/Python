import json
import os
from contacts import contacts

FILE_PATH = "contacts.json"


def load_contacts() -> list:
    """
    Функция загружает контакты из файла json
    """
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    else:
        print(f"Файл {FILE_PATH} не найден.")
        print("Добавьте новые контакты для создания нового файла.")
        return []


def save_contacts() -> None:
    with open(FILE_PATH, "w+") as file:
        json.dump(contacts, file, indent=4)
    print(f"Контакты сохранены в файл {FILE_PATH}.")