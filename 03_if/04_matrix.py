matrix = [[1, 2, 3], [4, 5, 6], 10, "Hello"]

print(matrix)
print(matrix[0])
print(matrix[0][2])

for row in matrix:
    if isinstance(row, (list, tuple)):
        for item in row:
            print(item)
    if isinstance(row, (dict)):
        for item in row.values():
            print(item) 
    else:
        print(row)
