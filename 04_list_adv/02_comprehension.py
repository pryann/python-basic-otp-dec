net_prices = [100, 1000, 2500]
hungarian_vat_multiplier = 1.27
# gross_prices = []
# for i in net_prices:
#     gross_prices.append(i * hungarian_vat_multiplier)
gross_prices = [i * hungarian_vat_multiplier for i in net_prices]

nums = list(range(1, 11))

# even = []
# for i in nums:
#     if i % 2 == 0:
#         even.append(i)

even = [i for i in nums if i % 2 == 0]

print(even)

matrix = [[j for j in range(3)] for _ in range(3)]
print(matrix)
flatten_matrix = [item for row in matrix for item in row]
print(flatten_matrix)
