# utils.py
# Logic functions for the cafe billing program.

# Menu prices in RM
COFFEE_PRICE = 8.50
TEA_PRICE = 6.00
SANDWICH_PRICE = 12.00


# this is a function for calculating
def calculate_total(coffee, tea, sandwich):
    # multiply each quantity by its price, then add them up
    total = (coffee * COFFEE_PRICE) + (tea * TEA_PRICE) + (sandwich * SANDWICH_PRICE)
    return total


# this is a function for printing the receipt
def print_receipt(name, coffee, tea, sandwich, total):
    print("\n===== RECEIPT =====")
    print(f"Customer : {name}")
    print(f"Coffee   : {coffee}")
    print(f"Tea      : {tea}")
    print(f"Sandwich : {sandwich}")
    print("-------------------")
    print(f"Total = RM {total:.2f}")
