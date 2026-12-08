
marks = [67, 45, 82, 71, 56, 90, 38]

print("All marks:", marks)

total = 0

for mark in marks:
    total += mark

average = total / len(marks)
print("Average:", average)

lowest = marks[0]

for mark in marks:
    if mark < lowest:
        lowest = mark

print("Lowest mark:", lowest)


highest = marks[0]

for mark in marks:
    if mark > highest:
        highest = mark

print("Highest mark:", highest)