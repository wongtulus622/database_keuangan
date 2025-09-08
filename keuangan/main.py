import tkinter as tk
from views.login_view import LoginView
from models.connection import Connection

def main():
    # pastikan database & tabel sudah dibuat
    Connection()

    root = tk.Tk()
    LoginView(root)
    root.mainloop()

if __name__ == "__main__":
    main()