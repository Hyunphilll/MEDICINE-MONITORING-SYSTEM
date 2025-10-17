# login.py
import tkinter as tk
from tkinter import messagebox
from system import MedicineSystem

class AuthScreens:
    def __init__(self, root, db):
        self.root = root
        self.db = db

    def show_login(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="💊 Medicine Monitoring System",
                 font=("Arial", 20, "bold"), fg="white", bg="black").pack(pady=20)

        tk.Label(self.root, text="👤 Username", font=("Arial", 12), bg="black", fg="white").pack()
        username = tk.Entry(self.root, font=("Arial", 12))
        username.pack(pady=5)

        tk.Label(self.root, text="🔒 Password", font=("Arial", 12), bg="black", fg="white").pack()
        password = tk.Entry(self.root, font=("Arial", 12), show="*")
        password.pack(pady=5)

        def attempt_login():
            user = self.db.fetch_user(username.get(), password.get())
            if not user:
                messagebox.showerror("Error", "Invalid username or password")
                return
            self.root.destroy()
            app = MedicineSystem(user)
            app.run()

        tk.Button(self.root, text="Login", command=attempt_login,
                  font=("Arial", 12, "bold"), bg="#007bff", fg="black").pack(pady=10)
        tk.Button(self.root, text="Sign Up", command=lambda: self.show_signup(),
                  font=("Arial", 12), bg="gray", fg="black").pack(pady=5)

    def show_signup(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="📝 Create Account",
                 font=("Arial", 18, "bold"), fg="white", bg="black").pack(pady=20)

        username = tk.Entry(self.root, font=("Arial", 12))
        username.pack(pady=5)
        password = tk.Entry(self.root, font=("Arial", 12), show="*")
        password.pack(pady=5)

        def register_user():
            if not username.get() or not password.get():
                messagebox.showwarning("Warning", "Please fill all fields")
                return
            try:
                self.db.add_user(username.get(), password.get())
                messagebox.showinfo("Success", "Account created successfully!")
                self.show_login()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(self.root, text="Register", command=register_user,
                  bg="green", fg="white").pack(pady=10)
        tk.Button(self.root, text="Back to Login", command=self.show_login,
                  bg="gray", fg="white").pack(pady=5)
