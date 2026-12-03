yearly_salaries = [
    200_000,
    120_000,
    130_000,
    40_000,
    39_000,
    70_000,
    57_000,
    98_000,
]

high_salary_threshold = 100_000
sum_low_salaries = 0
sum_high_salaries = 0
count_low_salaries = 0
count_high_salaries = 0

for salary in yearly_salaries:
    if salary > high_salary_threshold:
        sum_high_salaries += salary
        count_high_salaries += 1
    else:
        sum_low_salaries += salary
        count_low_salaries += 1

print(sum_high_salaries)
print(sum_low_salaries)
print(count_low_salaries)
print(count_high_salaries)
