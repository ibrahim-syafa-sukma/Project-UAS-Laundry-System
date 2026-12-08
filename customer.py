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


tambah_pelanggan()
