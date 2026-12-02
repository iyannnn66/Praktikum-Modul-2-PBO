class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim
        self.nama = nama
        self._semester = semester
        self.__ipk = ipk

    # Getter semester
    def get_semester(self):
        return self._semester

    # Setter semester
    def set_semester(self, semester):
        self._semester = semester

    # Getter IPK
    def get_ipk(self):
        return self.__ipk

    # Setter IPK
    def set_ipk(self, ipk):
        self.__ipk = ipk

    def tampilkan_data(self):
        print("NIM:", self.nim)
        print("Nama:", self.nama)
        print("Semester:", self.get_semester())
        print("IPK:", self.get_ipk())


# Membuat dua objek mahasiswa
m1 = Mahasiswa("202512030", "Fachri", 2, 3.50)
m2 = Mahasiswa("202512033", "Iyan", 2, 3.75)

print("=== DATA AWAL ===")
m1.tampilkan_data()
print()
m2.tampilkan_data()

# Mengubah semester dan IPK
m1.set_semester(3)
m1.set_ipk(3.80)

m2.set_semester(4)
m2.set_ipk(3.90)

print("\n=== DATA SETELAH DIUBAH ===")
m1.tampilkan_data()
print()
m2.tampilkan_data()
