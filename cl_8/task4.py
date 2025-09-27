nums = [45, 90, 44, 37, 95, 50, 220, 185, 210, 205, 25, 33]

filtered = list(filter(lambda x: x % 15 == 0, nums))

print("Исходный список:", nums)
print("Числа которые делятся на 15 без остатка:", filtered)

input()