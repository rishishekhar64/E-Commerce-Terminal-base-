from database import get_connection

class CartSystem:

    def add_to_cart(self, username, product_id, qty):
        if qty <= 0:
            return False, "Quantity must be greater than zero."

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT stock FROM products WHERE product_id=?", (product_id,))
        row = cur.fetchone()
        if not row:
            conn.close()
            return False, "Product not found."
        stock = row[0]

        cur.execute("SELECT qty FROM carts WHERE username=? AND product_id=?", (username, product_id))
        existing = cur.fetchone()
        current_qty = existing[0] if existing else 0

        if qty + current_qty > stock:
            conn.close()
            return False, "Not enough stock."

        if existing:
            cur.execute("UPDATE carts SET qty=? WHERE username=? AND product_id=?",
                        (current_qty + qty, username, product_id))
        else:
            cur.execute("INSERT INTO carts VALUES (?, ?, ?)", (username, product_id, qty))

        conn.commit()
        conn.close()
        return True, "Added to cart."

    def remove_from_cart(self, username, product_id, qty=None):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT qty FROM carts WHERE username=? AND product_id=?", (username, product_id))
        row = cur.fetchone()
        if not row:
            conn.close()
            return False, "Item not in cart."

        current_qty = row[0]

        if qty is None or qty >= current_qty:
            cur.execute("DELETE FROM carts WHERE username=? AND product_id=?", (username, product_id))
        else:
            cur.execute("UPDATE carts SET qty=? WHERE username=? AND product_id=?",
                        (current_qty - qty, username, product_id))

        conn.commit()
        conn.close()
        return True, "Cart updated."

    def view_cart(self, username):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT p.name, c.qty, p.price, (c.qty * p.price)
            FROM carts c
            JOIN products p ON c.product_id = p.product_id
            WHERE c.username=?
        """, (username,))
        items = cur.fetchall()
        conn.close()
        return items

    def list_cart_items_numbered(self, username):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT c.product_id, p.name, c.qty, p.price, (c.qty * p.price)
            FROM carts c
            JOIN products p ON c.product_id = p.product_id
            WHERE c.username=?
        """, (username,))
        rows = cur.fetchall()
        conn.close()

        numbered = []
        for i, row in enumerate(rows, start=1):
            numbered.append((i, row[0], row[1], row[2], row[3], row[4]))
        return numbered

    def get_cart_items_for_checkout(self, username):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT c.product_id, c.qty, p.price, p.stock
            FROM carts c
            JOIN products p ON c.product_id = p.product_id
            WHERE c.username=?
        """, (username,))
        items = cur.fetchall()
        conn.close()
        return items

    def clear_cart(self, username):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM carts WHERE username=?", (username,))
        conn.commit()
        conn.close()