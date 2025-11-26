from .transaksi import Transaksi

class Pemasukan(Transaksi):
    def tampil_info(self):
        print(f"[Pemasukan] {self._tanggal} - {self._deskripsi}: +Rp{self._jumlah}")

    def to_dict(self):
        data = super().to_dict()
        data["tipe"] = "Pemasukan"
        return data
