students = [
    ["CS001", "John"],
    ["CS002", "Mary"],
    ["CS003", "Peter"],
    ["CS004", "Ann"]
]

def find_student(students, reg):
    for student in students:

        if student[0] == reg:
            return student

    return None

print(find_student(students, "CS002"))

#dictionary
student_dict = {
    "CS001": "John",
    "CS002": "Mary",
    "CS003": "Peter",
    "CS004": "Ann"
}

def find_student(student_dict, reg):

    if reg in student_dict:
        return student_dict[reg]

    return None

print(find_student(student_dict, "CS002"))