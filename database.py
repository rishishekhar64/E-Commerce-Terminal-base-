import sqlite3

DB_NAME = "ecommerce.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_database():
    conn = get_connection()
    cur = conn.cursor()

    # Users
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)

    # Products
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    """)

    # Cart
    cur.execute("""
        CREATE TABLE IF NOT EXISTS carts (
            username TEXT,
            product_id TEXT,
            qty INTEGER,
            PRIMARY KEY (username, product_id)
        )
    """)

    # Orders
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            username TEXT,
            total REAL,
            timestamp TEXT
        )
    """)

    # Order items
    cur.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            order_id TEXT,
            product_id TEXT,
            qty INTEGER,
            unit_price REAL
        )
    """)

    conn.commit()

    # Seed admin user
    cur.execute("SELECT username FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute("INSERT INTO users VALUES (?, ?)", ("admin", "admin123"))

    # Seed products if empty
    cur.execute("SELECT COUNT(*) FROM products")
    count = cur.fetchone()[0]
    if count == 0:
        sample_products = [
            ("P1001", "USB-C Cable", 9.99, 30),
            ("P1002", "Wireless Mouse", 19.99, 15),
            ("P1003", "Mechanical Keyboard", 49.99, 10),
            ("P1004", "Laptop Stand", 29.99, 20),
            ("P1005", "HDMI Cable", 7.99, 50),
        ]
        cur.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", sample_products)

    conn.commit()
    conn.close()