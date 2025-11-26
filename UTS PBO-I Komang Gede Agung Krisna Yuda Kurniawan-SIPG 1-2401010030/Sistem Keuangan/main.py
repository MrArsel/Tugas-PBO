from keuangan.pemasukan import Pemasukan
from keuangan.pengeluaran import Pengeluaran
from keuangan.pengelola import PengelolaKeuangan
from keuangan.pengguna import Pengguna
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.align import Align

console = Console()

def header():
    """Menampilkan judul sistem di bagian atas"""
    header_text = Align.center(
        "[bold bright_white]💰 SISTEM MANAJEMEN KEUANGAN 💰[/bold bright_white]"
    )
    console.print(
        Panel(
            header_text,
            border_style="bright_blue",
            padding=(1, 4),
            style="on dark_blue",
            expand=False
        ),
        justify="center"
    )

def menu():
    """Menampilkan menu utama sistem"""
    table = Table(show_header=False, box=None, pad_edge=False)

    table.add_row("[bold white]1.[/bold white]", "[bold bright_green]➕ Tambah Pemasukan[/bold bright_green]")
    table.add_row("[bold white]2.[/bold white]", "[bold yellow]➖ Tambah Pengeluaran[/bold yellow]")
    table.add_row("[bold white]3.[/bold white]", "[bold cyan]📊 Lihat Laporan Keuangan[/bold cyan]")
    table.add_row("[bold white]4.[/bold white]", "[bold blue]✏  Edit Transaksi[/bold blue]")
    table.add_row("[bold white]5.[/bold white]", "[bold red]🗑  Hapus Transaksi[/bold red]")
    table.add_row("[bold white]6.[/bold white]", "[bold red]🚪 Keluar[/bold red]")


    panel = Panel(
        Align.center(table),
        title="[bold bright_white]Menu Utama[/bold bright_white]",
        border_style="bright_cyan",
        padding=(1, 6),
        expand=False
    )
    console.print(Align.center(panel))

def main():
    """Program utama"""
    header()
    console.print("[bold cyan]Selamat datang di Sistem Manajemen Keuangan![/bold cyan]\n")

    nama = input("👤 Masukkan nama Anda: ")
    peran = input("🧩 Masukkan peran (Admin/User): ")

    user = Pengguna(nama, peran)
    user.info_pengguna()

    kelola = PengelolaKeuangan()

    while True:
        console.print()
        menu()
        pilihan = input("\n[?] Pilih menu (1-6): ")

        if pilihan == "1":
            console.print("\n[bold bright_green]➕ Tambah Data Pemasukan[/bold bright_green]")
            deskripsi = input("Deskripsi pemasukan: ")
            jumlah = int(input("Jumlah pemasukan: "))
            tanggal = input("Tanggal (YYYY-MM-DD): ")
            kelola.tambah_transaksi(Pemasukan(jumlah, deskripsi, tanggal))
            console.print("[bold green]✅ Data pemasukan berhasil ditambahkan![/bold green]\n")

        elif pilihan == "2":
            console.print("\n[bold yellow]➖ Tambah Data Pengeluaran[/bold yellow]")
            deskripsi = input("Deskripsi pengeluaran: ")
            jumlah = int(input("Jumlah pengeluaran: "))
            tanggal = input("Tanggal (YYYY-MM-DD): ")
            kelola.tambah_transaksi(Pengeluaran(jumlah, deskripsi, tanggal))
            console.print("[bold green]✅ Data pengeluaran berhasil ditambahkan![/bold green]\n")

        elif pilihan == "3":
            console.print("[bold cyan]📄 Menampilkan laporan keuangan...[/bold cyan]\n")
            kelola.tampil_laporan()
            
        elif pilihan == "4":
            console.print("[bold blue]✏ Edit Transaksi[/bold blue]")
            id_tr = int(input("ID transaksi yang ingin diedit: "))
            tanggal = input("Tanggal baru: ")
            deskripsi = input("Deskripsi baru: ")
            jumlah = int(input("Jumlah baru: "))
            kelola.edit_transaksi(id_tr, tanggal, deskripsi, jumlah)

        elif pilihan == "5":
            console.print("[bold red]🗑 Hapus Transaksi[/bold red]")
            id_tr = int(input("ID transaksi yang ingin dihapus: "))
            kelola.hapus_transaksi(id_tr)

        elif pilihan == "6":
            console.print()
            console.print(
                Panel(
                    Align.center("[bold red]👋 Terima kasih telah menggunakan sistem keuangan![/bold red]"),
                    border_style="bright_red",
                    padding=(1, 4),
                    expand=False
                ),
                justify="center"
            )
            break

        else:
            console.print("[bold red]❌ Pilihan tidak valid! Silakan coba lagi.[/bold red]\n")

if __name__ == "__main__":
    main()
