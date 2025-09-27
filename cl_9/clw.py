import os
from datetime import datetime, timedelta

# path = os.getcwd() + "/test_dir"

print(os.name)
# print(path)
#
# os.mkdir(path)


print(os.environ)

my_datetime = datetime(year=2025, month=10, day=7, hour=20, minute=44, second=50)

delta = timedelta(days=7)
new_datetime = my_datetime + delta

now = datetime.now()

print(now, "тип -", type(now))

# f = now.strftime("%Y-%m-%d")

f = now.strftime("%A, %B, %d, %Y, %H:%M") # Из даты в строку

print(f)

p = datetime.strptime(f, "%A, %B, %d, %Y, %H:%M") # ИЗ строки в дату

print(p, type(p))
