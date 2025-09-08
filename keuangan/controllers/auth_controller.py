from models.connection import ConnectUser
from models.user_model import User
import hashlib

class AuthController:
    def __init__(self):
        self.connect = ConnectUser()

    def login(self, username, password):
        pass_hash = hashlib.sha256(password.encode()).hexdigest()
        akun = self.connect.get_user(username, pass_hash)
        if akun:
            return User(akun[0], akun[1], akun[2], username)
        return None

    def registrasi(self, nama, username, password):
        pass_hash = hashlib.sha256(password.encode()).hexdigest()
        try:
            self.connect.add_user(nama, username, pass_hash)
            return "registrasi berhasil"
        except Exception:
            return "username sudah dipakai"