filename = "sample.txt"

with open(filename, "w") as f:
    f.write("Hello Python")

with open(filename, "r") as file:
    content = file.read()

print(content)
