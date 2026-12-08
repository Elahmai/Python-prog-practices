marks = [67, 85, 92, 74, 99, 81, 68]

highest = marks[0]
second = None

for mark in marks:
    if mark > highest:
        second = highest
        highest = mark

    elif mark < highest and (second is None or mark > second):
        second = mark

print("Highest:", highest)
print("Second highest:", second)
