from controllers.transaksi_controller import TransaksiController
from models.connection import ConnectUser
from views.dashboard_view import DashboardView

class UserController:
    def __init__(self, user):
        self.user = user
        self.connect_user = ConnectUser()
        self.transaksi_controller = TransaksiController(user)

    def open_dashboard(self):
        """Buka GUI dashboard untuk user"""
        DashboardView(self.user)