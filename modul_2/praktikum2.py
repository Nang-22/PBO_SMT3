class RekeningBank:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.__saldo = saldo 


akun_budi = RekeningBank("Budi", 1000000)
print(f"Nama rekening: {akun_budi.nama}")
print(f"Saldo rekening: {akun_budi.__saldo}")





# print(f"Saldo awal Budi: {akun_budi.saldo}")

# akun_budi.saldo = -5000000
# print(f"Saldo akhir Budi: {akun_budi.saldo}")

