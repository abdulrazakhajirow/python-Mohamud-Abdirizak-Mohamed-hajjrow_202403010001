# main.py
# FoodExpress ordering program (debugged version).

from food_order import calculate_total


def main():
    # BUG FIX 1: float()/int() crashed with ValueError on input like "abc" or "2.5".
    # Catch the error and show a message instead of crashing.
    try:
        price = float(input("Price (RM): "))
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Invalid input. Price must be a number and quantity a whole number.")
        return

    total = calculate_total(price, quantity)

    # BUG FIX 2: zero/negative values used to be accepted (invalid orders).
    # calculate_total now returns an error message for them; show it instead of
    # formatting it with :.2f, which would crash on a string.
    if isinstance(total, str):
        print(f"Order rejected: {total}")
        return

    print(f"Total Payment = RM {total:.2f}")


if __name__ == "__main__":
    main()
