from .transaksi import Transaksi

class Pengeluaran(Transaksi):
    def tampil_info(self):
        print(f"[Pengeluaran] {self._tanggal} - {self._deskripsi}: -Rp{self._jumlah}")

    def to_dict(self):
        data = super().to_dict()
        data["tipe"] = "Pengeluaran"
        return data
