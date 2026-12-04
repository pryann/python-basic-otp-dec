from os import path

file_path = path.join("09_file_handling", "backup.txt")

with open(file_path, "w") as f:
    # f.write("Hello pyhtonian!")
    f.writelines(["first\n", "second\n", "third"])

with open(file_path, "a") as f:
    f.write("\nNEW LINE")
