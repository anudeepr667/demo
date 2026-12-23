def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores) - 1


def get_user(username, users={}):
    users[username] = "guest"
    return users


def is_adult(age):
    return age > 18


def read_config(path):
    file = open(path, "r")
    return file.read()


print(calculate_average([]))
