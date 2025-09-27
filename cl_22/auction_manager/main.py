from product_manager import ProductManager
import time


def initialize_products(manager: ProductManager) -> None:
    """
    Инициализирует начальный список продуктов.
    Принимает объект manager для управления продуктами.

    :param manager: ProductManager
            Объект для управления продуктами и сохранения их в файл.

    :return: None
    """
    try:
        num_products = int(input("Введите количество продуктов для добавления: "))
    except ValueError:
        print("Некорректное число. Попробуйте снова.")
        return initialize_products(manager)

    for i in range(num_products):
        print(f"\nДобавление продукта {i + 1}")
        name = input("Введите название продукта: ")

        try:
            price = int(input("Введите начальную цену продукта: "))
        except ValueError:
            print("Некорректная цена. Пожалуйста, введите число.")
            continue

        product = manager.add_product(name, price)
        print(f"Продукт '{product.name}' добавлен с начальной ценой {product.price} $")

    manager.save_products()
    print("Продукты успешно сохранены в файл.")


def display_products(products: list) -> None:
    """
    Отображает список продуктов с небольшим ожиданием перед выводом.

    :param products: list
            Список объектов продуктов для отображения.
    :return: None
    """
    time.sleep(1.5)
    print("\n№ |  Название продукта")
    for idx, product in enumerate(products, start=1):
        print(f"{idx:>2}|  {product.name}")

def main() -> None:
    """
    Главная функция программы, управляющая процессом инициализации и взаимодействия с продуктами.

    """
    manager = ProductManager()
    products = manager.get_products()
    if not products:
        print("Пожалуйста, создайте начальный список продуктов.")
        initialize_products(manager)
    else:
        print("Продукты успешно загружены из файла.")

    while True:
        display_products(products)
        choice = input("\nВведите номер продукта для получения подробной информации\n\
или 'exit' для выхода\n>>> ").strip()
        if choice.lower() == "exit":
            manager.save_products()
            break
        if not choice.isdigit() or not (1 <= int(choice) <= len(products)):
            print("Некорректный номер. Попробуйте снова.")
            continue

        product = products[int(choice) - 1]
        print(f"\nПродукт: {product.name}")
        print(f"Цена: {product.price} $")
        print(f"Почетный код: {product.honorary_code}")
        print(f"Состояние: {product.state.__class__.__name__}")

        try:
            action = input("""
\nВыберите действие (введите соответствующее число):
1) Выставить на аукцион
2) Поднять цену
3) Выдать победителю
4) Снять с торгов
""").strip()
            if action == "1":
                print(product.set_up())
                manager.override_file()
            elif action == "2":
                amount = float(input("Введите сумму повышения цены: "))
                print(product.raise_price(amount))
                manager.override_file()
            elif action == "3":
                print(product.give_to_the_winner())
                manager.override_file()
            elif action == "4":
                print(product.set_off())
                manager.override_file()
            else:
                print("Некорректное действие. Пожалуйста, выберите одно из предложенных чисел.")
                time.sleep(1)

        except ValueError:
            print("Некорректный ввод")

        manager.save_products()

if __name__ == "__main__":
    main()