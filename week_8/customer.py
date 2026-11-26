# customer.py
# Collects the customer's order details.

DELIVERY_FEE = 5.00


def get_customer():
    print("=== Customer Information ===")

    # input
    name = input("Customer Name : ")
    food = input("Food Ordered (Cake/Muffin) : ")
    quantity = int(input("Quantity : "))
    price = float(input("Price per Item (RM): "))
    delivery = input("Delivery (Y/N): ")

    # if-else: charge RM 5.00 for delivery, otherwise no charge
    if delivery.strip().upper() == "Y":
        delivery_charges = DELIVERY_FEE
    else:
        delivery_charges = 0.00

    return name, food, quantity, price, delivery_charges
