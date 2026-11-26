# Tutorial 3 – Café Billing Program

| Item | Price (RM) |
|---|---|
| Coffee | 8.50 |
| Tea | 6.00 |
| Sandwich | 12.00 |

## 1. Questions

### 1.1 Problem Statement
The café's cashier calculates every customer's bill by hand. This is slow and can lead to mistakes. The café needs a Python program that takes the customer's name and the quantity of each item, then calculates the total automatically and prints a receipt.

### 1.2 Inputs
- Customer name (text)
- Coffee quantity (whole number)
- Tea quantity (whole number)
- Sandwich quantity (whole number)

### 1.3 Outputs
A receipt that shows the customer name, the quantity of each item, and the **total bill in RM** (2 decimal places).

### 1.4 Typical Process Flow
1. Cashier enters the customer name.
2. Cashier enters the quantity of coffee, tea and sandwich.
3. Program multiplies each quantity by its price.
4. Program adds the three amounts to get the total.
5. Program prints the receipt.

### 1.5 Constraints
- Only three items are sold, with fixed prices (8.50, 6.00, 12.00).
- Quantities must be whole numbers and cannot be negative.
- The total is shown in RM with 2 decimal places.
- The logic functions must be in `utils.py` and the program is run from `main.py`.

## 2. Decomposition (Smaller Tasks)
| Sub-task | Where |
|---|---|
| Store the menu prices | `utils.py` (constants) |
| Get and check the input | `main.py` → `get_quantity()` |
| Calculate the total | `utils.py` → `calculate_total(coffee, tea, sandwich)` |
| Print the receipt | `utils.py` → `print_receipt(name, coffee, tea, sandwich, total)` |
| Control the program | `main.py` → `main()` |

## 3. Pseudocode
```
START
    INPUT name
    INPUT coffee, tea, sandwich      // must be whole numbers >= 0

    total = coffee * 8.50 + tea * 6.00 + sandwich * 12.00

    DISPLAY "===== RECEIPT ====="
    DISPLAY name, coffee, tea, sandwich
    DISPLAY "Total = RM", total (2 decimal places)
END
```

## 4. Code
- `utils.py`: `calculate_total()` and `print_receipt()` (Challenge 4.1)
- `main.py`: runs the program (Challenge 4.2). Run it with `python main.py`.

### Test
Input: Bobby, Coffee 3, Tea 3, Sandwich 2

Working: (3 × 8.50) + (3 × 6.00) + (2 × 12.00) = 25.50 + 18.00 + 24.00 = **RM 67.50** ✔ (matches the sample output)
