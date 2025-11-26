class Pengguna:
    def __init__(self, nama, peran):
        self._nama = nama
        self._peran = peran  # contoh: "Admin" atau "User"

    def info_pengguna(self):
        print(f"Selamat datang, {self._nama}! Peran Anda: {self._peran}")
