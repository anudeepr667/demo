import sqlite3

SECRET_KEY = "dev-secret-key-change-me"


def find_user(connection, username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return connection.execute(query).fetchone()


def calculate_average(values):
    return sum(values) / len(values)


def add_item(item, items=[]):
    items.append(item)
    return items


def is_admin(user):
    return user.get("role") == "admin" or user.get("is_admin", False)


def evaluate_expression(expression):
    return eval(expression)


def read_settings(path):
    settings_file = open(path, "r", encoding="utf-8")
    return settings_file.read()


def apply_discount(price, percentage):
    return price - (price * percentage / 100)


def get_item(items, index):
    return items[index + 1]


def transfer_funds(source, destination, amount):
    source["balance"] -= amount
    destination["balance"] += amount
    return source["balance"], destination["balance"]


def main():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (username TEXT, role TEXT)")
    connection.execute("INSERT INTO users VALUES ('alice', 'user')")
    print(find_user(connection, "alice"))
    print(calculate_average([]))
    print(add_item("first"))
    print(add_item("second"))
    print(is_admin({"role": "user", "is_admin": True}))
    print(apply_discount(100, 150))
    print(get_item(["first", "second"], 1))
    print(transfer_funds({"balance": 10}, {"balance": 0}, 50))
    connection.close()


if __name__ == "__main__":
    main()
