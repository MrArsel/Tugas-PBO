import sqlite3
import os
from rich.console import Console

console = Console()

class PengelolaService:

    def __init__(self, db_name="keuangan.db"):
        # ----- Tentukan lokasi folder Database -----
        base_dir = os.path.dirname(os.path.abspath(__file__))        # folder /service
        db_folder = os.path.join(base_dir, "..", "database")         # ke folder Database/
        os.makedirs(db_folder, exist_ok=True)                        # buat folder jika belum ada

        # ----- Path lengkap ke database -----
        self.db_path = os.path.join(db_folder, db_name)

        # ----- Koneksikan -----
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()

        # ----- Buat tabel jika belum ada -----
        self._buat_tabel()

    def _buat_tabel(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transaksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tanggal TEXT,
                deskripsi TEXT,
                jumlah INTEGER,
                tipe TEXT
            )
        """)
        self.conn.commit()

    def tambah(self, transaksi):
        data = transaksi.to_dict()
        self.cursor.execute("""
            INSERT INTO transaksi (tanggal, deskripsi, jumlah, tipe)
            VALUES (?, ?, ?, ?)
        """, (data["tanggal"], data["deskripsi"], data["jumlah"], data["tipe"]))
        self.conn.commit()

    def semua(self):
        self.cursor.execute("SELECT * FROM transaksi")
        return self.cursor.fetchall()

    def edit(self, id_transaksi, tanggal, deskripsi, jumlah):
        self.cursor.execute("""
            UPDATE transaksi
            SET tanggal=?, deskripsi=?, jumlah=?
            WHERE id=?
        """, (tanggal, deskripsi, jumlah, id_transaksi))
        self.conn.commit()

    def hapus(self, id_transaksi):
        self.cursor.execute("DELETE FROM transaksi WHERE id=?", (id_transaksi,))
        self.conn.commit()
