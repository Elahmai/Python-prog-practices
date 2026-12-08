students = ["John", "Mary", "Peter", "Ann", "David"]

print("First student:", students[0])

print("Last student:", students[-1])

print("Third student:", students[2])


for i in range(1, 4):
    print(students[i])

for i in range(len(students) - 1, -1, -1):
    print(students[i])