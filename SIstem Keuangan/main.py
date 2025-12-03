from view.header_view import header
from view.menu_view import tampil_menu
from controller.transaksi_controller import TransaksiController

def main():
    header()
    controller = TransaksiController()

    while True:
        tampil_menu()
        pilih = input("Pilih menu: ")

        if pilih == "1":
            d = input("Deskripsi: ")
            j = int(input("Jumlah: "))
            t = input("Tanggal: ")
            controller.tambah_pemasukan(d, j, t)

        elif pilih == "2":
            d = input("Deskripsi: ")
            j = int(input("Jumlah: "))
            t = input("Tanggal: ")
            controller.tambah_pengeluaran(d, j, t)

        elif pilih == "3":
            controller.tampilkan_laporan()

        elif pilih == "4":
            id_tr = int(input("ID: "))
            t = input("Tanggal baru: ")
            d = input("Deskripsi baru: ")
            j = int(input("Jumlah baru: "))
            controller.edit(id_tr, t, d, j)

        elif pilih == "5":
            id_tr = int(input("ID: "))
            controller.hapus(id_tr)

        elif pilih == "6":
            print("Keluar...")
            break

if __name__ == "__main__":
    main()
