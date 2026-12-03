# orderd,indexed,mutable,allow duplicated members, can conatins any types of data

data = [True, True, "Hi", 10, False, None, 10, "Bye", 12.123, [1, 2, 3]]

yearly_salaries = [
    120_000,
    70_000,
    57_000,
    98_000,
]

print(len(yearly_salaries))
print(yearly_salaries[0])
yearly_salaries[0] = 0
print(yearly_salaries)
print([1, 2, 3] + [4, 5, 6])
print([1, 2, 3] * 3)

yearly_salaries.append(100_000)
print(yearly_salaries)

yearly_salaries.extend([44_000, 99_000])
print(yearly_salaries)

yearly_salaries.insert(1, 111_000)
print(yearly_salaries)

# remove  first
yearly_salaries.remove(111_000)
print(yearly_salaries)

# remove by  index, default: last
yearly_salaries.pop()
print(yearly_salaries)

del yearly_salaries[0]
print(yearly_salaries)

yearly_salaries.append(44_000)
print(yearly_salaries)
print(yearly_salaries.count(44_000))

yearly_salaries.sort(reverse=True)
print(yearly_salaries)

yearly_salaries.reverse()
print(yearly_salaries)

user = ["John", "Doe", "teacher"]
user_text = " ".join(user)
print(user_text)
print(user_text.split())
