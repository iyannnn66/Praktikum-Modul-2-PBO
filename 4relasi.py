class Nilai:
    def __init__(self, kode_mk, skor):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    # Method tambahan latihan
    def rata_rata(self):
        if len(self.daftar_nilai) == 0:
            return 0

        total = sum(n.skor for n in self.daftar_nilai)
        return round(total / len(self.daftar_nilai), 2)


class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []

    def tambah_matakuliah(self, mk):
        self.daftar_matakuliah.append(mk)


class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


# Membuat universitas dan tiga program studi
uni = Universitas("Universitas A")

prodi_ti = uni.buat_program("Teknik Informatika")
prodi_si = uni.buat_program("Sistem Informasi")
prodi_mi = uni.buat_program("Manajemen Informatika")


# Membuat mata kuliah
mk1 = MataKuliah("TI101", "Pemrograman Dasar")
mk2 = MataKuliah("TI102", "Struktur Data")

mk3 = MataKuliah("SI201", "Basis Data")
mk4 = MataKuliah("SI202", "Analisis Sistem")

mk5 = MataKuliah("MI301", "Manajemen Data")
mk6 = MataKuliah("MI302", "Sistem Informasi")


# Memasukkan mata kuliah ke program studi
prodi_ti.tambah_matakuliah(mk1)
prodi_ti.tambah_matakuliah(mk2)

prodi_si.tambah_matakuliah(mk3)
prodi_si.tambah_matakuliah(mk4)

prodi_mi.tambah_matakuliah(mk5)
prodi_mi.tambah_matakuliah(mk6)


# Membuat tiga mahasiswa
m1 = Mahasiswa("23001", "Budi")
m2 = Mahasiswa("23002", "Siti")
m3 = Mahasiswa("23003", "Andi")


# Menambahkan nilai mahasiswa
m1.tambah_nilai(Nilai("TI101", 85))
m1.tambah_nilai(Nilai("TI102", 90))
m1.tambah_nilai(Nilai("SI201", 80))

m2.tambah_nilai(Nilai("TI101", 88))
m2.tambah_nilai(Nilai("SI201", 92))
m2.tambah_nilai(Nilai("SI202", 86))

m3.tambah_nilai(Nilai("MI301", 90))
m3.tambah_nilai(Nilai("MI302", 85))


semua_mahasiswa = [m1, m2, m3]
semua_prodi = [prodi_ti, prodi_si, prodi_mi]


# Fungsi laporan program studi
def report_program(prodi, semua_mahasiswa):
    print("\nProgram Studi:", prodi.nama)
    print("Daftar Mata Kuliah:")

    for mk in prodi.daftar_matakuliah:
        print("-", mk.kode, "-", mk.nama)

    print("Mahasiswa dan rata-rata nilai:")

    for m in semua_mahasiswa:
        relevan = [
            n for n in m.daftar_nilai
            if any(n.kode_mk == mk.kode
                   for mk in prodi.daftar_matakuliah)
        ]

        if relevan:
            rata = sum(n.skor for n in relevan) / len(relevan)
            print(m.nim, "-", m.nama, ":", round(rata, 2))


# Menampilkan daftar nilai setiap mahasiswa
print("=== DAFTAR NILAI MAHASISWA ===")

for m in semua_mahasiswa:
    print("\nNIM:", m.nim)
    print("Nama:", m.nama)

    for n in m.daftar_nilai:
        print(n.kode_mk, ":", n.skor)

    print("Rata-rata:", m.rata_rata())


# Menampilkan laporan setiap program studi
print("\n=== LAPORAN PROGRAM STUDI ===")

for prodi in semua_prodi:
    report_program(prodi, semua_mahasiswa)
