users = {
    'John': 500,
    'Sam': 5874,
    'Dave': 560,
    'Cat': 400,
    'Jack': 5874,
    'Michael': 20
}


def top_three_users(users: dict) -> list:
    """
    Сортируем пользователей по количеству входов в порядке убывания
    """
    sorted_users = sorted(users.items(), key=lambda x: x[1], reverse=True)
    top_three = [sorted_users[0][0], sorted_users[1][0], sorted_users[2][0]]
    return top_three


result = top_three_users(users)
print("Три пользователя, которые чаще всего входили в систему:", result)

input()
