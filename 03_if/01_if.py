from traceback import print_tb


salary = 10_000
high_salary_threshold = 90_000
# HA feltétel IGAZ:
#   Akkor csináld ezt

if salary > high_salary_threshold:
    print("high salary")
else:
    print("Low salary")


grade = input("Adj meg egy érdemjegyet(1-5): ")

if grade == "1":
    print("Elégtelen")
elif grade == "2":
    print("Elégséges")
elif grade == "3":
    print("Közepes")
elif grade == "4":
    print("Jó")
elif grade == "5":
    print("Jeles")
else:
    print("Ez nem osztályzat")
