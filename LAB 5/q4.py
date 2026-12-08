
students = ["John", "Mary", "Peter", "Ann", "David"]

def search_student(students, name):
    index = 0

    for i in students:
        if i == name:
            return index

        index = index + 1

    return -1


# Test 
print(search_student(students, "Peter"))
print(search_student(students, "James"))