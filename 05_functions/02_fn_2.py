def calculate_gross_price(price, vat_percent=27):
    return price * (1 + vat_percent / 100)


print(calculate_gross_price(1000, 10))
print(calculate_gross_price(1000))


def append_to_basket(item, korb=None):
    if korb is None:
        korb = []
    korb.append(item)
    return korb


# basket = []
# print(append_to_basket("banana", basket))
# print(append_to_basket("orange", basket))
# print(basket)

print(append_to_basket("banana"))
print(append_to_basket("orange"))

# v1
# def is_even_number(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"


# v2
# def is_even_number(num):
#     if num % 2 == 0:
#         return "Even"
#     return "Odd"


# v3
# def is_even_number(num):
#     return "Even" if num % 2 == 0 else "Odd"


def is_even_number(num):
    return num % 2 == 0


print(is_even_number(1))
print(is_even_number(2))


def my_gcd(a, b):
    # if b == 0:
    #     return a
    # else:
    #     return my_gcd(b, a % b)
    print(a, b)
    return a if b == 0 else my_gcd(b, a % b)


print(my_gcd(90034, 343))
