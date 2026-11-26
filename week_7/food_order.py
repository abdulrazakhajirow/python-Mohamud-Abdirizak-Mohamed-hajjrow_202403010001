# food_order.py
# Business logic for FoodExpress orders.


def calculate_total(price, quantity):
    # validate the price: must be a number greater than 0
    if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
        return "invalid price"

    # validate the quantity: must be a whole number greater than 0
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return "invalid quantity"

    return price * quantity


# the test file calls food_order(price, quantity), so give it the same function
food_order = calculate_total
