from models.transaksi_model import TransaksiModel
from models.connection import ConnectUser
import datetime

class TransaksiController:
    def __init__(self, user):
        self.user = user
        self.transaksi_model = TransaksiModel()
        self.connect_user = ConnectUser()

    def tambah_transaksi(self):
        try:
            jenis = input("[pemasukan/pengeluaran] : ")
            if jenis not in ["pemasukan", "pengeluaran"]:
                raise ValueError("jenis salah")
            jumlah = int(input("jumlah : "))
            if jumlah <= 0:
                raise ValueError("jumlah harus positif")
            if jenis == "pengeluaran" and self.connect_user.get_saldo(self.user.id_user) < jumlah:
                print("saldo tidak cukup")
                return
            keterangan = input("ket : ")
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.transaksi_model.add_transaksi(self.user.id_user, jenis, jumlah, now, keterangan)
            print("transaksi berhasil ditambahkan")
        except ValueError as er:
            print(er)
        except Exception:
            print("format salah!!!")

    def riwayat_transaksi(self):
        list_transaksi = self.transaksi_model.view_transaksi(self.user.id_user)
        if list_transaksi:
            print("\nriwayat transaksi :")
            for index, i in enumerate(list_transaksi):
                print(index+1, ".", i[2], i[3], i[4], i[5])
        else:
            print("tidak ada riwayat transaksi")