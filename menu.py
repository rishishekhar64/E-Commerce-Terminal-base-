from database import initialize_database
from users import UserSystem
from product import ProductSystem
from cart import CartSystem
from order import OrderSystem

initialize_database()

users = UserSystem()
products = ProductSystem()
cart = CartSystem()
orders = OrderSystem()

def welcome_menu():
    while True:
        print("\n=== MINI AMAZON ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            ok, msg = users.register(username, password)
            print(msg)

        elif choice == "2":
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            if users.login(username, password):
                if users.is_admin(username):
                    admin_menu(username)
                else:
                    store_menu(username)
            else:
                print("Invalid username or password.")

        elif choice == "3":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")

def store_menu(username):
    while True:
        print(f"\n=== STORE MENU ({username}) ===")
        print("1. Browse products")
        print("2. View cart")
        print("3. Add to cart")
        print("4. Remove from cart")
        print("5. Checkout")
        print("6. View order history")
        print("7. Logout")

        choice = input("Choose: ").strip()

        # -------------------------
        # 1. BROWSE PRODUCTS
        # -------------------------
        if choice == "1":
            prods = products.list_products_numbered()
            if not prods:
                print("No products available.")
            else:
                print("\n=== PRODUCT LIST ===")
                for num, pid, name, price, stock in prods:
                    print(f"{num}. {name} | {price} | Stock: {stock}")

        # -------------------------
        # 2. VIEW CART
        # -------------------------
        elif choice == "2":
            items = cart.view_cart(username)
            if not items:
                print("Cart is empty.")
            else:
                total = 0
                print("\n=== YOUR CART ===")
                for name, qty, price, subtotal in items:
                    print(f"{name} | Qty: {qty} | Price: {price} | Subtotal: {subtotal}")
                    total += subtotal
                print(f"Total cart value: {total:.2f}")

        # -------------------------
        # 3. ADD TO CART (FIXED)
        # -------------------------
        elif choice == "3":
            print("\n=== ADD TO CART ===")

            prods = products.list_products_numbered()
            if not prods:
                print("No products available.")
                continue

            for num, pid, name, price, stock in prods:
                print(f"{num}. {name} | {price} | Stock: {stock}")

            selection = input("Enter product number: ").strip()

            if not selection.isdigit():
                print("Invalid selection.")
                continue

            selection = int(selection)

            if selection < 1 or selection > len(prods):
                print("Invalid product number.")
                continue

            product_id = prods[selection - 1][1]

            qty_str = input("Quantity: ").strip()
            if not qty_str.isdigit():
                print("Quantity must be a number.")
                continue

            qty = int(qty_str)
            ok, msg = cart.add_to_cart(username, product_id, qty)
            print(msg)

        # -------------------------
        # 4. REMOVE FROM CART (FIXED)
        # -------------------------
        elif choice == "4":
            print("\n=== REMOVE FROM CART ===")

            numbered_items = cart.list_cart_items_numbered(username)
            if not numbered_items:
                print("Cart is empty.")
                continue

            for num, pid, name, qty, price, subtotal in numbered_items:
                print(f"{num}. {name} | Qty: {qty} | Price: {price}")

            selection = input("Enter item number to remove: ").strip()

            if not selection.isdigit():
                print("Invalid selection.")
                continue

            selection = int(selection)

            if selection < 1 or selection > len(numbered_items):
                print("Invalid item number.")
                continue

            product_id = numbered_items[selection - 1][1]

            qty_str = input("Quantity to remove (blank = remove all): ").strip()
            qty = int(qty_str) if qty_str.isdigit() else None

            ok, msg = cart.remove_from_cart(username, product_id, qty)
            print(msg)

        # -------------------------
        # 5. CHECKOUT
        # -------------------------
        elif choice == "5":
            ok, msg = orders.checkout(username, cart, products)
            print(msg)

        # -------------------------
        # 6. ORDER HISTORY
        # -------------------------
        elif choice == "6":
            user_orders = orders.view_orders(username)
            if not user_orders:
                print("No orders yet.")
            else:
                print("\n=== ORDER HISTORY ===")
                for oid, total, ts in user_orders:
                    print(f"Order {oid} | Total: {total:.2f} | Date: {ts}")

        # -------------------------
        # 7. LOGOUT
        # -------------------------
        elif choice == "7":
            print("Logging out.")
            break

        else:
            print("Invalid choice. Try again.")

def admin_menu(username):
    while True:
        print(f"\n=== ADMIN MENU ({username}) ===")
        print("1. Add product")
        print("2. Update product")
        print("3. Delete product")
        print("4. View all products")
        print("5. Logout")

        choice = input("Choose: ").strip()

        if choice == "1":
            pid = input("Product ID: ").strip()
            name = input("Name: ").strip()
            try:
                price = float(input("Price: ").strip())
                stock = int(input("Stock: ").strip())
            except ValueError:
                print("Invalid price or stock.")
                continue
            ok, msg = products.add_product(pid, name, price, stock)
            print(msg)

        elif choice == "2":
            pid = input("Product ID to update: ").strip()
            print("Leave blank to skip a field.")
            name = input("New name: ").strip()
            price_str = input("New price: ").strip()
            stock_str = input("New stock: ").strip()

            name_val = name if name else None
            price_val = float(price_str) if price_str else None
            stock_val = int(stock_str) if stock_str else None

            ok, msg = products.update_product(pid, name_val, price_val, stock_val)
            print(msg)

        elif choice == "3":
            pid = input("Product ID to delete: ").strip()
            ok, msg = products.delete_product(pid)
            print(msg)

        elif choice == "4":
            prods = products.list_products()
            if not prods:
                print("No products available.")
            else:
                print("\n=== PRODUCT LIST ===")
                for pid, name, price, stock in prods:
                    print(f"{pid} | {name} | {price} | Stock: {stock}")

        elif choice == "5":
            print("Logging out of admin.")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    welcome_menu()