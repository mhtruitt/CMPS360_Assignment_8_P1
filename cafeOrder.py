"""
Campus Cafe Ordering System

A command-line program that lets a customer order food from a menu.
It asks for the customer's name, one or more menu items with quantities,
and a tip percentage, then prints a formatted receipt with tax, an
optional discount, and the final total.
"""

# ---------- Constants (values that never change while the program runs) ----------
TAX_RATE = 0.08              # float: 8% sales tax
DISCOUNT_THRESHOLD = 25.00   # float: orders at or above this amount get a discount
DISCOUNT_RATE = 0.10         # float: 10% off
MAX_QUANTITY = 20            # int: the most of one item allowed per line
LINE_WIDTH = 38              # int: width of the receipt in characters

# The menu is a dictionary: each key is the item number (a string) and each
# value is a tuple holding the item's name and price.
MENU = {
    "1": ("Cheeseburger", 8.50),
    "2": ("Chicken Wrap", 7.25),
    "3": ("Veggie Salad", 6.75),
    "4": ("French Fries", 3.50),
    "5": ("Lemonade", 2.25),
}


def show_menu():
    """Print every menu item using a for loop."""
    print("\nMenu")
    print("-" * LINE_WIDTH)
    for number, (name, price) in MENU.items():
        print(f"{number}. {name:<20}${price:>6.2f}")
    print("-" * LINE_WIDTH)


def ask_menu_choice():
    """Keep asking until the user types a valid menu number."""
    while True:
        choice = input("Enter the item number: ").strip()
        if choice in MENU:
            return choice
        print(f"  Please enter a number from 1 to {len(MENU)}.")


def ask_int(prompt, low, high):
    """Keep asking until the user types a whole number from low to high."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)  # input() always gives a string, so convert it
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please enter a number between {low} and {high}.")


def ask_float(prompt, low, high):
    """Keep asking until the user types a number from low to high."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Please enter a number, such as 15 or 18.5.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please enter a number between {low} and {high}.")


def ask_yes_no(prompt):
    """Keep asking until the user answers y or n. Returns True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please enter y or n.")


def money_line(label, amount):
    """Format one 'label ........ $amount' row of the receipt."""
    return f"{label:<{LINE_WIDTH - 10}}${amount:>9.2f}"


def print_receipt(customer_name, order, subtotal, discount, discount_applied,
                  tax, tip_percent, tip, total):
    """Display the formatted receipt."""
    print()
    print("=" * LINE_WIDTH)
    print("CAMPUS CAFE RECEIPT".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)
    print(f"Customer: {customer_name}")
    print("-" * LINE_WIDTH)

    # Loop through every item that was ordered.
    for line in order:
        line_total = line["price"] * line["quantity"]
        print(f"{line['name']:<16}{line['quantity']:>2} x ${line['price']:>5.2f} ${line_total:>9.2f}")

    print("-" * LINE_WIDTH)
    print(money_line("Subtotal:", subtotal))
    if discount_applied:
        print(money_line(f"Discount ({DISCOUNT_RATE:.0%}):", -discount))
    else:
        print(f"No discount (orders of ${DISCOUNT_THRESHOLD:.2f}+ get {DISCOUNT_RATE:.0%} off)")
    print(money_line(f"Tax ({TAX_RATE:.0%}):", tax))
    print(money_line(f"Tip ({tip_percent:g}%):", tip))
    print("=" * LINE_WIDTH)
    print(money_line("TOTAL:", total))
    print("=" * LINE_WIDTH)
    print("Thank you for your order!".center(LINE_WIDTH))


def main():
    print("=" * LINE_WIDTH)
    print("Welcome to the Campus Cafe!".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)

    # INPUT 1: the customer's name (a string)
    customer_name = input("What is your name? ").strip()
    if customer_name == "":
        customer_name = "Guest"

    show_menu()

    # The order is a list of dictionaries, one per item the customer adds.
    order = []
    ordering = True  # a boolean that controls the loop

    # LOOP: keep taking items until the customer says they are finished.
    while ordering:
        # INPUT 2: which menu item (a string)
        choice = ask_menu_choice()
        item_name, price = MENU[choice]

        # INPUT 3: the quantity (converted to an int)
        quantity = ask_int("Quantity: ", 1, MAX_QUANTITY)

        order.append({"name": item_name, "price": price, "quantity": quantity})
        print(f"  Added {quantity} x {item_name}.")

        ordering = ask_yes_no("Add another item? (y/n): ")

    # CALCULATION: add up the cost of every item with a loop.
    subtotal = 0.0
    for line in order:
        subtotal += line["price"] * line["quantity"]

    # IF/ELSE: large orders get a discount.
    if subtotal >= DISCOUNT_THRESHOLD:
        discount = subtotal * DISCOUNT_RATE
        discount_applied = True
    else:
        discount = 0.0
        discount_applied = False

    # INPUT 4: the tip percentage (a float)
    tip_percent = ask_float("Tip percentage (0-100): ", 0, 100)

    # CALCULATIONS: tax and tip are based on the price after the discount.
    discounted_subtotal = subtotal - discount
    tax = discounted_subtotal * TAX_RATE
    tip = discounted_subtotal * tip_percent / 100
    total = discounted_subtotal + tax + tip

    print_receipt(customer_name, order, subtotal, discount, discount_applied,
                  tax, tip_percent, tip, total)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        # Ctrl+C or Ctrl+D ends the program politely instead of showing an error.
        print("\nOrder cancelled. Goodbye!")
