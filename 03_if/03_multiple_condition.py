from re import A


age = 100

# A   B   A and B
# 0   0     0
# 0   1     0
# 1   0     0
# 1   1     1
if age < 18:
    print("Kiskorú")
# elif age >= 18 and age < 65:
elif 18 <= age < 65:
    print("Felnőtt")
else:
    print("Nyugdíjas")


prog_lang = "java"
backend_languages = ["java", "python"]
# if prog_lang == "java" or prog_lang == "python":
#     print("backend")
# A   B   A or B
# 0   0     0
# 0   1     1
# 1   0     1
# 1   1     1
if prog_lang in backend_languages:
    print("backend")

temperature = 50
humidity = 70
rain = True

if temperature > 30 or humidity < 70 and not rain:
    print("dry  whether")
# not rain            False
# humidity < 70       True
# False and  True     False
# temperature > 30    True
# False or True       True

if (temperature > 30 or humidity < 70) and not rain:
    print("dry  whether")
# temperature > 30    True
# humidity < 70       True
# True or True        True
# not rain            False
# True and False      False
