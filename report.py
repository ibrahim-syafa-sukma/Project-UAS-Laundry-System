import json
from datetime import datetime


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


# Format angka jadi rupiah, contoh: 50000 -> Rp 50.000
def rupiah(angka):
    try:
        return "Rp " + f"{int(float(angka)):,}".replace(",", ".")
    except (TypeError, ValueError):
        return f"Rp {angka}"


# Menggabungkan data pesanan dan pembayaran
def siapkan_transaksi():
    pesanan = baca_data("orders.json")
    pembayaran = baca_data("payments.json")
    hasil = []

    for order in pesanan:
        id_pesanan = order["id"]
        status_bayar = "Belum Lunas"
        total_bayar = 0

        for payment in pembayaran:
            if payment["id_pesanan"] == id_pesanan:
                status_bayar = payment["status_pembayaran"]
                total_bayar += payment["jumlah_bayar"]

        try:
            sisa = max(float(order["total"]) - total_bayar, 0)
        except (TypeError, ValueError):
            sisa = 0

        hasil.append({
            "order": order,
            "status": status_bayar,
            "total_bayar": total_bayar,
            "sisa": sisa,
        })

    return hasil


# Membuat isi laporan sebagai list baris teks
def bangun_laporan(transaksi, judul, tampilkan_detail=True):
    baris = []
    baris.append("")
    baris.append("===================================")
    baris.append("       LAPORAN TRANSAKSI LAUNDRY")
    baris.append(f"       {judul}")
    baris.append("===================================")
    baris.append("Dibuat pada: " + datetime.now().strftime("%D-%M-%Y %H:%M:%S"))

    if len(transaksi) == 0:
        baris.append("Tidak ada transaksi.")
        return baris

    if tampilkan_detail:
        baris.append("")
        baris.append("DAFTAR TRANSAKSI")
        baris.append("-----------------------------------")
        for t in transaksi:
            order = t["order"]
            baris.append(f"ID Pesanan : {order['id']}")
            baris.append(f"Pelanggan  : {order['nama_pelanggan']}")
            baris.append(f"Layanan    : {order['layanan']}")
            baris.append(f"Berat      : {order['berat']} kg")
            baris.append(f"Total      : {rupiah(order['total'])}")
            baris.append(f"Pembayaran : {t['status']}")
            baris.append(f"Sisa Tagihan: {rupiah(t['sisa'])}")
            baris.append("-----------------------------------")

    total_pesanan = len(transaksi)
    jumlah_lunas = sum(1 for t in transaksi if t["status"] == "Lunas")
    jumlah_belum_lunas = total_pesanan - jumlah_lunas
    total_pendapatan = sum(t["total_bayar"] for t in transaksi)
    total_sisa = sum(t["sisa"] for t in transaksi)

    baris.append("")
    baris.append("RINGKASAN LAPORAN")
    baris.append("-----------------------------------")
    baris.append(f"Total Pesanan       : {total_pesanan}")
    baris.append(f"Pesanan Lunas       : {jumlah_lunas}")
    baris.append(f"Belum Lunas         : {jumlah_belum_lunas}")
    baris.append(f"Total Pendapatan    : {rupiah(total_pendapatan)}")
    baris.append(f"Total Sisa Tagihan  : {rupiah(total_sisa)}")
    baris.append("===================================")
    return baris


# Menyimpan laporan ke file .txt (nama file memakai tanggal & jam)
def simpan_laporan(baris):
    nama_file = "laporan_" + datetime.now().strftime("%Y-%M-%D_%H%M%S") + ".txt"
    with open(nama_file, "wj", encoding="utf-8") as file:
        file.write("\n".join(baris) + "\n")
    print(f"\nLaporan berhasil disimpan ke file: {nama_file}")


def cetak(baris):
    print("\n".join(baris))


# Menu utama laporan
def tampilkan_laporan():
    laporan_terakhir = None  # laporan yang terakhir ditampilkan

    while True:
        transaksi = siapkan_transaksi()  # dimuat ulang agar data selalu terbaru

        print("\n========== MENU LAPORAN ==========")
        print("1. Tampilkan semua transaksi")
        print("2. Tampilkan yang belum lunas")
        print("3. Cari berdasarkan nama pelanggan")
        print("4. Ringkasan saja")
        print("5. Simpan laporan terakhir ke file .txt")
        print("0. Keluar")
        print("==================================")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            laporan_terakhir = bangun_laporan(transaksi, "SEMUA TRANSAKSI")
            cetak(laporan_terakhir)

        elif pilihan == "2":
            belum_lunas = [t for t in transaksi if t["status"] != "Lunas"]
            laporan_terakhir = bangun_laporan(belum_lunas, "BELUM LUNAS")
            cetak(laporan_terakhir)

        elif pilihan == "3":
            kata_kunci = input("Masukkan nama pelanggan: ").strip().lower()
            if kata_kunci == "":
                print("Nama tidak boleh kosong.")
                continue
            hasil = [
                t for t in transaksi
                if kata_kunci in str(t["order"]["nama_pelanggan"]).lower()
            ]
            laporan_terakhir = bangun_laporan(hasil, f"PENCARIAN: {kata_kunci}")
            cetak(laporan_terakhir)

        elif pilihan == "4":
            laporan_terakhir = bangun_laporan(
                transaksi, "RINGKASAN", tampilkan_detail=False
            )
            cetak(laporan_terakhir)

        elif pilihan == "5":
            if laporan_terakhir is None:
                laporan_terakhir = bangun_laporan(transaksi, "SEMUA TRANSAKSI")
            simpan_laporan(laporan_terakhir)

        elif pilihan == "0":
            print("Keluar dari menu laporan.")
            break

        else:
            print("Pilihan tidak valid, masukkan angka 0-5.")


if __name__ == "__main__":
    tampilkan_laporan()