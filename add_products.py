from database import get_connection

products = [
    ("P1001", "USB-C Cable", 9.99, 30),
    ("P1002", "Wireless Mouse", 19.99, 15),
    ("P1003", "Keyboard", 29.99, 20),
    ("P1004", "Laptop Stand", 39.99, 10),
    ("P1005", "HDMI Cable", 7.99, 50)
]

conn = get_connection()
cur = conn.cursor()

for p in products:
    cur.execute("INSERT INTO products VALUES (?, ?, ?, ?)", p)

conn.commit()
conn.close()

print("Products added successfully!")