# Glory to Nlogonia

coordinates = []
print("Введите координаты точки раздела, затем координаты дома:")
# Вывел текст вне цикла чтобы не повторялось (ради красоты)

for i in range(4):
    number = int(input())
    coordinates.append(number)

# Координаты Точки Раздела
x0 = coordinates[0]
y0 = coordinates[1]

# Координаты дома (минусовые индексы ради интереса)
x = coordinates[-2]
y = coordinates[-1]

if x > x0 and y > y0:
    print("NE")
elif x < x0 and y > y0:
    print("NW")
elif x > x0 and y < y0:
    print("SE")
elif x < x0 and y < y0:
    print("SW")
else:
    print("border")

input()