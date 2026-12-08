students = []


def find_index(reg):

    index = 0

    for s in students:

        if s[0] == reg:
            return index

        index += 1

    return -1

def register(reg, name, course):

    if find_index(reg) != -1:
        print("Duplicate registration number")
        return

    students.append([reg, name, course])

    print("Registered:", name)

def display_all():

    if len(students) == 0:
        print("No students registered")
        return

    for s in students:

        print(
            "Reg:", s[0],
            "Name:", s[1],
            "Course:", s[2]
        )


def search(reg):

    i = find_index(reg)

    if i == -1:
        print("Student not found")

    else:

        s = students[i]

        print(
            "Reg:", s[0],
            "Name:", s[1],
            "Course:", s[2]
        )


def delete(reg):

    i = find_index(reg)

    if i == -1:
        print("Student not found")

    else:

        students.pop(i)

        print("Deleted:", reg)


def count_students():

    count = 0

    for s in students:
        count += 1

    return count

while True:

    print("\nSTUDENT REGISTRATION SYSTEM")

    print("1. Register")
    print("2. Display all")
    print("3. Search")
    print("4. Delete")
    print("5. Count students")
    print("6. Quit")

    choice = input("Choose: ")

    if choice == "1":

        reg = input("RegNo: ")
        name = input("Name: ")
        course = input("Course: ")

        register(reg, name, course)

    elif choice == "2":

        display_all()

    elif choice == "3":

        reg = input("RegNo: ")

        search(reg)

    elif choice == "4":

        reg = input("RegNo: ")

        delete(reg)

    elif choice == "5":

        print("Total students:", count_students())

    elif choice == "6":

        break

    else:

        print("Invalid choice")