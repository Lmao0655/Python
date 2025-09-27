from dates import current_date, new_year
from dates_operations.time_until_new_year import time_until_new_year

def main():
    now = current_date()  # Получаем текущую дату
    new_year = new_year_date(year=2025, month=1, day=1)  # Устанавливаем дату нового года
    until_new_year = time_until_new_year(new_year, now)  # Вычисляем разницу до нового года

    days = until_new_year.days  # Получаем количество дней
    hours = until_new_year.seconds // 3600  # Преобразуем секунды в часы

    print(f"До НГ осталось {days} дней и {hours} часов")

main()