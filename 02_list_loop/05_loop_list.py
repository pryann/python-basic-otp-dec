yearly_salaries = [
    120_000,
    70_000,
    57_000,
    98_000,
]

for i in yearly_salaries:
    print(i)

# for i in range(len(yearly_salaries)):
#     print(f"index: {i}, value: {yearly_salaries[i]}")

for i, v in enumerate(yearly_salaries):
    print(f"index: {i}, value: {v}")
