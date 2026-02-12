from database import get_connection

class ProductSystem:

    def list_products(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT product_id, name, price, stock FROM products")
        products = cur.fetchall()
        conn.close()
        return products

    def list_products_numbered(self):
        products = self.list_products()
        numbered = []
        for i, p in enumerate(products, start=1):
            # (number, product_id, name, price, stock)
            numbered.append((i, p[0], p[1], p[2], p[3]))
        return numbered

    def get_product(self, product_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT product_id, name, price, stock FROM products WHERE product_id=?", (product_id,))
        product = cur.fetchone()
        conn.close()
        return product

    def update_stock(self, product_id, qty):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE products SET stock = stock - ? WHERE product_id=?", (qty, product_id))
        conn.commit()
        conn.close()

    # Admin functions

    def add_product(self, product_id, name, price, stock):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT product_id FROM products WHERE product_id=?", (product_id,))
        if cur.fetchone():
            conn.close()
            return False, "Product ID already exists."

        cur.execute("INSERT INTO products VALUES (?, ?, ?, ?)",
                    (product_id, name, price, stock))
        conn.commit()
        conn.close()
        return True, "Product added successfully."

    def update_product(self, product_id, name=None, price=None, stock=None):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM products WHERE product_id=?", (product_id,))
        if not cur.fetchone():
            conn.close()
            return False, "Product not found."

        if name:
            cur.execute("UPDATE products SET name=? WHERE product_id=?", (name, product_id))
        if price is not None:
            cur.execute("UPDATE products SET price=? WHERE product_id=?", (price, product_id))
        if stock is not None:
            cur.execute("UPDATE products SET stock=? WHERE product_id=?", (stock, product_id))

        conn.commit()
        conn.close()
        return True, "Product updated successfully."

    def delete_product(self, product_id):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("DELETE FROM products WHERE product_id=?", (product_id,))
        conn.commit()
        conn.close()
        return True, "Product deleted."