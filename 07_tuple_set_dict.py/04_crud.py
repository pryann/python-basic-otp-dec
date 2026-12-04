from users import users


def generate_id():
    return max((u["id"] for u in users), default=0) + 1


def find_user(user_id):
    for u in users:
        if u["id"] == user_id:
            return u


print(find_user(3))


def update_user(user_id, payload):
    user = find_user(user_id)
    if user:
        user.update(payload)
        return user


print(update_user(1, {"first_name": "John", "last_name": "Doe"}))
print(users)


def create_user(payload):
    users.append({"id": generate_id(), **payload})
    return users[-1]


print(
    create_user(
        {
            "first_name": "NEW",
            "last_name": "NAME",
            "email": "fmacskeaghan9@fema.gov",
        }
    )
)


def remove_user(user_id):
    user = find_user(user_id)
    if user is not None:
        users.remove(user)
        return user


print(remove_user(1))
print("---")
print(users)
