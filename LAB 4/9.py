patients = {}


def register_patient():
    patient_id = input("Enter patient ID: ")

    if patient_id in patients:
        print("Patient already exists.")
    else:
        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        department = input("Enter department: ")
        diagnosis = input("Enter diagnosis: ")
        priority = input("Enter priority (High/Medium/Low): ").lower()

        patients[patient_id] = {
            "name": name,
            "age": age,
            "department": department,
            "diagnosis": diagnosis,
            "priority": priority,
            "status": "Waiting"
        }

        print("Patient registered successfully.")


def search_patient():
    patient_id = input("Enter patient ID: ")

    if patient_id in patients:
        print(patients[patient_id])
    else:
        print("Patient not found.")


def update_patient():
    patient_id = input("Enter patient ID: ")

    if patient_id in patients:
        print("1. Update name")
        print("2. Update age")
        print("3. Update department")
        print("4. Update diagnosis")
        print("5. Update priority")

        choice = input("Enter choice: ")

        if choice == "1":
            patients[patient_id]["name"] = input("Enter new name: ")
        elif choice == "2":
            patients[patient_id]["age"] = int(input("Enter new age: "))
        elif choice == "3":
            patients[patient_id]["department"] = input("Enter new department: ")
        elif choice == "4":
            patients[patient_id]["diagnosis"] = input("Enter new diagnosis: ")
        elif choice == "5":
            patients[patient_id]["priority"] = input(
                "Enter new priority: "
            ).lower()
        else:
            print("Invalid choice.")
            return

        print("Patient information updated.")
    else:
        print("Patient not found.")


def remove_patient():
    patient_id = input("Enter patient ID: ")

    if patient_id in patients:
        del patients[patient_id]
        print("Patient removed successfully.")
    else:
        print("Patient not found.")


def display_patients():
    if len(patients) == 0:
        print("No patients registered.")
    else:
        for patient_id, details in patients.items():
            print("\nPatient ID:", patient_id)
            print("Name:", details["name"])
            print("Age:", details["age"])
            print("Department:", details["department"])
            print("Diagnosis:", details["diagnosis"])
            print("Priority:", details["priority"])
            print("Status:", details["status"])


def display_by_priority():
    print("\n--- PATIENTS BY PRIORITY ---")

    for priority in ["high", "medium", "low"]:
        print("\n", priority.upper(), "PRIORITY")

        for patient_id, details in patients.items():
            if details["priority"] == priority:
                print(patient_id, "-", details["name"])


def waiting_patients():
    print("\n--- PATIENTS WAITING FOR TREATMENT ---")

    found = False

    for patient_id, details in patients.items():
        if details["status"] == "Waiting":
            print(patient_id, "-", details["name"])
            found = True

    if not found:
        print("No patients waiting.")


def main():
    while True:
        print("\n--- HOSPITAL PATIENT MANAGEMENT SYSTEM ---")
        print("1. Register patient")
        print("2. Search patient")
        print("3. Update patient")
        print("4. Remove patient")
        print("5. Display all patients")
        print("6. Display patients by priority")
        print("7. Display waiting patients")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_patient()
        elif choice == "2":
            search_patient()
        elif choice == "3":
            update_patient()
        elif choice == "4":
            remove_patient()
        elif choice == "5":
            display_patients()
        elif choice == "6":
            display_by_priority()
        elif choice == "7":
            waiting_patients()
        elif choice == "8":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice.")


main()