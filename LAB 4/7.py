
cart = {}

# Add a product
def add_product():
    product_id = input("Enter product ID: ")

    if product_id in cart:
        print("Product already exists.")
    else:
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        cart[product_id] = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

        print("Product added successfully.")


# Remove a product
def remove_product():
    product_id = input("Enter product ID: ")

    if product_id in cart:
        del cart[product_id]
        print("Product removed.")
    else:
        print("Product not found.")


# Change product quantity
def change_quantity():
    product_id = input("Enter product ID: ")

    if product_id in cart:
        quantity = int(input("Enter new quantity: "))

        if quantity > 0:
            cart[product_id]["quantity"] = quantity
            print("Quantity updated.")
        else:
            print("Quantity must be greater than zero.")
    else:
        print("Product not found.")


# Display shopping cart
def display_cart():
    if len(cart) == 0:
        print("Your cart is empty.")
    else:
        for product_id, details in cart.items():
            print("\nProduct ID:", product_id)
            print("Name:", details["name"])
            print("Price:", details["price"])
            print("Quantity:", details["quantity"])


# Calculate subtotal
def calculate_subtotal():
    subtotal = 0

    for details in cart.values():
        subtotal += details["price"] * details["quantity"]

    return subtotal


# Calculate tax
def calculate_tax():
    return calculate_subtotal() * 0.16


# Calculate total
def calculate_total():
    return calculate_subtotal() + calculate_tax()


# Search for a product
def search_product():
    product_id = input("Enter product ID: ")

    if product_id in cart:
        print(cart[product_id])
    else:
        print("Product not found.")


# Main menu
while True:
    print("\nSHOPPING CART SYSTEM")
    print("1. Add product")
    print("2. Remove product")
    print("3. Change quantity")
    print("4. Display cart")
    print("5. Calculate subtotal")
    print("6. Calculate tax")
    print("7. Calculate total")
    print("8. Search product")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        remove_product()
    elif choice == "3":
        change_quantity()
    elif choice == "4":
        display_cart()
    elif choice == "5":
        print("Subtotal:", calculate_subtotal())
    elif choice == "6":
        print("Tax:", calculate_tax())
    elif choice == "7":
        print("Total:", calculate_total())
    elif choice == "8":
        search_product()
    elif choice == "9":
        break
    else:
        print("Invalid choice.")
