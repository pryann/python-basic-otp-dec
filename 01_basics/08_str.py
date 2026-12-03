text = "banana"
print(text)
#  fmt: off
text = 'banana'
print(text)

print("I'm a  teacher")
print('I\'m a  teacher')
print("\"cite\"")
print('"cite"')

print("""first line
  second     line""")

print("first line\nsecond line")

name = "John"
age = 33
print("Hi " + name)
print(name*3)

# "My name is John  and I'm 33 years old."
sentence = "My name is " + name + " and I'm " + str(age) + " years old."
print(sentence)
sentence = "My name is {} and I'm {} years old.".format(name, age)
print(sentence)
sentence = f"My name is {name.upper()} and I'm {age + 1} years old."
print(sentence)

PI_VALUE = 3.14659
print(f"The value of PI is {PI_VALUE:.2f}")
print(f"The value of PI is {round(PI_VALUE, 2)}")

print(name.upper(), "John".upper())

# fn
print(len(name))
print(name[0])
print(name[3])
# IndexError: string index out of range
# print(name[4])

# str is immutable
# TypeError: 'str' object does not support item assignment
# name[0] = "j"

#  fmt: on
print("capitalize:", "hello".capitalize())
print("islower:", name.islower())
print("index of 'o':", name.find("o"))
print("count of 'o':", name.count("o"))
print("replace 'o' to 'O':", name.replace("o", "O"))
print("remove leading spaces:", "    Bill    ".strip())

print("őőááűűúúóü")
