# immutable list
# order, indexed, can contain multiple elements any type

rgb = (255, 255, 0)
print(rgb, type(rgb))
print(rgb[0])
# TypeError: 'tuple' object does not support item assignment
# rgb[0] = 10
print(rgb.count(255))
print(rgb.index(255))

# fmt:  off
one_sized = (1)
print(type(one_sized))
one_sized = (1,)
print(type(one_sized))

def stat(numbers):
  return min(numbers), max(numbers), sum(numbers)

result = stat(list(range(100)))
print(result, type(result))
