from service.pengelola_service import PengelolaService
from view.transaksi_view import TransaksiView
from model.pemasukan import Pemasukan
from model.pengeluaran import Pengeluaran

class TransaksiController:

    def __init__(self):
        self.service = PengelolaService()
        self.view = TransaksiView()

    def tambah_pemasukan(self, deskripsi, jumlah, tanggal):
        self.service.tambah(Pemasukan(jumlah, deskripsi, tanggal))
        self.view.notif_berhasil("Pemasukan")

    def tambah_pengeluaran(self, deskripsi, jumlah, tanggal):
        self.service.tambah(Pengeluaran(jumlah, deskripsi, tanggal))
        self.view.notif_berhasil("Pengeluaran")

    def tampilkan_laporan(self):
        data = self.service.semua()
        self.view.laporan(data)

    def edit(self, id_tr, tanggal, deskripsi, jumlah):
        self.service.edit(id_tr, tanggal, deskripsi, jumlah)
        self.view.notif_edit()

    def hapus(self, id_tr):
        self.service.hapus(id_tr)
        self.view.notif_hapus()
