class Kendaraan:
    def __init__(self, nama):
        print("-> (Parent __init__ dipanggil)")
        self.nama = nama
    
    def maju(self):
        print(f"{self.nama} bergerak maju.")
        
class Mobil(Kendaraan):
    def __init__(self, nama, jumlah_pintu):
        print("-> (Child __init__ dipanggil)")
        
        super().__init__(nama) 
        self.jumlah_pintu = jumlah_pintu
        print(f"   -> Mobil {self.nama} dengan {self.jumlah_pintu} pintu dibuat.")

    def maju(self, kecepatan):
        super().maju()
        print(f"   -> Kecepatan: {kecepatan} km/jam")

xenia = Mobil("Xenia Hitam", 4)
print(f"Nama object: {xenia.nama}")
print(f"Jumlah pintu: {xenia.jumlah_pintu}")
xenia.maju(60)