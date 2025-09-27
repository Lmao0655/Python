# Телефонная книга
import time

contacts = [
{"name": "John", "phone": "123456781"},
{"name": "Jane", "phone": "654678910"},
{"name": "Robert", "phone": "+123456"},
]


def get_list(contact_list):
    """
    Функция выводит список контактов
    """
    print("-----Список-контактов-----")
    print("Имя    Номер")
    for contact in contact_list: # Выводит каждый контакт из списка
        print(f'{contact["name"]} - {contact["phone"]}')
        print("-" * 15)
    return contact_list


def contact_exists(name):
    """
    Функция проверяет есть ли указанный по имени контакт
    """
    for contact in contacts: # Перебор списка на наличие схожего значения
        if contact["name"].lower() == name:
            return True
    return False


def find_contact():
    """
    Функция ищет нужный контакт по имени путем перебора
    """
    print("^" * 20)
    name = input("Введите имя контакта: \n>>>").lower()

    if contact_exists(name): # функция "Имеется ли данный контакт?"
        for contact in contacts:
            if contact["name"].lower() == name:
                print(f"{contact['name']} - {contact['phone']}") # Отображает искомый контакт с номером
                return contact
    print("Контакт не найден")
    return None


def add_contact():
    """
    Функция добавления контакта(словаря) в список
    """
    print("_" * 15)

    name = input("Введите имя контакта:\n>>>")

    if contact_exists(name): # функция "Имеется ли данный контакт?"
        print("Контакт с таким именем уже существует.")
        return

    phone = input("Введите номер контакта:\n>>>")
    if not phone.isdigit():  # Проверка, что номер состоит только из цифр. Без неё - вылет.
        print("Ошибка: номер должен содержать только цифры.")
        return

    for contact in contacts:  # Отдельную функцию для проверки номера делать не стал
        if contact["phone"] == phone:
            print("Контакт с таким номером уже существует.")
            return

    new_contact = ({"name": name, "phone": phone})
    contacts.append(new_contact) # Добавляет мини-словарь в конец списка
    print("Новый контакт добавлен.")


def edit_contact():
    """
    Функция изменяет имя и номер контакта.
    """
    print("_" * 10)

    contact = find_contact() # Юзер ищет контакт, который хочет изменить
    if contact is None:
        return

    new_name = input("Введите новое имя:\n>>>")

    if contact_exists(new_name):  # проверка чтобы имена не дублировались
        print("Контакт с таким именем уже существует")
        return

    new_phone = input("Введите новый номер:\n>>>")

    if not new_phone.isdigit():  # Проверка, что номер состоит только из цифр
        print("Ошибка: номер должен содержать только цифры.")
        return

    for contact in contacts:  # Отдельную функцию для проверки номера делать не стал
        if contact["phone"] == new_phone:
            print("Контакт с таким номером уже существует.")
            return

    # Изменяем данные словаря
    contact["name"] = new_name
    contact["phone"] = new_phone
    print("-----------------")
    print("Контакт обновлен")


def delete_contact():
    """
    Функция удаляет выбранный контакт
    """
    contact = find_contact() # Используем find_contact для поиска контакта

    print("_" * 15)

    if contact_exists(contact["name"].lower()):
        confirm = input(f"Вы уверены что хотите удалить контакт {contact['name']}? (Да/Нет)\n>>>").lower()

        # Честно даже не знаю куда здесь лучше поставить .lower()
        if confirm == "да":
            contacts.remove(contact) # Удаляем контакт
            print(f"Контакт {contact['name']} удален.")
        elif confirm == "нет":
             print(f"Контакт {contact['name']} не удален.")
        else:
            print("Ошибка ввода команды.")
    else:
        print("Контакт не найден")
        return


def exit_contacts():
    """
    Функция выхода из программы
    """
    print("Выход из программы...")
    print("ヾ(＾ ∇ ＾). Good Bye!") # Уходим красиво
    time.sleep(2)
    exit()


def engine():
    """
    Основной двигатель работы справочника
    Постоянно выводит список команд,
    Принимает команду и запускает нужную функцию.
    """
    while True:
        commands_list = (f"\n\
        -------Телефонная-книга-------\n\
        list - вывести контакты,\n\
        find - найти контакт,\n\
        add - добавить контакт, \n\
        edit - изменить контакт, \n\
        delete - удалить контакт,\n\
        exit - выход\n\
        -----------------------------\n\
       <<<Введите комманду>>>")
        print(commands_list)


        command = input(">>>").lower() # Ввод команды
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
        elif command == "exit":
            exit_contacts()
        else:
            print("Неверная команда. Попробуйте снова.")


engine()
