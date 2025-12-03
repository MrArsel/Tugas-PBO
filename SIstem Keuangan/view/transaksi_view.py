from rich.console import Console
from rich.table import Table

console = Console()

class TransaksiView:

    def laporan(self, data):
        table = Table(title="Laporan Keuangan")
        table.add_column("ID")
        table.add_column("Tanggal")
        table.add_column("Deskripsi")
        table.add_column("Jumlah")
        table.add_column("Tipe")

        for row in data:
            table.add_row(str(row[0]), row[1], row[2], str(row[3]), row[4])

        console.print(table)

    def notif_berhasil(self, tipe):
        console.print(f"[bold green]{tipe} berhasil ditambahkan![/bold green]")

    def notif_edit(self):
        console.print("[bold green]Transaksi berhasil diedit![/bold green]")

    def notif_hapus(self):
        console.print("[bold red]Transaksi berhasil dihapus![/bold red]")
