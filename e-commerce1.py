# =======================================
#  E-Commerce Website Backend (OOP)
# =======================================

# -------------------------
# Product Class
# -------------------------
class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def update_stock(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
        else:
            raise ValueError("Not enough stock available!")


# -------------------------
# User Class
# -------------------------
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email


# -------------------------
# Cart Class
# -------------------------
class Cart:
    def __init__(self, user):
        self.user = user
        self.items = []

    def add_item(self, product, qty):
        if product.stock < qty:
            print("Not enough stock…")
            return

        self.items.append({"product": product, "qty": qty})
        print(f"Added {qty} x {product.name} to cart")

    def get_total(self):
        return sum(item["product"].price * item["qty"] for item in self.items)


# -------------------------
# Order Class
# -------------------------
class Order:
    def __init__(self, user, items, total_amount):
        self.user = user
        self.items = items
        self.total_amount = total_amount
        self.status = "Pending"

    def process_order(self):
        for item in self.items:
            item["product"].update_stock(item["qty"])
        self.status = "Confirmed"
        print("Order Confirmed!")


# -------------------------
# Payment Class
# -------------------------
class Payment:
    def __init__(self, order):
        self.order = order

    def make_payment(self, method):
        print(f"Payment successful using {method}")
        self.order.status = "Paid"


# -------------------------
# Main Flow Example
# -------------------------
if __name__ == "__main__":
    # Create user
    user1 = User(1, "Dhana", "dhana@example.com")

    # Create products
    p1 = Product(101, "Shoes", 1200, 10)
    p2 = Product(102, "T-shirt", 600, 20)

    # Cart
    cart = Cart(user1)
    cart.add_item(p1, 2)
    cart.add_item(p2, 1)

    print("Total Amount:", cart.get_total())

    # Create order
    order = Order(user1, cart.items, cart.get_total())
    order.process_order()

    # Payment
    payment = Payment(order)
    payment.make_payment("UPI")

    print("Order Status:", order.status)
