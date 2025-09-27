# Задание 8. Кукушка

total_days = int(input("Enter the number of days: ")) # Общее количество дней

years = total_days // 365 # цельное деление на кол-во дней в году
months = total_days % 365 // 30 # Остаток от предыдущего деления на кол-во дней в месяце
days = total_days % 365 % 30 # Остаток от остатка (оставшиеся дни)

age = [years, months, days]

print(f"Years: {age[0]}; Months: {age[1]}; Days: {age[2]};")

input()