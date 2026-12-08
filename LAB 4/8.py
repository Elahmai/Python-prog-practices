network = {}


def create_account():
    name = input("Enter username: ")

    if name in network:
        print("Account already exists.")
    else:
        network[name] = set()
        print("Account created successfully.")


def add_friend():
    user = input("Enter your username: ")
    friend = input("Enter friend's username: ")

    if user not in network or friend not in network:
        print("One or both users do not exist.")
    elif user == friend:
        print("You cannot add yourself.")
    else:
        network[user].add(friend)
        network[friend].add(user)
        print("Friend added successfully.")


def remove_friend():
    user = input("Enter your username: ")
    friend = input("Enter friend's username: ")

    if user in network and friend in network[user]:
        network[user].remove(friend)
        network[friend].remove(user)
        print("Friend removed successfully.")
    else:
        print("They are not friends.")


def view_friends():
    user = input("Enter username: ")

    if user in network:
        print("Friends:", network[user])
    else:
        print("User not found.")


def check_friends():
    user1 = input("Enter first username: ")
    user2 = input("Enter second username: ")

    if user1 in network and user2 in network:
        if user2 in network[user1]:
            print("They are friends.")
        else:
            print("They are not friends.")
    else:
        print("User not found.")


def common_friends():
    user1 = input("Enter first username: ")
    user2 = input("Enter second username: ")

    if user1 in network and user2 in network:
        common = network[user1] & network[user2]
        print("Common friends:", common)
    else:
        print("User not found.")


while True:
    print("\n--- SIMPLE SOCIAL NETWORK ---")
    print("1. Create account")
    print("2. Add friend")
    print("3. Remove friend")
    print("4. View friends")
    print("5. Check friendship")
    print("6. Find common friends")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        add_friend()
    elif choice == "3":
        remove_friend()
    elif choice == "4":
        view_friends()
    elif choice == "5":
        check_friends()
    elif choice == "6":
        common_friends()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")