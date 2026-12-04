from os import path

file_path = path.join("09_file_handling", "text.txt")

with open(file_path, "r") as f:
    print(f.read())
    f.seek(0)
    print(f.read())
    f.seek(0)
    print(f.readline())
    print(f.readline())
    print(f.readline())
    f.seek(0)
    print(f.readlines())

with open(file_path, "r") as f:
    for line in f:
        print(line, end="")
