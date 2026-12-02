
# ==========================================
# CLASS BUKU
# ==========================================

class Buku:
    def __init__(self, judul, penulis, kode_buku, stok, lokasi_rak):
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku
        self._stok = stok
        self.__lokasi_rak = lokasi_rak

    # Getter lokasi rak
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    # Setter lokasi rak
    def set_lokasi_rak(self, lokasi):
        self.__lokasi_rak = lokasi

    # Menambah stok buku
    def tambah_stok(self, jumlah):
        self._stok += jumlah

    # Mengurangi stok buku
    def kurangi_stok(self, jumlah):
        if jumlah <= self._stok:
            self._stok -= jumlah
            return True
        return False

    # Menampilkan informasi buku
    def info_buku(self):
        print("Kode Buku:", self.kode_buku)
        print("Judul:", self.judul)
        print("Penulis:", self.penulis)
        print("Stok:", self._stok)
        print("Lokasi Rak:", self.get_lokasi_rak())


# ==========================================
# CLASS PEMINJAMAN
# ==========================================

class Peminjaman:
    def __init__(self, buku, tanggal_pinjam):
        self.buku = buku
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = "-"
        self.status = "Dipinjam"

    # Menampilkan informasi peminjaman
    def info_peminjaman(self):
        print("Kode Buku:", self.kode_buku)
        print("Tanggal Pinjam:", self.tanggal_pinjam)
        print("Tanggal Kembali:", self.tanggal_kembali)
        print("Status:", self.status)


# ==========================================
# CLASS ANGGOTA
# ==========================================

class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=3):
        self.id_anggota = id_anggota
        self.nama = nama
        self._maks_pinjam = maks_pinjam
        self.__status_aktif = True
        self.daftar_peminjaman = []

    # Getter status anggota
    def get_status(self):
        return self.__status_aktif

    # Setter status anggota
    def set_status(self, status):
        self.__status_aktif = status

    # Method meminjam buku
    def pinjam_buku(self, buku, tanggal_pinjam):

        if not self.get_status():
            print("Anggota tidak aktif!")
            return

        jumlah_dipinjam = sum(
            1 for p in self.daftar_peminjaman
            if p.status == "Dipinjam"
        )

        if jumlah_dipinjam >= self._maks_pinjam:
            print("Batas peminjaman sudah tercapai!")
            return

        if buku.kurangi_stok(1):
            peminjaman = Peminjaman(buku, tanggal_pinjam)
            self.daftar_peminjaman.append(peminjaman)

            print(self.nama, "berhasil meminjam", buku.judul)
        else:
            print("Stok buku", buku.judul, "habis!")

    # Method mengembalikan buku
    def kembalikan_buku(self, kode_buku, tanggal_kembali):

        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":

                p.status = "Dikembalikan"
                p.tanggal_kembali = tanggal_kembali

                p.buku.tambah_stok(1)

                print("Buku", kode_buku, "berhasil dikembalikan.")
                return

        print("Data peminjaman tidak ditemukan.")

    # Menampilkan informasi anggota
    def info_anggota(self):
        print("ID Anggota:", self.id_anggota)
        print("Nama:", self.nama)
        print("Status Aktif:", self.get_status())
        print("Maksimal Pinjam:", self._maks_pinjam)

    # Menampilkan daftar peminjaman
    def tampilkan_peminjaman(self):

        print("\nDaftar Peminjaman:", self.nama)

        if len(self.daftar_peminjaman) == 0:
            print("Belum ada peminjaman.")
            return

        for p in self.daftar_peminjaman:
            p.info_peminjaman()
            print("------------------------")


# ==========================================
# CLASS PERPUSTAKAAN
# ==========================================

class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = {}

    # Membuat buku dalam perpustakaan
    def tambah_buku(self, judul, penulis, kode, stok, lokasi):

        buku = Buku(judul, penulis, kode, stok, lokasi)
        self.daftar_buku[kode] = buku
        return buku

    # Menampilkan semua buku
    def tampilkan_buku(self):

        print("\n=== DAFTAR BUKU ===")

        for buku in self.daftar_buku.values():
            buku.info_buku()
            print("------------------------")


# ==========================================
# PROGRAM UTAMA
# ==========================================

if __name__ == "__main__":

    # Membuat perpustakaan
    perpus = Perpustakaan("Perpustakaan STITEK")

    # Membuat 3 buku
    buku1 = perpus.tambah_buku(
        "Pemrograman Python",
        "Budi Raharjo",
        "B001", 5, "Rak A1"
    )

    buku2 = perpus.tambah_buku(
        "Dasar Basis Data",
        "Abdul Kadir",
        "B002", 3, "Rak A2"
    )

    buku3 = perpus.tambah_buku(
        "Algoritma Pemrograman",
        "Rinaldi Munir",
        "B003", 4, "Rak B1"
    )

    # Membuat 2 anggota
    anggota1 = Anggota("A001", "Fachri", 3)
    anggota2 = Anggota("A002", "Iyan", 3)

    # Menampilkan informasi buku
    print("PERPUSTAKAAN:", perpus.nama)
    perpus.tampilkan_buku()

    # Menampilkan informasi anggota
    print("\n=== INFORMASI ANGGOTA ===")
    anggota1.info_anggota()
    print()
    anggota2.info_anggota()

    # Anggota 1 meminjam 2 buku
    print("\n=== PROSES PEMINJAMAN ===")

    anggota1.pinjam_buku(buku1, "25-11-2026")
    anggota1.pinjam_buku(buku2, "25-11-2026")

    # Anggota 2 meminjam 1 buku
    anggota2.pinjam_buku(buku3, "25-11-2026")

    # Menampilkan daftar peminjaman
    print("\n=== DAFTAR PEMINJAMAN ===")

    anggota1.tampilkan_peminjaman()
    anggota2.tampilkan_peminjaman()

    # Proses pengembalian buku
    print("\n=== PROSES PENGEMBALIAN ===")

    anggota1.kembalikan_buku("B001", "28-11-2026")

    # Menampilkan daftar peminjaman terbaru
    print("\n=== DATA PEMINJAMAN TERBARU ===")

    anggota1.tampilkan_peminjaman()
    anggota2.tampilkan_peminjaman()

    # Menampilkan stok buku setelah pengembalian
    perpus.tampilkan_buku()
