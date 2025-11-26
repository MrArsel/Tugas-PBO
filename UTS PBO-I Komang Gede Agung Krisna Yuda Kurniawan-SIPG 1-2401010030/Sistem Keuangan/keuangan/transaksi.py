class Transaksi:
    def __init__(self, jumlah, deskripsi, tanggal):
        self._jumlah = jumlah
        self._deskripsi = deskripsi
        self._tanggal = tanggal

    def tampil_info(self):
        print(f"{self._tanggal} - {self._deskripsi}: Rp{self._jumlah}")

    def to_dict(self):
        return {
            "tanggal": self._tanggal,
            "deskripsi": self._deskripsi,
            "jumlah": self._jumlah,
            "tipe": "Umum"
        }
