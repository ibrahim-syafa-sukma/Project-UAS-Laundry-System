import json

def baca_data():
    try:
        file = open("customers.json", "r")
        data = json.load(file)
        file.close()
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def simpan_data(data):
    file = open("customers.json", "w")
    json.dump(data, file, indent=4)
    file.close()


def buat_id_baru(data_pelanggan):
    nomor_terbesar = 0
    for pelanggan in data_pelanggan:
        nomor = int(pelanggan["id"])
        if nomor > nomor_terbesar:
            nomor_terbesar = nomor

    nomor_baru = nomor_terbesar + 1
    return str(nomor_baru).zfill(3)


def cek_hp(hp):
    if not hp.isdigit():
        print("Nomor HP harus berupa angka saja!")
        return False
    if len(hp) < 10 or len(hp) > 13:
        print("Nomor HP harus 10 sampai 13 digit!")
        return False
    return True


def input_hp(pesan):
    while True:
        hp = input(pesan).strip()
        if hp == "":
            print("Nomor HP tidak boleh kosong!")
        elif cek_hp(hp):
            return hp


def tambah_pelanggan():
    print("=== TAMBAH PELANGGAN ===")
    nama = input("Nama pelanggan : ").strip()
    no_hp = input_hp("No. HP         : ")
    alamat = input("Alamat         : ").strip()

    if nama == "" or no_hp == "" or alamat == "":
        print("Gagal! Data tidak boleh kosong.")
        return

    data_pelanggan = baca_data()
    id_baru = buat_id_baru(data_pelanggan)

    pelanggan_baru = {
        "id": id_baru,
        "nama": nama,
        "no_hp": no_hp,
        "alamat": alamat
    }

    data_pelanggan.append(pelanggan_baru)
    simpan_data(data_pelanggan)

    print("Data pelanggan berhasil ditambahkan!")
    print("ID pelanggan:", id_baru)


# ===== FITUR TAMBAHAN 1: LIHAT DAFTAR PELANGGAN =====
def tampilkan_pelanggan():
    print("=== DAFTAR PELANGGAN ===")
    data_pelanggan = baca_data()

    if len(data_pelanggan) == 0:
        print("Belum ada data pelanggan.")
        return

    print("ID".ljust(6) + "Nama".ljust(20) + "No. HP".ljust(15) + "Alamat")
    print("-" * 60)
    for pelanggan in data_pelanggan:
        print(pelanggan["id"].ljust(6) + pelanggan["nama"].ljust(20) + pelanggan["no_hp"].ljust(15) + pelanggan["alamat"])
    print("-" * 60)
    print("Total pelanggan:", len(data_pelanggan))


# ===== FITUR TAMBAHAN 2: HAPUS PELANGGAN =====
def hapus_pelanggan():
    print("=== HAPUS PELANGGAN ===")
    data_pelanggan = baca_data()

    if len(data_pelanggan) == 0:
        print("Belum ada data pelanggan.")
        return

    id_cari = input("Masukkan ID pelanggan yang akan dihapus: ").strip()
    if id_cari.isdigit():
        id_cari = id_cari.zfill(3)   # ketik 1 otomatis jadi 001

    pelanggan_dihapus = None
    for pelanggan in data_pelanggan:
        if pelanggan["id"] == id_cari:
            pelanggan_dihapus = pelanggan

    if pelanggan_dihapus is None:
        print("Pelanggan dengan ID tersebut tidak ditemukan.")
        return

    print("Data yang akan dihapus:")
    print("ID     :", pelanggan_dihapus["id"])
    print("Nama   :", pelanggan_dihapus["nama"])
    print("No. HP :", pelanggan_dihapus["no_hp"])
    print("Alamat :", pelanggan_dihapus["alamat"])

    yakin = input("Yakin ingin menghapus? (y/n): ").strip().lower()
    if yakin == "y":
        data_pelanggan.remove(pelanggan_dihapus)
        simpan_data(data_pelanggan)
        print("Data pelanggan berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")


# ===== MENU: supaya semua fitur bisa dipilih =====
def customer_menu():
    while True:
        print("\n================================")
        print("       CUSTOMER MANAGEMENT")
        print("================================")
        print("1. Tambah Pelanggan")
        print("2. Lihat Daftar Pelanggan")
        print("3. Hapus Pelanggan")
        print("0. Kembali ke Menu Utama")
        print("================================")
        pilihan = input("Pilih Menu: ").strip()

        if pilihan == "1":
            tambah_pelanggan()
        elif pilihan == "2":
            tampilkan_pelanggan()
        elif pilihan == "3":
            hapus_pelanggan()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


# dijalankan hanya kalau file ini dibuka langsung (python customer.py)
if __name__ == "__main__":
    customer_menu()
