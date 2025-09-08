import tkinter as tk
from controllers.transaksi_controller import TransaksiController
from models.connection import ConnectUser

class DashboardView:
    def __init__(self, user):
        self.user = user
        self.transaksi_controller = TransaksiController(user)
        self.conn_user = ConnectUser()

        self.root = tk.Tk()
        self.root.title(f"Dashboard - {self.user.nama}")

        tk.Label(self.root, text=f"Selamat datang, {self.user.nama}").pack(pady=10)
        self.saldo_label = tk.Label(self.root, text=f"Saldo: {self.conn_user.get_saldo(self.user.id_user)}")
        self.saldo_label.pack(pady=5)

        tk.Button(self.root, text="Tambah Transaksi", command=self.tambah_transaksi).pack(pady=5)
        tk.Button(self.root, text="Lihat Riwayat", command=self.riwayat).pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.logout).pack(pady=5)

        self.output = tk.Text(self.root, width=50, height=10)
        self.output.pack(pady=10)

        self.root.mainloop()

    def tambah_transaksi(self):
        win = tk.Toplevel(self.root)
        win.title("Tambah Transaksi")

        tk.Label(win, text="Jenis (pemasukan/pengeluaran)").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(win, text="Jumlah").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(win, text="Keterangan").grid(row=2, column=0, padx=5, pady=5)

        jenis_entry = tk.Entry(win)
        jumlah_entry = tk.Entry(win)
        ket_entry = tk.Entry(win)

        jenis_entry.grid(row=0, column=1, padx=5, pady=5)
        jumlah_entry.grid(row=1, column=1, padx=5, pady=5)
        ket_entry.grid(row=2, column=1, padx=5, pady=5)

        def submit():
            jenis = jenis_entry.get()
            try:
                jumlah = int(jumlah_entry.get())
            except ValueError:
                self.output.insert(tk.END, "Jumlah harus angka\n")
                return
            ket = ket_entry.get()
            self.transaksi_controller.transaksi_model.add_transaksi(
                self.user.id_user, jenis, jumlah,
                "2025-08-26", ket
            )
            self.output.insert(tk.END, "Transaksi berhasil ditambahkan\n")
            self.saldo_label.config(text=f"Saldo: {self.conn_user.get_saldo(self.user.id_user)}")
            win.destroy()

        tk.Button(win, text="Simpan", command=submit).grid(row=3, columnspan=2, pady=10)

    def riwayat(self):
        self.output.delete("1.0", tk.END)
        transaksi_list = self.transaksi_controller.transaksi_model.view_transaksi(self.user.id_user)
        for t in transaksi_list:
            self.output.insert(tk.END, f"{t[3]} | {t[2]} | {t[4]} | {t[5]}\n")

    def logout(self):
        self.root.destroy()
        import views.login_view as login
        root = tk.Tk()
        login.LoginView(root)
        root.mainloop()