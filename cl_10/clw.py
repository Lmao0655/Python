def factorial(n):
    print(n)
    if n == 0:
        return 1

    return n * factorial(n - 1)


print(factorial(5))


def all_list_items(l):
    if not l:
        return

    item = l.pop()
    print(item)

    return all_list_items(l)

lst = [1, "Second", 3, "end"]
all_list_items(lst)



def sum_numbers(n):
    if n == 0:
        return 0

    return n % 10 + sum_numbers(n // 10)


print(sum_numbers(10234))