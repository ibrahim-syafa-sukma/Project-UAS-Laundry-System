import json


# Membaca data dari file JSON
def baca_data(nama_file):
    try:
        with open(nama_file, "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


# Menampilkan laporan transaksi
def tampilkan_laporan():
    pesanan = baca_data("orders.json")
    pembayaran = baca_data("payments.json")

    print("\n===================================")
    print("       LAPORAN TRANSAKSI LAUNDRY")
    print("===================================")

    if len(pesanan) == 0:
        print("Belum ada transaksi.")
        return

    total_pesanan = len(pesanan)
    total_pendapatan = 0
    jumlah_lunas = 0
    jumlah_belum_lunas = 0

    print("\nDAFTAR TRANSAKSI")
    print("-----------------------------------")

    for order in pesanan:
        id_pesanan = order["id"]

        status_bayar = "Belum Lunas"
        total_bayar = 0

        for payment in pembayaran:
            if payment["id_pesanan"] == id_pesanan:
                status_bayar = payment["status_pembayaran"]
                total_bayar += payment["jumlah_bayar"]

        print("ID Pesanan :", id_pesanan)
        print("Pelanggan  :", order["nama_pelanggan"])
        print("Layanan    :", order["layanan"])
        print("Berat      :", order["berat"], "kg")
        print("Total      : Rp", order["total"])
        print("Pembayaran :", status_bayar)
        print("-----------------------------------")

        total_pendapatan += total_bayar

        if status_bayar == "Lunas":
            jumlah_lunas += 1
        else:
            jumlah_belum_lunas += 1

    print("\nRINGKASAN LAPORAN")
    print("-----------------------------------")
    print("Total Pesanan       :", total_pesanan)
    print("Pesanan Lunas       :", jumlah_lunas)
    print("Belum Lunas         :", jumlah_belum_lunas)
    print("Total Pendapatan    : Rp", total_pendapatan)
    print("===================================")