class transportasi_online :
    def __init__(self,nama,jarak):
        self.nama = nama
        self.jarak = jarak

    def hitung_biaya(self) :
        return self.jarak * 2000

    def info(self):
        print("\n=== Informasi Layanan Transportasi Online ===")
        print(f"Nama Layanan : {self.nama}")
        print(f"Jarak Layanan : {self.jarak} km")
        print(f"Biaya Layanan : {self.hitung_biaya()}")

#subclass smartride bike
class smartride_bike(transportasi_online):
    def info(self):
        print("\n=== Informasi Layanan smartride Bike ===")
        print(f"Nama Layanan : {self.nama}")
        print(f"Jarak Layanan : {self.jarak} km")
        print(f"Biaya Layanan : {self.hitung_biaya()}")

#subclass smartride car
class smartride_car(transportasi_online):
    def __init__(self,nama,jarak,biaya_tetap):
        super().__init__(nama,jarak)

        self.biaya_tetap = biaya_tetap

    def hitung_biaya(self):
        return self.jarak * 4000 + self.biaya_tetap

    def info(self):
        print("\n=== Informasi Layanan smartride Car ===")
        print(f"Nama Layanan : {self.nama}")
        print(f"Jarak Layanan : {self.jarak} km")
        print(f"Biaya Tetap : {self.biaya_tetap}")
        print(f"Biaya Layanan : {self.hitung_biaya()}")

#subclass premium car
class premium_car(transportasi_online):
    def __init__(self,nama,jarak,biaya_tetap,baiaya_layanan):
        super().__init__(nama,jarak)

        self.biaya_tetap = biaya_tetap
        self.baiaya_layanan = baiaya_layanan

    def hitung_biaya(self):
        return self.jarak * 7000 + self.biaya_tetap + self.baiaya_layanan

    def info(self):
        print("\n=== Informasi Layanan Premium Car ===")
        print(f"Nama Layanan : {self.nama}")
        print(f"Jarak Layanan : {self.jarak} km")
        print(f"Biaya Tetap : {self.biaya_tetap}")
        print(f"Biaya Layanan : {self.baiaya_layanan}")
        print(f"Biaya Layanan : {self.hitung_biaya()}")


#membuat objek dari masing-masing subclass
goput = smartride_bike("Goput", 10)
goput.info()

gojek = smartride_car("Gojek", 15, 5000)
gojek.info()

gojek = premium_car("Gocar", 13, 5000, 10000)
gojek.info()
