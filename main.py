# main.py
import tkinter as tk
from database import Database
from login import AuthScreens

def main():
    root = tk.Tk()
    root.title("Medicine Monitoring System")
    root.geometry("600x400")
    root.config(bg="black")

    db = Database()
    auth = AuthScreens(root, db)
    auth.show_login()

    root.mainloop()

if __name__ == "__main__":
    main()
