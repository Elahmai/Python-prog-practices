tasks = []

def add_task(description):
    tasks.append({
        "Description": description,
        "Done": False
    })

    print("Task added successfully")

def display_tasks():
    i = 1

    for t in tasks:

        status = "Done" if t["Done"] else "Pending"

        print(i, ".", t["Description"], "-", status)

        i += 1

def complete_task(number):

    if number < 1 or number > len(tasks):
        print("Invalid task number")
        return

    tasks[number - 1]["Done"] = True

    print("Task completed")

def delete_task(number):

    if number < 1 or number > len(tasks):
        print("Invalid task number")
        return

    removed = tasks.pop(number - 1)

    print("Deleted:", removed["Description"])

def display_pending():

    i = 1

    for t in tasks:

        if not t["Done"]:
            print(i, ".", t["Description"])

        i += 1

while True:

    print("\n1. Add Task")
    print("2. Show all")
    print("3. Complete")
    print("4. Delete")
    print("5. Pending")
    print("6. Quit")

    choice = input("Choose: ")

    if choice == "1":
        add_task(input("Task: "))

    elif choice == "2":
        display_tasks()

    elif choice == "3":
        complete_task(int(input("Task number: ")))

    elif choice == "4":
        delete_task(int(input("Task number: ")))

    elif choice == "5":
        display_pending()

    elif choice == "6":
        break

    else:
        print("Invalid choice")