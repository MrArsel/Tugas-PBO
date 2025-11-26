import csv
import os
import sqlite3
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from .pemasukan import Pemasukan
from .pengeluaran import Pengeluaran

console = Console()

class PengelolaKeuangan:
    def __init__(self, nama_file="data_keuangan.csv", db_name="keuangan.db"):
        self._daftar_transaksi = []
        self._saldo = 0
        self._file = nama_file

        # Inisialisasi database
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._buat_tabel_db()

        # Load awal dari DB ke list + CSV
        self._refresh_dari_db()

    # ==================================================
    #  Buat tabel DB
    # ==================================================
    def _buat_tabel_db(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transaksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tanggal TEXT NOT NULL,
                deskripsi TEXT NOT NULL,
                jumlah REAL NOT NULL,
                tipe TEXT NOT NULL
            )
        """)
        self.conn.commit()

    # ==================================================
    #  Tambah transaksi
    # ==================================================
    def tambah_transaksi(self, transaksi):
        data = transaksi.to_dict()

        # Masukkan ke DB
        self.cursor.execute("""
            INSERT INTO transaksi (tanggal, deskripsi, jumlah, tipe)
            VALUES (:tanggal, :deskripsi, :jumlah, :tipe)
        """, data)
        self.conn.commit()

        # Refresh list + CSV
        self._refresh_dari_db()

        if data["tipe"] == "Pemasukan":
            console.print("[bold bright_green]✔ Pemasukan berhasil ditambahkan![/bold bright_green]")
        else:
            console.print("[bold yellow]✔ Pengeluaran berhasil ditambahkan![/bold yellow]")

    # ==================================================
    #  Edit transaksi
    # ==================================================
    def edit_transaksi(self, id_transaksi, tanggal, deskripsi, jumlah):
        self.cursor.execute("SELECT id FROM transaksi WHERE id=?", (id_transaksi,))
        if not self.cursor.fetchone():
            console.print("[bold red]❌ ID transaksi tidak ditemukan![/bold red]")
            return

        self.cursor.execute("""
            UPDATE transaksi
            SET tanggal=?, deskripsi=?, jumlah=?
            WHERE id=?
        """, (tanggal, deskripsi, jumlah, id_transaksi))
        self.conn.commit()

        self._refresh_dari_db()
        console.print("[bold green]✔ Transaksi berhasil diperbarui![/bold green]")

    # ==================================================
    #  Hapus transaksi
    # ==================================================
    def hapus_transaksi(self, id_transaksi):
        self.cursor.execute("DELETE FROM transaksi WHERE id=?", (id_transaksi,))
        self.conn.commit()

        self._refresh_dari_db()
        console.print("[bold red]🗑 Transaksi berhasil dihapus![/bold red]")

    # ==================================================
    #  Refresh (sinkron dari DB → list → CSV)
    # ==================================================
    def _refresh_dari_db(self):
        self._daftar_transaksi = []
        self._saldo = 0

        self.cursor.execute("SELECT tanggal, deskripsi, jumlah, tipe FROM transaksi")
        rows = self.cursor.fetchall()

        for tanggal, deskripsi, jumlah, tipe in rows:
            if tipe == "Pemasukan":
                tr = Pemasukan(jumlah, deskripsi, tanggal)
                self._saldo += jumlah
            else:
                tr = Pengeluaran(jumlah, deskripsi, tanggal)
                self._saldo -= jumlah
            
            self._daftar_transaksi.append(tr)

        # Simpan ulang CSV
        self._simpan_data_csv_semua()
        self._simpan_laporan_txt()

    # ==================================================
    #  Tampilkan laporan
    # ==================================================
    def tampil_laporan(self):
        if not self._daftar_transaksi:
            console.print("[bold red]❌ Tidak ada data transaksi.[/bold red]")
            return

        # Ambil ID dari DB
        self.cursor.execute("SELECT * FROM transaksi")
        rows_db = self.cursor.fetchall()

        table = Table(title="📄 LAPORAN KEUANGAN", expand=True)
        table.add_column("ID", justify="center")
        table.add_column("Tanggal")
        table.add_column("Deskripsi")
        table.add_column("Jumlah", justify="right")
        table.add_column("Tipe", justify="center")

        for row in rows_db:
            id_tr, tanggal, deskripsi, jumlah, tipe = row
            warna = "bright_green" if tipe == "Pemasukan" else "bright_yellow"
            table.add_row(
                str(id_tr),
                tanggal,
                deskripsi,
                f"[{warna}]Rp{jumlah}[/{warna}]",
                tipe
            )

        saldo_style = "bold green" if self._saldo >= 0 else "bold red"
        saldo_text = Text(f"Saldo Akhir: Rp{self._saldo}", style=saldo_style)

        console.print(Panel(table, border_style="bright_cyan"))
        console.print(Align.center(saldo_text))

    # ==================================================
    #  Simpan ulang seluruh CSV
    # ==================================================
    def _simpan_data_csv_semua(self):
        fieldnames = ["tanggal", "deskripsi", "jumlah", "tipe"]

        with open(self._file, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for t in self._daftar_transaksi:
                writer.writerow(t.to_dict())

    # ==================================================
    #  Simpan laporan TXT
    # ==================================================
    def _simpan_laporan_txt(self):
        with open("laporan_keuangan.txt", "w", encoding="utf-8") as f:
            f.write("Tanggal       Deskripsi           Jumlah         Tipe\n")
            f.write("-" * 60 + "\n")

            for t in self._daftar_transaksi:
                d = t.to_dict()
                f.write(f"{d['tanggal']:<12} {d['deskripsi']:<18} Rp{d['jumlah']:<10} {d['tipe']}\n")

            f.write("-" * 60 + f"\nSaldo Akhir: Rp{self._saldo}\n")
