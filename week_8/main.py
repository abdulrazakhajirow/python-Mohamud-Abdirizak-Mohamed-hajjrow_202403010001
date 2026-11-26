# main.py
# Food Delivery System - backend receipt generator.

from customer import get_customer
from receipt import print_receipt


def main():

    name, food, quantity, price, delivery_charges = get_customer()  # getting the customer data

    print_receipt(name, food, quantity, price, delivery_charges)  # to print out the food receipt


if __name__ == "__main__":
    main()
