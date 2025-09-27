def handle_exceptions(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as err:
            print(f"Произошла ошибка: {err}")
            return None

    return wrapper


@handle_exceptions
def exception_func(x):
    return 10 / x


print(exception_func(5))
print(exception_func(2))
