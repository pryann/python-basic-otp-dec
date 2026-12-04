for i in range(10):
    print(i)

i = 0
while i < 10:
    print(i)
    i += 1

while True:
    grade = input("Kérek egy édemjegyet (1-5): ")
    if grade.isdigit() and 0 < int(grade) < 6:
        print("Ez egy érdemjegy")
        break
    print("Ez NEM érdemjegy!")


# Csak szimpla példa, nem túl bonyolult és valós logika
# Messze nem ent. grade kód
# is_grade = False
# is_passed = False
# while not (is_passed and is_grade):
#     grade = input("Kérek egy édemjegyet (1-5): ")
#     if grade.isdigit() and 0 < int(grade) < 6:
#         print("Ez egy érdemjegy")
#         is_grade = True
#     else:
#         print("Ez NEM érdemjegy!")

#     if grade != "1":
#         print("Megfelelt")
#         is_passed = True
#     else:
#         print("Nem felelt meg")

#     print("Lefutott egy loop")
