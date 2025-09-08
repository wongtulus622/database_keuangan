from models.connection import DB_PATH
import sqlite3

class TransaksiModel:
    def add_transaksi(self, id_user, jenis, jumlah, tanggal, keterangan):
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                '''INSERT INTO transaksi (id_user, jenis, jumlah, tanggal, keterangan) 
                   VALUES (?, ?, ?, ?, ?)''',
                (id_user, jenis, jumlah, tanggal, keterangan)
            )
            if jenis == "pemasukan":
                cursor.execute(
                    '''UPDATE user SET saldo = saldo + ? WHERE id_user = ?''',
                    (jumlah, id_user)
                )
            elif jenis == "pengeluaran":
                cursor.execute(
                    '''UPDATE user SET saldo = saldo - ? WHERE id_user = ?''',
                    (jumlah, id_user)
                )
            conn.commit()

    def view_transaksi(self, id_user):
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('''SELECT * FROM transaksi WHERE id_user = ?''', (id_user,))
            return cursor.fetchall()