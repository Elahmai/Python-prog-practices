def my_len(lst):

    count = 0

    for i in lst:
        count += 1

    return count

def my_max(lst):

    if my_len(lst) == 0:
        return None

    biggest = lst[0]

    for x in lst:

        if x > biggest:
            biggest = x

    return biggest

def my_min(lst):

    if my_len(lst) == 0:
        return None

    smallest = lst[0]

    for x in lst:

        if x < smallest:
            smallest = x

    return smallest

def my_count(lst, value):

    count = 0

    for x in lst:

        if x == value:
            count += 1

    return count

# Testing
numbers = [10, 20, 30, 20, 40, 50, 20]

print("Length:", my_len(numbers))
print("Maximum:", my_max(numbers))
print("Minimum:", my_min(numbers))
print("Count of 20:", my_count(numbers, 20))