from Menu import menu

orders = []

def add_order():
    product = input("Enter product name: ").lower().strip()

    if product in menu:
        quantity = input("Enter quantity: ")

        if quantity.isdigit() and int(quantity) > 0:
            order = {
                "product": product,
                "price": menu[product],
                "quantity": int(quantity)
            }

            orders.append(order)
            print("Order added successfully!")

        else:
            print("Invalid quantity!")

    else:
        print("This product is not available in the menu!")


def show_orders():
    if len(orders) == 0:
        print("No orders have been registered yet.")

    else:
        print("\n========== Orders ==========")

        for order in orders:
            print(f"Product: {order['product']}")
            print(f"Price: {order['price']:,} Toman")
            print(f"Quantity: {order['quantity']}")
            print("----------------------------")