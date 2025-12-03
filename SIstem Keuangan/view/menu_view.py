from rich.console import Console
from rich.table import Table

console = Console()

def tampil_menu():
    table = Table(show_header=False)
    table.add_row("1", "Tambah Pemasukan")
    table.add_row("2", "Tambah Pengeluaran")
    table.add_row("3", "Lihat Laporan")
    table.add_row("4", "Edit Transaksi")
    table.add_row("5", "Hapus Transaksi")
    table.add_row("6", "Keluar")
    console.print(table)
