
class Buku:
    def __init__(self, id_buku, judul, penulis):
        self.id_buku = id_buku
        self.judul = judul
        self.penulis = penulis
        self.status = "Tersedia"

    def tampilkan_info(self):
        print(f"ID Buku: {self.id_buku}")
        print(f"Judul: {self.judul}")
        print(f"Penulis: {self.penulis}")
        print(f"Status: {self.status}")
        print("-" * 30)

    def ubah_status(self, status_baru):
        self.status = status_baru

class Anggota:
    def __init__(self, id_anggota, nama):
        self.id_anggota = id_anggota
        self.nama = nama

    def tampilkan_info(self):
        print(f"ID Anggota: {self.id_anggota}")
        print(f"Nama: {self.nama}")
        print("-" * 30)


class Peminjaman:
    def __init__(self, id_pinjam, buku, anggota, tanggal_pinjam):
        self.id_pinjam = id_pinjam
        self.buku = buku
        self.anggota = anggota
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = None

    def pinjam_buku(self):
        if self.buku.status == "Tersedia":
            self.buku.ubah_status("Dipinjam")
            print(f"Buku '{self.buku.judul}' berhasil dipinjam oleh {self.anggota.nama}")
        else:
            print("Buku sedang tidak tersedia!")

    def kembalikan_buku(self, tanggal_kembali):
        self.tanggal_kembali = tanggal_kembali
        self.buku.ubah_status("Tersedia")
        print(f"Buku '{self.buku.judul}' telah dikembalikan pada {self.tanggal_kembali}")



buku1 = Buku(1, "Pemrograman Python", "Andi")
buku2 = Buku(2, "Struktur Data", "Budi")


anggota1 = Anggota(101, "Muhammad Royhan")

buku1.tampilkan_info()
anggota1.tampilkan_info()

pinjam1 = Peminjaman(1001, buku1, anggota1, "26-02-2026")
pinjam1.pinjam_buku()

buku1.tampilkan_info()

pinjam1.kembalikan_buku("01-03-2026")

buku1.tampilkan_info()