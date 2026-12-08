
contacts = {}

# Add a contact
def add_contact():
    name = input("Enter name: ")

    if name in contacts:
        print("Contact already exists.")
    else:
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }

        print("Contact added successfully.")


# Search for a contact
def search_contact():
    name = input("Enter name to search: ")

    if name in contacts:
        print("Name:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
        print("Address:", contacts[name]["address"])
    else:
        print("Contact not found.")


# Update contact details
def update_contact():
    name = input("Enter name to update: ")

    if name in contacts:
        contacts[name]["phone"] = input("Enter new phone number: ")
        contacts[name]["email"] = input("Enter new email: ")
        contacts[name]["address"] = input("Enter new address: ")

        print("Contact updated successfully.")
    else:
        print("Contact not found.")


# Delete a contact
def delete_contact():
    name = input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


# Display all contacts
def display_contacts():
    if len(contacts) == 0:
        print("No contacts available.")
    else:
        for name, details in contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            print("Address:", details["address"])


# Main menu
while True:
    print("\nCONTACT MANAGEMENT SYSTEM")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Display all contacts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        display_contacts()
    elif choice == "6":
        print("Goodbye.")
        break
    else:
        print("Invalid choice.")
