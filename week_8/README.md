# Food Delivery System – Receipt Generator

## Purpose of the Application
A small backend component for a **Food Delivery System**. It collects a customer's order (name, food, quantity, price, delivery option) and prints a receipt showing the subtotal, a 5% service charge, an RM 5.00 delivery charge (if delivery is chosen), and the final total.

The graphical interface is not ready yet, so this module runs in the terminal. Each responsibility is kept in its own module, following industry practice:

| Module | Responsibility |
|---|---|
| `customer.py` | `get_customer()` – collects the order input and decides the delivery charge |
| `receipt.py` | `print_receipt()` – calculates the subtotal, service charge and grand total, then prints the receipt |
| `main.py` | `main()` – the entry point that connects the two modules |

### Calculation
```
subtotal        = quantity × price
service_charge  = subtotal × 0.05
delivery_charge = 5.00 if delivery is "Y", otherwise 0.00
grand_total     = subtotal + service_charge + delivery_charge
```

## Tech Stack
- **Language:** Python 3
- **Libraries:** Python standard library only (no installs needed)
- **Tools:** GitHub / GitHub Codespaces (VS Code), Git for version control
- **Interface:** Command line (terminal)

## How to Use
1. Open a terminal in the `week_8` folder.
2. Run:
   ```bash
   python main.py
   ```
3. Enter the order details when asked:
   ```
   === Customer Information ===
   Customer Name : izzad
   Food Ordered (Cake/Muffin) : Cake
   Quantity : 2
   Price per Item (RM): 3.00
   Delivery (Y/N): Y
   ```
4. The receipt is printed:
   ```
   ========== RECEIPT ==========
   Customer : izzad
   Food     : Cake
   Quantity : 2
   Price    : RM 3.00
   -----------------------------
   Subtotal : RM 6.00
   Service Charge (5%) : RM 0.30
   Delivery Charge : RM 5.00
   -----------------------------
   TOTAL    : RM 11.30
   =============================
   ```

## Demonstration
Screen recording of the application running:

![Demo](demo.gif)

The GIF shows `python main.py` being run with the sample order above (izzad, 2 × Cake at RM 3.00, with delivery) and the receipt it prints.
