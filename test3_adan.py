class PaketCucian:
    def __init__(self, nama_paket, harga):
        self.__nama_paket = nama_paket
        self.__harga = harga

    def get_nama_paket(self):
        return self.__nama_paket

    def get_harga(self):
        return self.__harga


class Pelanggan:
    def __init__(self, nama):
        self.__nama = nama
        self.__status_pembayaran = "Belum Lunas"
        self.__status_cucian = "Belum Diproses"

    def get_nama(self):
        return self.__nama

    def get_status_pembayaran(self):
        return self.__status_pembayaran

    def get_status_cucian(self):
        return self.__status_cucian

    # Method untuk membayar
    def bayar(self):
        self.__status_pembayaran = "Lunas"
        print(f"{self.__nama} telah melakukan pembayaran.")

    # Method internal update status cucian
    def _set_status_cucian(self, status):
        self.__status_cucian = status


class LaundrySystem:
    def __init__(self, kapasitas_mesin):
        self.__kapasitas_mesin = kapasitas_mesin
        self.__cucian_aktif = 0

    def proses_cucian(self, pelanggan, paket):
        # Validasi kapasitas
        if self.__cucian_aktif >= self.__kapasitas_mesin:
            print("❌ Gagal: Kapasitas mesin laundry penuh!")
            return

        # Proses cucian
        self.__cucian_aktif += 1
        pelanggan._set_status_cucian("Diproses")

        print(f"✅ Cucian {pelanggan.get_nama()} diproses dengan paket {paket.get_nama_paket()}")
        print(f"Harga: Rp {paket.get_harga()}")

    def ambil_cucian(self, pelanggan):
        # Validasi pembayaran
        if pelanggan.get_status_pembayaran() != "Lunas":
            print("❌ Gagal: Pembayaran belum lunas!")
            return

        if pelanggan.get_status_cucian() != "Diproses":
            print("❌ Gagal: Cucian belum siap!")
            return

        # Ambil cucian
        self.__cucian_aktif -= 1
        pelanggan._set_status_cucian("Selesai")

        print(f"✅ {pelanggan.get_nama()} berhasil mengambil cucian.")


# =========================
# SIMULASI MAIN PROGRAM
# =========================
if __name__ == "__main__":
    # Buat objek
    laundry = LaundrySystem(kapasitas_mesin=2)

    paket1 = PaketCucian("Reguler", 10000)

    pelanggan1 = Pelanggan("Rizky")
    pelanggan2 = Pelanggan("Budi")
    pelanggan3 = Pelanggan("Andi")

    print("\n=== SIMULASI GAGAL (Kapasitas Penuh) ===")
    laundry.proses_cucian(pelanggan1, paket1)
    laundry.proses_cucian(pelanggan2, paket1)
    laundry.proses_cucian(pelanggan3, paket1)  # Harus gagal

    print("\n=== SIMULASI GAGAL (Belum Bayar) ===")
    laundry.ambil_cucian(pelanggan1)  # Harus gagal

    print("\n=== SIMULASI SUKSES ===")
    pelanggan1.bayar()
    laundry.ambil_cucian(pelanggan1)