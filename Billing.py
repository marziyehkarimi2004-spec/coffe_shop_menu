def calculate_total(orders):
    total = 0

    for order in orders:
        total += order["price"] * order["quantity"]

    return total

def calculate_discount(total):
    if total > 1000000:
        discount = total * 0.10

    else:
        discount = 0

    return discount

def print_invoice(orders):
    if len(orders) == 0:
        print("No orders available to print an invoice.")

    else:
        total = calculate_total(orders)
        discount = calculate_discount(total)
        final_amount = total - discount

        print("\n========== Final Invoice ==========")

        for order in orders:
            print(f"Product: {order['product']}")
            print(f"Quantity: {order['quantity']}")

        print("-----------------------------------")
        print(f"Total amount: {total:,.0f} Toman")
        print(f"Discount: {discount:,.0f} Toman")
        print(f"Final amount: {final_amount:,.0f} Toman")
        print("===================================")