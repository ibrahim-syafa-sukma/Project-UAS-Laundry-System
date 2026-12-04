import json
import os

FILE_NAME = "customers.json"



def load_customers():
    if not os.path.exists(FILE_NAME):
        save_customers([])
        return []

    try:
        file = open(FILE_NAME, "r")
        customers = json.load(file)
        file.close()
        return customers
    except:
        print("Gagal membaca customers.json, data dianggap kosong.")
        return []


def save_customers(customers):
    try:
        file = open(FILE_NAME, "w")
        json.dump(customers, file, indent=4)
        file.close()
    except:
        print("Gagal menyimpan data ke customers.json")


def generate_customer_id(customers):
    terbesar = 0
    for c in customers:
        nomor = int(c["id"][1:])
        if nomor > terbesar:
            terbesar = nomor
    nomor_baru = terbesar + 1
    return "C" + str(nomor_baru).zfill(3)



def input_nama(pesan):
    while True:
        nama = input(pesan).strip()
        if nama == "":
            print("Nama tidak boleh kosong!")
        else:
            return nama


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


def input_alamat(pesan):
    while True:
        alamat = input(pesan).strip()
        if alamat == "":
            print("Alamat tidak boleh kosong!")
        else:
            return alamat



def get_customer(customer_id):
    customers = load_customers()
    for c in customers:
        if c["id"].upper() == customer_id.strip().upper():
            return c
    return None



def print_customer(c):
    print("ID     :", c["id"])
    print("Nama   :", c["nama"])
    print("No HP  :", c["no_hp"])
    print("Alamat :", c["alamat"])
    print("-" * 32)



def add_customer():
    print("\n=== TAMBAH PELANGGAN ===")
    customers = load_customers()

    nama = input_nama("Nama   : ")
    hp = input_hp("No HP  : ")
    alamat = input_alamat("Alamat : ")

    pelanggan_baru = {
        "id": generate_customer_id(customers),
        "nama": nama,
        "no_hp": hp,
        "alamat": alamat
    }

    customers.append(pelanggan_baru)
    save_customers(customers)
    print("Pelanggan berhasil ditambahkan! ID:", pelanggan_baru["id"])


def show_customers():
    print("\n=== DAFTAR PELANGGAN ===")
    customers = load_customers()

    if len(customers) == 0:
        print("Belum ada data pelanggan.")
        return

    print("ID".ljust(6) + "Nama".ljust(20) + "No HP".ljust(15) + "Alamat")
    print("-" * 60)
    for c in customers:
        print(c["id"].ljust(6) + c["nama"].ljust(20) + c["no_hp"].ljust(15) + c["alamat"])
    print("-" * 60)
    print("Total pelanggan:", len(customers))


def edit_customer():
    print("\n=== EDIT DATA PELANGGAN ===")
    customers = load_customers()

    if len(customers) == 0:
        print("Belum ada data pelanggan.")
        return

    customer_id = input("Masukkan ID pelanggan: ").strip()
    c = get_customer(customer_id)

    if c is None:
        print("Pelanggan dengan ID tersebut tidak ditemukan.")
        return

    print("Data saat ini:")
    print_customer(c)
    print("Kosongkan (tekan Enter) kalau tidak ingin diubah.")

    nama_baru = input("Nama baru   : ").strip()
    hp_baru = input("No HP baru  : ").strip()
    while hp_baru != "" and not cek_hp(hp_baru):
        hp_baru = input("No HP baru  : ").strip()
    alamat_baru = input("Alamat baru : ").strip()

    if nama_baru == "" and hp_baru == "" and alamat_baru == "":
        print("Tidak ada yang diubah.")
        return

    yakin = input("Simpan perubahan? (y/n): ").strip().lower()
    if yakin != "y":
        print("Perubahan dibatalkan.")
        return

    
    for data in customers:
        if data["id"] == c["id"]:
            if nama_baru != "":
                data["nama"] = nama_baru
            if hp_baru != "":
                data["no_hp"] = hp_baru
            if alamat_baru != "":
                data["alamat"] = alamat_baru

    save_customers(customers)
    print("Data pelanggan berhasil diubah.")


def delete_customer():
    print("\n=== HAPUS PELANGGAN ===")
    customers = load_customers()

    if len(customers) == 0:
        print("Belum ada data pelanggan.")
        return

    customer_id = input("Masukkan ID pelanggan: ").strip()
    c = get_customer(customer_id)

    if c is None:
        print("Pelanggan dengan ID tersebut tidak ditemukan.")
        return

    print_customer(c)
    yakin = input("Yakin ingin menghapus? (y/n): ").strip().lower()

    if yakin == "y":
        customers_baru = []
        for data in customers:
            if data["id"] != c["id"]:
                customers_baru.append(data)
        save_customers(customers_baru)
        print("Pelanggan berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def search_customer():
    print("\n=== CARI PELANGGAN ===")
    customers = load_customers()

    kata = input("Masukkan ID atau nama: ").strip().lower()
    if kata == "":
        print("Kata pencarian tidak boleh kosong!")
        return

    hasil = []
    for c in customers:
        if kata == c["id"].lower() or kata in c["nama"].lower():
            hasil.append(c)

    if len(hasil) == 0:
        print("Data pelanggan tidak ditemukan.")
    else:
        print("Ditemukan", len(hasil), "pelanggan:")
        print("-" * 32)
        for c in hasil:
            print_customer(c)



def customer_menu():
    while True:
        print("\n================================")
        print("       CUSTOMER MANAGEMENT")
        print("================================")
        print("1. Tambah Pelanggan")
        print("2. Lihat Daftar Pelanggan")
        print("3. Edit Data Pelanggan")
        print("4. Hapus Pelanggan")
        print("5. Cari Pelanggan")
        print("0. Kembali ke Menu Utama")
        print("================================")
        pilihan = input("Pilih Menu: ").strip()

        if pilihan == "1":
            add_customer()
        elif pilihan == "2":
            show_customers()
        elif pilihan == "3":
            edit_customer()
        elif pilihan == "4":
            delete_customer()
        elif pilihan == "5":
            search_customer()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    customer_menu()