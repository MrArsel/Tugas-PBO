from .transaksi import Transaksi

class Pengeluaran(Transaksi):
    def to_dict(self):
        data = super().to_dict()
        data["tipe"] = "Pengeluaran"
        return data
