import tkinter as tk
from controllers.auth_controller import AuthController
from controllers.user_controller import UserController

class LoginView:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Keuangan - Login")
        self.auth = AuthController()

        tk.Label(root, text="Username").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(root, text="Password").grid(row=1, column=0, padx=5, pady=5)

        self.username_entry = tk.Entry(root)
        self.password_entry = tk.Entry(root, show="*")
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Button(root, text="Login", command=self.login).grid(row=2, column=0, pady=10)
        tk.Button(root, text="Register", command=self.register).grid(row=2, column=1, pady=10)

        self.message = tk.Label(root, text="")
        self.message.grid(row=3, columnspan=2)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        user = self.auth.login(username, password)
        if user:
            self.message.config(text="Login sukses!", fg="green")
            self.root.destroy()  # tutup login window
            import views.dashboard_view as dashboard
            dashboard.DashboardView(user)
        else:
            self.message.config(text="Username / password salah", fg="red")

    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        nama = username  # sementara pakai username sebagai nama
        msg = self.auth.registrasi(nama, username, password)
        self.message.config(text=msg)