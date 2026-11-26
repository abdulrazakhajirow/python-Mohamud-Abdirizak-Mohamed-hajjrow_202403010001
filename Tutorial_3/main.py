# main.py
# Main program: gets the order from the cashier and prints the bill.

from utils import calculate_total, print_receipt


def get_quantity(item):
    # keep asking until the cashier enters a whole number of 0 or more
    while True:
        try:
            qty = int(input(f"{item} quantity: "))
            if qty >= 0:
                return qty
            print("Quantity cannot be negative.")
        except ValueError:
            print("Please enter a whole number.")


def main():
    name = input("Customer name: ")
    coffee = get_quantity("Coffee")
    tea = get_quantity("Tea")
    sandwich = get_quantity("Sandwich")

    total = calculate_total(coffee, tea, sandwich)
    print_receipt(name, coffee, tea, sandwich, total)


if __name__ == "__main__":
    main()
