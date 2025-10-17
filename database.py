# database.py
import mysql.connector
from datetime import datetime
from config import DB_CONFIG

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)
        self.cursor = self.conn.cursor()
        self.setup_tables()

    def setup_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50),
                password VARCHAR(50),
                role VARCHAR(20) DEFAULT 'user'
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS medicines (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                category VARCHAR(50),
                price DECIMAL(10,2),
                stock INT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS purchases (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                medicine_id INT,
                quantity INT,
                date DATETIME,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (medicine_id) REFERENCES medicines(id)
            )
        """)

        # Create default admin if missing
        self.cursor.execute("SELECT * FROM users WHERE role='admin'")
        if not self.cursor.fetchone():
            self.cursor.execute(
                "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
                ("admin", "admin123", "admin")
            )
            self.conn.commit()

        self.conn.commit()

    def fetch_user(self, username, password):
        self.cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        return self.cursor.fetchone()

    def add_user(self, username, password):
        self.cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (%s, %s, 'user')",
            (username, password)
        )
        self.conn.commit()

    def add_medicine(self, name, category, price, stock):
        self.cursor.execute(
            "INSERT INTO medicines (name, category, price, stock) VALUES (%s, %s, %s, %s)",
            (name, category, price, stock)
        )
        self.conn.commit()

    def delete_medicine(self, med_id):
        self.cursor.execute("DELETE FROM medicines WHERE id=%s", (med_id,))
        self.conn.commit()

    def fetch_medicines(self, search="", category_filter="All"):
        query = "SELECT * FROM medicines WHERE name LIKE %s"
        params = [f"%{search}%"]
        if category_filter != "All":
            query += " AND category = %s"
            params.append(category_filter)
        self.cursor.execute(query, tuple(params))
        return self.cursor.fetchall()

    def update_stock(self, med_id, qty):
        self.cursor.execute("UPDATE medicines SET stock = stock - %s WHERE id=%s", (qty, med_id))
        self.conn.commit()

    def add_purchase(self, user_id, medicine_id, qty):
        now = datetime.now()
        self.cursor.execute(
            "INSERT INTO purchases (user_id, medicine_id, quantity, date) VALUES (%s, %s, %s, %s)",
            (user_id, medicine_id, qty, now)
        )
        self.conn.commit()

    def fetch_purchase_history(self):
        query = """
        SELECT p.id, u.username, m.name, p.quantity, p.date
        FROM purchases p
        JOIN users u ON p.user_id = u.id
        JOIN medicines m ON p.medicine_id = m.id
        ORDER BY p.date DESC
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()
