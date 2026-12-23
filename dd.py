API_KEY = "sk_test_123456"


def add_item(item, items=[]):
    items.append(item)
    return items


def calculate_average(total, count):
    return total / count


def run_expression(expression):
    return eval(expression)


def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    return query


def transfer(balance, amount):
    balance -= amount
    return balance


print(calculate_average(10, 0))
