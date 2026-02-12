import datetime
from database import get_connection

class OrderSystem:

    def checkout(self, username, cart_system, product_system):
        items = cart_system.get_cart_items_for_checkout(username)

        if not items:
            return False, "Cart is empty."

        # Validate stock
        for pid, qty, price, stock in items:
            if qty > stock:
                return False, f"Not enough stock for product {pid}."

        # Create order
        order_id = "O" + datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        total = sum(qty * price for pid, qty, price, stock in items)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("INSERT INTO orders VALUES (?, ?, ?, ?)", (order_id, username, total, timestamp))

        # Insert order items + update stock
        for pid, qty, price, stock in items:
            cur.execute("INSERT INTO order_items VALUES (?, ?, ?, ?)", (order_id, pid, qty, price))
            cur.execute("UPDATE products SET stock = stock - ? WHERE product_id=?", (qty, pid))

        # Clear cart
        cur.execute("DELETE FROM carts WHERE username=?", (username,))

        conn.commit()
        conn.close()
        return True, f"Order {order_id} placed successfully. Total: {total:.2f}"

    def view_orders(self, username):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT order_id, total, timestamp FROM orders WHERE username=?", (username,))
        orders = cur.fetchall()
        conn.close()
        return orders