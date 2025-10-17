# system.py
import tkinter as tk
from tkinter import ttk, messagebox
from database import Database

class MedicineSystem:
    def __init__(self, user):
        self.user = user
        self.db = Database()
        self.root = tk.Tk()
        self.root.title("Medicine Monitoring System")
        self.root.geometry("1000x700")
        self.root.config(bg="black")
        self.cart = []
        self.show_dashboard()

    def show_dashboard(self):
        role = self.user[3]
        if role == "admin":
            self.admin_dashboard()
        else:
            self.user_dashboard()

    # (Move admin_dashboard() and user_dashboard() here from your original code)

    def run(self):
        self.root.mainloop()
