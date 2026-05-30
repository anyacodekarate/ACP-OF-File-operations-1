file = open("students.txt", "r")

print(file.read(10))

file.seek(0)
print(file.readline())

file.seek(0)
print(file.readline())
print(file.readline())
print(file.readline())

file.seek(0)
print(file.readlines())

file.seek(0)
for line in file:
    print(line)

file.close()