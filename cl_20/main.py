from animal import Animal, add_animal
from actions import choose_action
import time

animals = [
    Animal("Бобр", 3),
    Animal("Вомбат", 8),
    Animal("Черепаха", 150)
]

def main():
    """
    Основная функция программы.
    Пользователь может добавлять животных, кормить, играть, лечить и отображать список животных.
    """
    print("\nЗверинец:")
    for animal in animals:
        animal.display()

    while True:
        action = choose_action()
        if action == 1:
            add_animal(animals)
        elif action in {2, 3, 4, 5}:
            if animals:
                for i, animal in enumerate(animals, 1):
                    print(f"{i}. {animal.name}, Возраст: {animal.age}")
                try:
                    animal_id = int(input("Выберите номер животного: ")) - 1
                    if animal_id < 0 or animal_id >= len(animals):
                        print("Некорректный номер. Попробуйте снова.")
                        continue
                    animal = animals[animal_id]
                except ValueError:
                    print("Некорректный ввод. Введите число.")
                    continue
                if action == 2:
                    animal.feed()
                    animal.is_alive()
                elif action == 3:
                    animal.play()
                    animal.is_alive()
                elif action == 4:
                    animal.heal()
                    animal.is_alive()
                elif action == 5:
                    animal.display()
                for animal in animals[:]:
                    if not animal.is_alive():
                        print(f"{animal.name} больше не с нами....")
                        animals.remove(animal)

            else:
                print("Список животных пуст...")
        elif action == 6:
            print("Выключение...")
            time.sleep(1.5)
            exit()

        for animal in animals:
            animal.display()
        print("\n")



if __name__ == "__main__":
    main()
