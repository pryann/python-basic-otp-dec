# Kérj be egy szöveget a felhasználótól, majd írassuk ki az utolsó karakterét!
text = input("Adj meg egy szöveget:")
# print(text[len(text) - 1])
print(text[-1])

# Írj egy Python programot, amely kiírja egy szöveg minden második karakterét!
text = "123456"
for i in range(1, len(text), 2):
    print(text[i])

# Adott egy string, amely szóközöket is tartalmaz.
# Írj egy programot, amely eltávolítja a szóköz karaktereket a stringből,
# majd a string karaktereit fordított sorrendben írja ki!
text = "Írj egy Python programot, amely kiírja egy szöveg minden második karakterét"
# rev = ""
# for i in range(len(text) - 1, -1, -1):
#     rev += text[i]
# print(rev.replace(" ", ""))
print(text[::-1].replace(" ", ""))
