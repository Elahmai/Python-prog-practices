
students = {}

# Add a student
def add_student():
    reg = input("Enter registration number: ")

    if reg in students:
        print("Student already exists.")
        return

    name = input("Enter student name: ")
    students[reg] = {"name": name, "marks": {}}

    print("Student added successfully.")


# Record marks for courses
def record_marks():
    reg = input("Enter registration number: ")

    if reg not in students:
        print("Student not found.")
        return

    number = int(input("How many courses? "))

    for i in range(number):
        course = input("Enter course name: ")
        mark = float(input("Enter mark: "))
        students[reg]["marks"][course] = mark

    print("Marks recorded successfully.")


# Display all students
def display_students():
    if len(students) == 0:
        print("No students available.")
        return

    for reg, details in students.items():
        print("\nRegistration:", reg)
        print("Name:", details["name"])
        print("Marks:", details["marks"])


# Search for a student
def search_student():
    reg = input("Enter registration number: ")

    if reg in students:
        print("Name:", students[reg]["name"])
        print("Marks:", students[reg]["marks"])
    else:
        print("Student not found.")


# Calculate average mark
def calculate_average(reg):
    marks = students[reg]["marks"]

    if len(marks) == 0:
        return 0

    total = sum(marks.values())
    return total / len(marks)


# Check whether a student passed or failed
def check_result():
    reg = input("Enter registration number: ")

    if reg not in students:
        print("Student not found.")
        return

    average = calculate_average(reg)
    print("Average:", average)

    if average >= 50:
        print("Student has passed.")
    else:
        print("Student has failed.")


# Display student with the highest average
def highest_student():
    if len(students) == 0:
        print("No students available.")
        return

    best_reg = None
    highest_average = -1

    for reg in students:
        average = calculate_average(reg)

        if average > highest_average:
            highest_average = average
            best_reg = reg

    print("Best student:", students[best_reg]["name"])
    print("Registration:", best_reg)
    print("Average:", highest_average)


# Display students above a given mark
def students_above_mark():
    mark = float(input("Enter the mark: "))

    for reg, details in students.items():
        for course, score in details["marks"].items():
            if score > mark:
                print(details["name"], "-", course, "-", score)


# Main menu
while True:
    print("\nSTUDENT MARKS MANAGEMENT SYSTEM")
    print("1. Add student")
    print("2. Record marks")
    print("3. Display all students")
    print("4. Search student")
    print("5. Check average and result")
    print("6. Display highest-performing student")
    print("7. Display students above a given mark")
    print("8. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        record_marks()
    elif choice == "3":
        display_students()
    elif choice == "4":
        search_student()
    elif choice == "5":
        check_result()
    elif choice == "6":
        highest_student()
    elif choice == "7":
        students_above_mark()
    elif choice == "8":
        print("Thank you.")
        break
    else:
        print("Invalid choice.")


