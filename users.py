from database import get_connection

class UserSystem:

    def register(self, username, password):
        if len(password) < 6:
            return False, "Password must be at least 6 characters."

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT username FROM users WHERE username=?", (username,))
        if cur.fetchone():
            conn.close()
            return False, "Username already exists."

        cur.execute("INSERT INTO users VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return True, "Registration successful."

    def login(self, username, password):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()

        return user is not None

    def is_admin(self, username):
        return username == "admin"