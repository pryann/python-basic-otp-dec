abc = "abc"
a, b, c = abc
print(a, b, c)

nums = [1, 2, 3, 4, 5, 6, 7]
first, second, *_, last = nums
print(first, second, last, sep="\n")

# a, b, c = "a", "b", "c"
# first, second, last = nums[0], nums[1], nums[-1]

a = 10
b = 20

# tmp = b
# b = a
# a = tmp
# print(a, b)
# data swap
a, b = b, a
print(a, b)
