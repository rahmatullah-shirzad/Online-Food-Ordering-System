import csv
from datetime import datetime
from tabulate import tabulate

def main():
    menu = load_menu()
    cart = {}

    print("===========================")
    print("Online Food Ordering System")
    print("===========================")

    while True:
        print("\n1. Display Menu")
        print("2. Add to Cart")
        print("3. Calculate Bill")
        print("4. Save Order")
        print("5. Exit")

        choice = input("Enter your choice >> ").strip()

        if choice == "1":
            table = [[k, v["name"], v["category"], f"${v['price']:.2f}"] for k, v in menu.items()]
            print(tabulate(table, headers=["ID", "Item", "Category", "Price"], tablefmt="grid"))

        elif choice == "2":
            try:
                item_id = input("Enter Food ID: ").strip()
                qty = int(input("Enter Quantity: "))
                add_to_cart(cart, menu, item_id, qty)
                print("Added to cart!")
            except ValueError:
                print("Invalid Food ID or quantity.")

        elif choice == "3":
            if not cart:
                print("Your cart is empty.")
            else:
                subtotal, tax, total = calculate_bill(cart, menu)
                print(f"Subtotal: ${subtotal:.2f} | Tax: ${tax:.2f} | Total: ${total:.2f}")

        elif choice == "4":
            if not cart:
                print("Your cart is empty.")
            else:
                try:
                    name = input("Enter customer name: ")
                    _, _, total = calculate_bill(cart, menu)
                    save_order(name, cart, total)
                    print("Order saved!")
                    cart.clear()
                except ValueError as e:
                    print(e)

        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Please enter a number between 1 and 5.")



def load_menu(filename="menu.csv"):
    menu = {}
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                menu[row["id"]] = {
                    "name": row["name"],
                    "category": row["category"],
                    "price": float(row["price"])
                }
    except FileNotFoundError:
        print("File Not Found")
    return menu


def add_to_cart(cart, menu, item_id, quantity):
    if item_id not in menu or quantity <= 0:
        raise ValueError("Invalid item ID or quantity")

    if item_id in cart:
        cart[item_id] += quantity
    else:
        cart[item_id] = quantity

    return cart


def calculate_bill(cart, menu, tax_rate=0.05):
    subtotal = 0.0
    for item_id, qty in cart.items():
        price = menu[item_id]["price"]
        subtotal += price * qty

    tax = subtotal * tax_rate
    total = subtotal + tax
    return (round(subtotal, 2), round(tax, 2), round(total, 2))


def save_order(customer_name, cart, total, filename="orders.csv"):
    if not customer_name.strip() or not cart:
        raise ValueError("Customer name and cart cannot be empty")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    items_summary = ", ".join(f"{item_id}x{qty}" for item_id, qty in cart.items())

    try:
        with open(filename, "r") as f:
            has_header = len(f.read().strip()) > 0
    except FileNotFoundError:
        has_header = False

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        if not has_header:
            writer.writerow(["timestamp", "customer_name", "items", "total"])
        writer.writerow([timestamp, customer_name.strip(), items_summary, total])

    return True

if __name__ == "__main__":
    main()