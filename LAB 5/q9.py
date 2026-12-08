students = []

def exists(reg_no):
    for s in students:
        if s == reg_no:
            return True

    return False

def add_student(reg_no):
    if exists(reg_no):
        print("Duplicate: Already registered")
    else:
        students.append(reg_no)
        print("Added:", reg_no)

def display_all():
    print("Registered students:")

    for s in students:
        print(s)

def search(reg_no):
    if exists(reg_no):
        print(reg_no, "is registered")
    else:
        print(reg_no, "not found")

def delete_student(reg_no):
    if exists(reg_no):
        students.remove(reg_no)
        print("Deleted:", reg_no)
    else:
        print("Student not found")

# testing
add_student("CS001")
add_student("CS002")
add_student("CS001")

display_all()

search("CS002")

delete_student("CS001")

display_all()