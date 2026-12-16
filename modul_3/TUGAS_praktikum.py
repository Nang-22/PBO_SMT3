
class Pegawai:
    def __init__(self, nama, nip, gaji_pokok):
        self.nama = nama
        self.nip = nip
        self.__gaji_pokok = gaji_pokok

    def get_gaji_pokok(self):
        return self.__gaji_pokok

    def hitung_bonus(self):
        return 0

    def get_gaji_total(self):
        return self.__gaji_pokok + self.hitung_bonus()

    def tampilkan_info(self):
        print(f"Nama: {self.nama}, NIP: {self.nip}")
        print(f"Gaji Pokok: Rp {self.get_gaji_pokok():,}")


class Manager(Pegawai):
    def __init__(self, nama, nip, gaji_pokok, tunjangan_jabatan):
        super().__init__(nama, nip, gaji_pokok)
        self.tunjangan_jabatan = tunjangan_jabatan

    def hitung_bonus(self):
        return self.get_gaji_pokok() * 0.15

    def get_gaji_total(self):
        return super().get_gaji_total() + self.tunjangan_jabatan

    def tampilkan_info(self):
        print("--- Info Manager ---")
        super().tampilkan_info()
        print(f"Tunjangan: Rp {self.tunjangan_jabatan:,}")
        print(f"Gaji Total Manager: Rp {self.get_gaji_total():,}")
        print("========================================\n")


class StaffTeknis(Pegawai):
    def __init__(self, nama, nip, gaji_pokok, jumlah_proyek):
        super().__init__(nama, nip, gaji_pokok)
        self.jumlah_proyek = jumlah_proyek

    def hitung_bonus(self):
        return 500000 * self.jumlah_proyek

    def tampilkan_info(self):
        print("--- Info Staff Teknis ---")
        super().tampilkan_info()
        print(f"Jumlah Proyek: {self.jumlah_proyek}")
        print(f"Gaji Total Staff: Rp {self.get_gaji_total():,}")
        print("========================================\n")



manager = Manager("Bonang", "K-125", 12000000, 3000000)
staff = StaffTeknis("Bokir", "R-188", 8000000, 5)

manager.tampilkan_info()
staff.tampilkan_info()


print("--- Tes Keamanan (Encapsulasi) ---")

try:
    print(staff.__gaji_pokok)
except AttributeError as e:
    print(f"ERROR: {e}")
    print("-> TIDAK BISA diakses langsung dari luar!")

print(f"Gaji Total Bokir (tetap): Rp {staff.get_gaji_total():,}\n")
