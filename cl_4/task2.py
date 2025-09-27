from sys import maxsize

salaries = []

# Ввод пользователем зарплат
for i in range(3):
    sal = int(input(f"Введите зарплату работника {i + 1}: "))
    salaries.append(sal)

# Определяем наибольшую зарплату

if salaries[0] > salaries[1] and salaries[0] > salaries[2]:
    max_sal = salaries[0]
elif salaries[1] > salaries[2]:
    max_sal = salaries[1]
else:
    max_sal = salaries[2]

# Определяем наименьшую зарплату

if salaries[0] < salaries[1] and salaries[0] < salaries[2]:
    min_sal = salaries[0]
elif salaries[1] < salaries[2]:
    min_sal = salaries[1]
else:
    min_sal = salaries[2]

# Выводим разницу
print("Разница между между максимальной и минимальной зарплатой равна", max_sal - min_sal)

input()
