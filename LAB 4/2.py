
students = {}

# Add a student
def add_student():
    reg = input("Enter registration number: ")

    if reg in students:
        print("Student already exists.")
    else:
        students[reg] = set()
        print("Student added successfully.")


# Add a course to a student
def register_course():
    reg = input("Enter registration number: ")

    if reg not in students:
        print("Student not found.")
        return

    course = input("Enter course name: ")

    if course in students[reg]:
        print("Student is already registered for this course.")
    else:
        students[reg].add(course)
        print("Course registered successfully.")


# Display courses taken by a student
def display_courses():
    reg = input("Enter registration number: ")

    if reg in students:
        print("Courses:", students[reg])
    else:
        print("Student not found.")


# Display students taking a particular course
def display_students_in_course():
    course = input("Enter course name: ")

    for reg, courses in students.items():
        if course in courses:
            print(reg)


# Count students taking each course
def count_students():
    course_count = {}

    for courses in students.values():
        for course in courses:
            if course in course_count:
                course_count[course] += 1
            else:
                course_count[course] = 1

    print(course_count)


# Drop a course
def drop_course():
    reg = input("Enter registration number: ")

    if reg not in students:
        print("Student not found.")
        return

    course = input("Enter course to drop: ")

    if course in students[reg]:
        students[reg].remove(course)
        print("Course dropped successfully.")
    else:
        print("Student is not registered for that course.")


# Find courses shared by two students
def common_courses():
    reg1 = input("Enter first registration number: ")
    reg2 = input("Enter second registration number: ")

    if reg1 in students and reg2 in students:
        common = students[reg1] & students[reg2]
        print("Common courses:", common)
    else:
        print("One or both students were not found.")


# Main menu
while True:
    print("\nUNIVERSITY COURSE REGISTRATION SYSTEM")
    print("1. Add student")
    print("2. Register for course")
    print("3. Display student's courses")
    print("4. Display students in a course")
    print("5. Count students per course")
    print("6. Drop a course")
    print("7. Find common courses")
    print("8. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        register_course()
    elif choice == "3":
        display_courses()
    elif choice == "4":
        display_students_in_course()
    elif choice == "5":
        count_students()
    elif choice == "6":
        drop_course()
    elif choice == "7":
        common_courses()
    elif choice == "8":
        break
    else:
        print("Invalid choice.")
