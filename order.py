import json
from datetime import datetime
from customer import baca_data as baca_pelanggan  


DAFTAR_LAYANAN = {
    "1": ("Cuci Kering", 5000),
    "2": ("Cuci Setrika", 7000),
    "3": ("Setrika Saja", 4000)
}


def baca_order():
    try:
        file = open("orders.json", "r")
        data = json.load(file)
        file.close()
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def simpan_order(data):
    file = open("orders.json", "w")
    json.dump(data, file, indent=4)
    file.close()


def buat_id_order(data_order):
    nomor_terbesar = 0
    for order in data_order:
        nomor = int(order["id"])
        if nomor > nomor_terbesar:
            nomor_terbesar = nomor

    nomor_baru = nomor_terbesar + 1
    return str(nomor_baru).zfill(3)


def cari_pelanggan(id_cari):
    data_pelanggan = baca_pelanggan()
    for pelanggan in data_pelanggan:
        if pelanggan["id"] == id_cari:
            return pelanggan
    return None


def input_berat():
    while True:
        teks = input("Berat cucian (kg) : ").strip().replace(",", ".")
        try:
            berat = float(teks)
            if berat <= 0:
                print("Berat harus lebih dari 0!")
            else:
                return berat
        except ValueError:
            print("Berat harus berupa angka!")



def tambah_order():
    print("=== TAMBAH ORDER ===")

    
    id_cari = input("Masukkan ID pelanggan: ").strip()
    if id_cari.isdigit():
        id_cari = id_cari.zfill(3)

    pelanggan = cari_pelanggan(id_cari)
    if pelanggan is None:
        print("Pelanggan tidak ditemukan. Daftarkan dulu di menu Customer.")
        return

    print("Pelanggan:", pelanggan["nama"], "-", pelanggan["no_hp"])

    
    print("\nPilih layanan:")
    for nomor in DAFTAR_LAYANAN:
        nama_layanan, harga = DAFTAR_LAYANAN[nomor]
        print(nomor + ".", nama_layanan, "- Rp", harga, "/kg")

    pilihan = input("Pilih layanan: ").strip()
    if pilihan not in DAFTAR_LAYANAN:
        print("Pilihan layanan tidak valid.")
        return

    nama_layanan, harga_per_kg = DAFTAR_LAYANAN[pilihan]

    
    berat = input_berat()
    total = int(berat * harga_per_kg)

    
    data_order = baca_order()
    id_baru = buat_id_order(data_order)

    order_baru = {
        "id": id_baru,
        "id_pelanggan": pelanggan["id"],
        "nama_pelanggan": pelanggan["nama"],
        "layanan": nama_layanan,
        "berat_kg": berat,
        "harga_per_kg": harga_per_kg,
        "total": total,
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "Proses"
    }

    data_order.append(order_baru)
    simpan_order(data_order)

    print("\nOrder berhasil ditambahkan!")
    print("ID order :", id_baru)
    print("Layanan  :", nama_layanan)
    print("Berat    :", berat, "kg")
    print("Total    : Rp", total)



def tampilkan_order():
    print("=== DAFTAR ORDER ===")
    data_order = baca_order()

    if len(data_order) == 0:
        print("Belum ada data order.")
        return

    print("ID".ljust(6) + "Pelanggan".ljust(18) + "Layanan".ljust(15) + "Berat".ljust(8) + "Total".ljust(10) + "Status")
    print("-" * 65)
    for order in data_order:
        print(
            order["id"].ljust(6)
            + order["nama_pelanggan"].ljust(18)
            + order["layanan"].ljust(15)
            + (str(order["berat_kg"]) + "kg").ljust(8)
            + str(order["total"]).ljust(10)
            + order["status"]
        )
    print("-" * 65)
    print("Total order:", len(data_order))



def order_menu():
    while True:
        print("\n================================")
        print("        ORDER MANAGEMENT")
        print("================================")
        print("1. Tambah Order")
        print("2. Lihat Daftar Order")
        print("0. Kembali ke Menu Utama")
        print("================================")
        pilihan = input("Pilih Menu: ").strip()

        if pilihan == "1":
            tambah_order()
        elif pilihan == "2":
            tampilkan_order()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")



if __name__ == "__main__":
    order_menu()
