
attendance = {}

# Add attendance record
def record_attendance():
    reg = input("Enter registration number: ")
    date = input("Enter lecture date (YYYY-MM-DD): ")

    status = input("Enter P for Present or A for Absent: ").upper()

    if status == "P":
        present = True
    elif status == "A":
        present = False
    else:
        print("Invalid attendance status.")
        return

    if reg not in attendance:
        attendance[reg] = {}

    attendance[reg][date] = present
    print("Attendance recorded successfully.")


# Calculate attendance percentage
def attendance_percentage(reg):
    records = attendance[reg]

    total = len(records)
    present = sum(records.values())

    if total == 0:
        return 0

    return (present / total) * 100


# Display student attendance
def display_attendance():
    reg = input("Enter registration number: ")

    if reg in attendance:
        percentage = attendance_percentage(reg)

        print("Registration number:", reg)
        print("Attendance percentage:", percentage, "%")
        print("Lectures attended:", sum(attendance[reg].values()))
    else:
        print("Student not found.")


# Display students below 75%
def low_attendance():
    for reg in attendance:
        percentage = attendance_percentage(reg)

        if percentage < 75:
            print(reg, "-", percentage, "%")


# Display students who attended a lecture
def students_present():
    date = input("Enter lecture date: ")

    for reg, records in attendance.items():
        if date in records and records[date]:
            print(reg)


# Display students who missed a lecture
def students_absent():
    date = input("Enter lecture date: ")

    for reg, records in attendance.items():
        if date in records and not records[date]:
            print(reg)


# Main menu
while True:
    print("\nSTUDENT ATTENDANCE SYSTEM")
    print("1. Record attendance")
    print("2. Display student attendance")
    print("3. Students below 75%")
    print("4. Display students present")
    print("5. Display students absent")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        record_attendance()
    elif choice == "2":
        display_attendance()
    elif choice == "3":
        low_attendance()
    elif choice == "4":
        students_present()
    elif choice == "5":
        students_absent()
    elif choice == "6":
        break
    else:
        print("Invalid choice.")
