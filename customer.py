
import json
import os

FILE_NAME = "customers.json"


def load_customers():
    # kalau file belum ada, buat file baru yang isinya list kosong
    if not os.path.exists(FILE_NAME):
        save_customers([])
        return []

    try:
        with open(FILE_NAME, "r") as file:
            customers = json.load(file)
        return customers
    except json.JSONDecodeError:
        print("Isi customers.json rusak, data dianggap kosong.")
        return []
    except IOError:
        print("File customers.json tidak bisa dibuka.")
        return []


def save_customers(customers):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(customers, file, indent=4)
    except IOError:
        print("Gagal menyimpan data ke customers.json")


def generate_customer_id(customers):
    # cari nomor terbesar dulu, lalu tambah 1 -> C001, C002, dst
    terbesar = 0
    for c in customers:
        nomor = int(c["id"][1:])
        if nomor > terbesar:
            terbesar = nomor
    return "C" + str(terbesar + 1).zfill(3)


def input_nama(pesan):
    while True:
        nama = input(pesan).strip()
        if nama == "":
            print("Nama tidak boleh kosong!")
        else:
            return nama


def input_hp(pesan):
    while True:
        hp = input(pesan).strip()
        if hp == "":
            print("Nomor HP tidak boleh kosong!")
        elif not hp.isdigit():
            print("Nomor HP harus berupa angka saja!")
        elif len(hp) < 10 or len(hp) > 13:
            print("Nomor HP harus 10 sampai 13 digit!")
        else:
            return hp


def input_alamat(pesan):
    while True:
        alamat = input(pesan).strip()
        if alamat == "":
            print("Alamat tidak boleh kosong!")
        else:
            return alamat


def cari_by_id(customers, customer_id):
    # return data pelanggan (dictionary), kalau tidak ada return None
    # function ini juga bisa dipakai order.py
    for c in customers:
        if c["id"].upper() == customer_id.upper():
            return c
    return None


def print_customer(c):
    print("ID     :", c["id"])
    print("Nama   :", c["nama"])
    print("No HP  :", c["no_hp"])
    print("Alamat :", c["alamat"])
    print("-" * 30)


def add_customer():
    print("\n=== TAMBAH PELANGGAN ===")
    customers = load_customers()

    nama = input_nama("Nama     : ")
    hp = input_hp("No HP    : ")
    alamat = input_alamat("Alamat   : ")

    new_customer = {
        "id": generate_customer_id(customers),
        "nama": nama,
        "no_hp": hp,
        "alamat": alamat
    }

    customers.append(new_customer)
    save_customers(customers)
    print("Pelanggan berhasil ditambahkan dengan ID", new_customer["id"])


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
    print("\n=== UBAH DATA PELANGGAN ===")
    customers = load_customers()

    if len(customers) == 0:
        print("Belum ada data pelanggan.")
        return

    customer_id = input("Masukkan ID pelanggan: ").strip()
    c = cari_by_id(customers, customer_id)

    if c is None:
        print("Pelanggan dengan ID tersebut tidak ditemukan.")
        return

    print("Data saat ini:")
    print_customer(c)
    print("Kosongkan (langsung Enter) kalau tidak ingin mengubah.")

    nama_baru = input("Nama baru   : ").strip()
    if nama_baru != "":
        c["nama"] = nama_baru

    # nomor HP tetap dicek kalau diisi
    while True:
        hp_baru = input("No HP baru  : ").strip()
        if hp_baru == "":
            break
        if not hp_baru.isdigit():
            print("Nomor HP harus berupa angka saja!")
        elif len(hp_baru) < 10 or len(hp_baru) > 13:
            print("Nomor HP harus 10 sampai 13 digit!")
        else:
            c["no_hp"] = hp_baru
            break

    alamat_baru = input("Alamat baru : ").strip()
    if alamat_baru != "":
        c["alamat"] = alamat_baru

    save_customers(customers)
    print("Data pelanggan berhasil diubah.")


def delete_customer():
    print("\n=== HAPUS PELANGGAN ===")
    customers = load_customers()

    if len(customers) == 0:
        print("Belum ada data pelanggan.")
        return

    customer_id = input("Masukkan ID pelanggan: ").strip()
    c = cari_by_id(customers, customer_id)

    if c is None:
        print("Pelanggan dengan ID tersebut tidak ditemukan.")
        return

    print_customer(c)
    yakin = input("Yakin ingin menghapus? (y/n): ").strip().lower()

    if yakin == "y":
        customers.remove(c)
        save_customers(customers)
        print("Pelanggan berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def search_customer():
    print("\n=== CARI PELANGGAN ===")
    customers = load_customers()

    keyword = input("Masukkan ID atau nama: ").strip().lower()
    if keyword == "":
        print("Kata kunci tidak boleh kosong!")
        return

    hasil = []
    for c in customers:
        if keyword == c["id"].lower() or keyword in c["nama"].lower():
            hasil.append(c)

    if len(hasil) == 0:
        print("Data pelanggan tidak ditemukan.")
    else:
        print("Ditemukan", len(hasil), "pelanggan:")
        print("-" * 30)
        for c in hasil:
            print_customer(c)


def customer_menu():
    while True:
        print("\n===== CUSTOMER MANAGEMENT =====")
        print("1. Tambah pelanggan")
        print("2. Lihat semua pelanggan")
        print("3. Ubah data pelanggan")
        print("4. Hapus pelanggan")
        print("5. Cari pelanggan")
        print("0. Kembali ke menu utama")

        pilihan = input("Pilih menu: ").strip()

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
            print("Pilihan tidak valid, coba lagi.")


# supaya file ini bisa dites sendiri tanpa main.py
if __name__ == "__main__":
    customer_menu()