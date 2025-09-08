import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "data_keuangan.db")

class Connection:
    def __init__(self):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS user (
                id_user INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                saldo REAL DEFAULT 0,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )''')

            cursor.execute('''CREATE TABLE IF NOT EXISTS transaksi (
                id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
                id_user INTEGER,
                jenis TEXT CHECK(jenis IN ('pemasukan','pengeluaran')),
                jumlah REAL,
                tanggal TEXT,
                keterangan TEXT,
                FOREIGN KEY (id_user) REFERENCES user(id_user) ON DELETE CASCADE
            )''')
            conn.commit()

class ConnectUser(Connection):
    def add_user(self, nama, username, password):
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                '''INSERT INTO user (nama, username, password) VALUES (?, ?, ?)''',
                (nama, username, password)
            )
            conn.commit()

    def get_user(self, username, password):
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                '''SELECT id_user, nama, saldo FROM user WHERE username = ? AND password = ?''',
                (username, password)
            )
            return cursor.fetchone()

    def get_saldo(self, id_user):
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT saldo FROM user WHERE id_user=?", (id_user,))
            result = cursor.fetchone()
            return result[0] if result else 0