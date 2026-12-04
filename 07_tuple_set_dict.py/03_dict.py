user = {
    "name": "John Doe",
    "age": 33,
    "status": "dead",
}

print(user["name"])
user["name"] = "Jane Doe"
print(user["name"])
user["hobbies"] = ["reading", "drawing"]
print(user)

user.pop("hobbies")
print(user)
user.update({"name": "Jack Smith", "job": "teacher"})
print(user)

for i in user:
    print(i)

for i in user.values():
    print(i)

# print(user.items())
for k, v in user.items():
    print(k, v)
