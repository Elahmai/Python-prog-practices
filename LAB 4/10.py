students = {}
courses = set()


def add_student():
    reg = input("Enter registration number: ")

    if reg in students:
        print("Student already exists.")
    else:
        name = input("Enter student name: ")
        programme = input("Enter programme: ")
        year = int(input("Enter year of study: "))

        students[reg] = {
            "name": name,
            "programme": programme,
            "year": year,
            "courses": set(),
            "marks": {}
        }

        print("Student added successfully.")


def delete_student():
    reg = input("Enter registration number: ")

    if reg in students:
        del students[reg]
        print("Student deleted.")
    else:
        print("Student not found.")


def search_student():
    reg = input("Enter registration number: ")

    if reg in students:
        print(students[reg])
    else:
        print("Student not found.")


def update_student():
    reg = input("Enter registration number: ")

    if reg in students:
        students[reg]["name"] = input("Enter new name: ")
        students[reg]["programme"] = input("Enter new programme: ")
        students[reg]["year"] = int(input("Enter new year: "))

        print("Student updated.")
    else:
        print("Student not found.")


def display_students():
    for reg, details in students.items():
        print("\nRegistration:", reg)
        print("Name:", details["name"])
        print("Programme:", details["programme"])
        print("Year:", details["year"])
        print("Courses:", details["courses"])
        print("Marks:", details["marks"])


def add_course():
    course = input("Enter course name: ")
    courses.add(course)
    print("Course added.")


def register_course():
    reg = input("Enter student registration number: ")
    course = input("Enter course name: ")

    if reg in students and course in courses:
        students[reg]["courses"].add(course)
        print("Student registered for course.")
    else:
        print("Student or course not found.")


def drop_course():
    reg = input("Enter registration number: ")
    course = input("Enter course name: ")

    if reg in students and course in students[reg]["courses"]:
        students[reg]["courses"].remove(course)
        students[reg]["marks"].pop(course, None)
        print("Course dropped.")
    else:
        print("Course not found.")


def display_courses():
    print("Available courses:", courses)


def enter_marks():
    reg = input("Enter registration number: ")
    course = input("Enter course name: ")

    if reg in students and course in students[reg]["courses"]:
        mark = float(input("Enter marks: "))

        if 0 <= mark <= 100:
            students[reg]["marks"][course] = mark
            print("Marks recorded.")
        else:
            print("Marks must be between 0 and 100.")
    else:
        print("Student or registered course not found.")


def calculate_average(reg):
    marks = students[reg]["marks"]

    if len(marks) == 0:
        return 0

    return sum(marks.values()) / len(marks)


def determine_grade(mark):
    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "E"


def display_performance():
    for reg, details in students.items():
        average = calculate_average(reg)

        print("\nStudent:", details["name"])
        print("Average:", average)

        if details["marks"]:
            print("Grade:", determine_grade(average))
        else:
            print("Grade: No marks recorded")


def highest_lowest():
    results = []

    for reg, details in students.items():
        if details["marks"]:
            average = calculate_average(reg)
            results.append((reg, details["name"], average))

    if len(results) == 0:
        print("No marks available.")
        return

    highest = max(results, key=lambda x: x[2])
    lowest = min(results, key=lambda x: x[2])

    print("Highest performing student:", highest)
    print("Lowest performing student:", lowest)


def statistics():
    print("Total students:", len(students))
    print("Number of unique courses:", len(courses))

    all_marks = []

    for details in students.values():
        for mark in details["marks"].values():
            all_marks.append(mark)

    if all_marks:
        print("Average mark:", sum(all_marks) / len(all_marks))
        print("Highest mark:", max(all_marks))
        print("Lowest mark:", min(all_marks))
    else:
        print("No marks available.")

    for course in courses:
        count = 0

        for details in students.values():
            if course in details["courses"]:
                count += 1

        print(course, ":", count, "students")


while True:
    print("\n--- MINI STUDENT INFORMATION SYSTEM ---")
    print("1. Add student")
    print("2. Delete student")
    print("3. Search student")
    print("4. Update student")
    print("5. Display students")
    print("6. Add course")
    print("7. Register student for course")
    print("8. Drop course")
    print("9. Display courses")
    print("10. Enter marks")
    print("11. Calculate averages and grades")
    print("12. Highest and lowest performing students")
    print("13. Display statistics")
    print("14. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        delete_student()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        display_students()
    elif choice == "6":
        add_course()
    elif choice == "7":
        register_course()
    elif choice == "8":
        drop_course()
    elif choice == "9":
        display_courses()
    elif choice == "10":
        enter_marks()
    elif choice == "11":
        display_performance()
    elif choice == "12":
        highest_lowest()
    elif choice == "13":
        statistics()
    elif choice == "14":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")