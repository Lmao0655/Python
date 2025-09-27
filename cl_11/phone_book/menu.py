from contacts import get_list, add_contact, find_contact, edit_contact, delete_contact
from file_operations import load_contacts, save_contacts
from contacts import contacts
import time

def engine() -> None:
    """
    Основной двигатель работы справочника
    Постоянно выводит список команд,
    Принимает команду и запускает нужную функцию.
    """
    contacts.extend(load_contacts())  # Загружаем контакты из файла при старте
    while True:
        commands_list = (f"\n\
        -------Телефонная-книга-------\n\
        list - вывести контакты,\n\
        find - найти контакт,\n\
        add - добавить контакт, \n\
        edit - изменить контакт, \n\
        delete - удалить контакт,\n\
        save - сохранить контакты,\n\
        exit - выход\n\
        -----------------------------\n\
       <<<Введите команду>>>")
        print(commands_list)

        command = input(">>>").lower()  # Ввод команды
        if command == "list":
            get_list(contacts)

        elif command == "find":
            find_contact()

        elif command == "add":
            add_contact()

        elif command == "edit":
            edit_contact()

        elif command == "delete":
            delete_contact()

        elif command == "save":
            save_contacts()

        elif command == "exit":
            save_contacts()
            print("Выход из программы...")
            print("ヾ(＾ ∇ ＾). Good Bye!")  # Уходим красиво
            time.sleep(2)
            break

        else:
            print("Неверная команда. Попробуйте снова.")