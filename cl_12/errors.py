# ИСКЛЮЧЕНИЯ TRY EXCEPT
from fileinput import filename


# def raise_error():
#     raise ValueError("Вызов из raise_error")
#
#
#
# raise_error()
#
#
# # graceful shutdown
#
# try:
#     raise_error()
# except:
#     print("В функции сработала ошибка")
#
#
# try:
#     x = int(input("Введите число: "))  # Здесь может возникнуть ошибка, если введено не число
# except ValueError:
#     print("Это не число!")  # Этот код выполнится, если возникла ошибка ValueError
# else:
#     print(f"Вы ввели число {x}")  # Этот код выполнится, если не было ошибок
# finally:
#     print("Программа завершена.")  # Этот код выполнится в любом случае
#

# def read_numbers(filename):
#     numbers = []
#     with open(filename, "r") as f:
#         for line in f:
#             value = int(line)
#             numbers.append(value)
#
#     return numbers
#
#
# try:
#     filename = "numbers.txt"
#     numbers = read_numbers(filename)
#     print(numbers)
# except Exception as error:
#     # print(f"Файл {filename} не найден")
#     print(error)
#
# while True:
#     try:
#         first_num = int(input("1st num: "))
#         second_num = int(input("2nd num: "))
#         print(first_num / second_num)
#     except ZeroDivisionError as e:
#         print({
#             "Ты зачем ноль выбрал": str(e),
#         })
#     except ValueError as e:
#         print({
#             "Ну тут не цифра блииин. Подумай": str(e),
#         })
#     else:
#         break
#

# def process_data(data: int):
#     try:
#         if not isinstance(data, int):
#             # В начале функция проверяет, является ли аргумент data целым числом (используя isinstance(data, int)).
#             raise TypeError("Expected an integer")
#             # Если это не целое число, то вызывается ошибка TypeError с сообщением "Expected an integer".
#
#         return data + 1  # Если data — это целое число, то функция возвращает результат data + 1.
#
#     except TypeError:
#         raise
#
#
# try:
#     print(process_data(1))
#     process_data("string")
# except TypeError as e:
#     print("Catch in outer block", e)


def multi_processing(data: int):
    try:
        if data == 0:
            raise ZeroDivisionError("НА ноль не делим")
        elif data < 0:
            raise ValueError("CHto za negative")
    except ZeroDivisionError:
        print("Handled ZeroDivisionError in func")
        raise
    except ValueError as e:
        print("Caught ValueErrooooor: ", e)


try:
    multi_processing(-5)
except Exception as e:
    print("EXCEPTION: ", e)
