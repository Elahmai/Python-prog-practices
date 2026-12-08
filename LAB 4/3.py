
books = {}

# Add a book
def add_book():
    isbn = input("Enter book ISBN: ")

    if isbn in books:
        print("Book already exists.")
    else:
        title = input("Enter book title: ")
        author = input("Enter author: ")
        category = input("Enter category: ")

        books[isbn] = {
            "title": title,
            "author": author,
            "category": category,
            "available": True
        }

        print("Book added successfully.")


# Search for a book using ISBN
def search_isbn():
    isbn = input("Enter ISBN: ")

    if isbn in books:
        print(books[isbn])
    else:
        print("Book not found.")


# Search for a book using title
def search_title():
    title = input("Enter book title: ")
    found = False

    for isbn, details in books.items():
        if details["title"].lower() == title.lower():
            print("ISBN:", isbn)
            print(details)
            found = True

    if not found:
        print("Book not found.")


# Borrow a book
def borrow_book():
    isbn = input("Enter ISBN of the book: ")

    if isbn not in books:
        print("Book not found.")
    elif books[isbn]["available"]:
        books[isbn]["available"] = False
        print("Book borrowed successfully.")
    else:
        print("This book has already been borrowed.")


# Return a book
def return_book():
    isbn = input("Enter ISBN of the book: ")

    if isbn not in books:
        print("Book not found.")
    elif books[isbn]["available"]:
        print("This book was not borrowed.")
    else:
        books[isbn]["available"] = True
        print("Book returned successfully.")


# Display available books
def available_books():
    for isbn, details in books.items():
        if details["available"]:
            print(isbn, details)


# Display borrowed books
def borrowed_books():
    for isbn, details in books.items():
        if not details["available"]:
            print(isbn, details)


# Remove a book
def remove_book():
    isbn = input("Enter ISBN of the book: ")

    if isbn in books:
        del books[isbn]
        print("Book removed successfully.")
    else:
        print("Book not found.")


# Main menu
while True:
    print("\nLIBRARY MANAGEMENT SYSTEM")
    print("1. Add book")
    print("2. Search by ISBN")
    print("3. Search by title")
    print("4. Borrow book")
    print("5. Return book")
    print("6. Display available books")
    print("7. Display borrowed books")
    print("8. Remove book")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        search_isbn()
    elif choice == "3":
        search_title()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        available_books()
    elif choice == "7":
        borrowed_books()
    elif choice == "8":
        remove_book()
    elif choice == "9":
        break
    else:
        print("Invalid choice.")
