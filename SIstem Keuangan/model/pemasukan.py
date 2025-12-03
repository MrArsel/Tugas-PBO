from .transaksi import Transaksi

class Pemasukan(Transaksi):
    def to_dict(self):
        data = super().to_dict()
        data["tipe"] = "Pemasukan"
        return data
