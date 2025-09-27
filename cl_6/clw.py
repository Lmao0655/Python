import time

USER_LOGS = {}

def logs(**user): # **kwargs
    uuid - len(USER_LOGS) + 1
    USER_LOGS[uuid] = user

    return "Данные добавлены в журнал логгирования"

def create_new_user(name, age, country, married):
    user = {
        "name": name,
        "age": age,
        "country": country,
        "married": married,
    }

    user_info = (f"Создан новый юзер:\n\t"
                 f"Имя: {name}\n\t"
                 f"Возраст: {age}\n\t"
                 f"Страна: {country}\n\t"
                 f"Семейное положение:{married}")

    logs(**user)

    return user_info

def main():
    while True:
        name = input("Введите имя: ")
        age = input("Введите возраст: ")
        country = input("Введите страну: ")
        married = input("Введите семейное положение: ")

        new_user = create_new_user(name, age, country, married)
        print(new_user)
        print(USER_LOGS)

        exit_program = input("Continue? (Y/N)")
        print("Quit...")
        time.sleep(1)



