# unordered, unchangable,, unindexed, contains unique element
my_set = {1, 2, 3}
print(my_set)
# TypeError: 'set' object is not subscriptable
# print(my_set[0])
for i in my_set:
    print(i)

my_set.add(4)
print(my_set)
my_set.update([5, 6, 7])
print(my_set)
# raise error if value not exists
my_set.remove(4)
print(my_set)
# not raise error
my_set.discard(10)
my_set.pop()
print(my_set)

x1 = {"a", "b", "c"}
x2 = {"b", "c", "d"}

print(x1.union(x2))
print(x1.intersection(x2))
print(x1.difference(x2))
print(x1.symmetric_difference(x2))
print({"b"}.isdisjoint(x2))
print(x1.issubset({"a", "b", "c", "d"}))
print(x1.issuperset({"a", "b"}))

nums = [1, 2, 3, 3, 1, 4, 5, 3, 3, 1]
# unique_nums = []
# for i in nums:
#     if i not in unique_nums:
#         unique_nums.append(i)
# print(unique_nums)
unique_nums = list(set(nums))
print(unique_nums)

print(x1.union(x2, {"a", "e"}, ["a", "b", "G"], ("K", "a")))
