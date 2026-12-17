from datetime import datetime

from customer import baca_data as baca_pelanggan
from order import baca_order
from payment import muat_data_pembayaran


def rupiah(angka):
    try:
        return "Rp " + f"{float(angka):,.0f}".replace(",", ".")
    except (TypeError, ValueError):
        return f"Rp {angka}"


def cari_no_hp(id_pelanggan, data_pelanggan):
    for pelanggan in data_pelanggan:
        if pelanggan["id"] == id_pelanggan:
            return pelanggan["no_hp"]
    return "-"



def siapkan_transaksi():
    pesanan = baca_order()                
    pembayaran = muat_data_pembayaran()    
    pelanggan = baca_pelanggan()           
    hasil = []

    for order in pesanan:
        id_pesanan = order["id"]
        status_bayar = "Belum Bayar"
        total_bayar = 0
        sisa = float(order["total"])

        for payment in pembayaran:
            if payment.get("id_order") == id_pesanan:
                total_bayar = payment["total_dibayar"]
                sisa = payment["sisa_tagihan"]
                if payment["status"] == "LUNAS":
                    status_bayar = "Lunas"
                else:
                    status_bayar = "DP (Uang Muka)"

        hasil.append({
            "order": order,
            "no_hp": cari_no_hp(order.get("id_pelanggan"), pelanggan),
            "status": status_bayar,
            "total_bayar": total_bayar,
            "sisa": sisa,
        })

    return hasil


def bangun_laporan(transaksi, judul, tampilkan_detail=True):
    baris = []
    baris.append("")
    baris.append("===================================")
    baris.append("       LAPORAN TRANSAKSI LAUNDRY")
    baris.append(f"       {judul}")
    baris.append("===================================")
    baris.append("Dibuat pada: " + datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    if len(transaksi) == 0:
        baris.append("Tidak ada transaksi.")
        return baris

    if tampilkan_detail:
        baris.append("")
        baris.append("DAFTAR TRANSAKSI")
        baris.append("-----------------------------------")
        for t in transaksi:
            order = t["order"]
            baris.append(f"ID Pesanan   : {order['id']}")
            baris.append(f"ID Pelanggan : {order.get('id_pelanggan', '-')}")
            baris.append(f"Pelanggan    : {order['nama_pelanggan']}")
            baris.append(f"No. HP       : {t['no_hp']}")
            baris.append(f"Layanan      : {order['layanan']}")
            baris.append(f"Berat        : {order['berat_kg']} kg")
            baris.append(f"Total        : {rupiah(order['total'])}")
            baris.append(f"Pembayaran   : {t['status']}")
            baris.append(f"Sisa Tagihan : {rupiah(t['sisa'])}")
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


def simpan_laporan(baris):
    nama_file = "laporan_" + datetime.now().strftime("%Y-%m-%d_%H%M%S") + ".txt"
    with open(nama_file, "w", encoding="utf-8") as file:
        file.write("\n".join(baris) + "\n")
    print(f"\nLaporan berhasil disimpan ke file: {nama_file}")


def cetak(baris):
    print("\n".join(baris))


def tampilkan_laporan():
    laporan_terakhir = None  

    while True:
        transaksi = siapkan_transaksi()  # dimuat ulang agar data selalu terbaru

        print("\n========== MENU LAPORAN ==========")
        print("1. Tampilkan semua transaksi")
        print("2. Tampilkan yang belum lunas")
        print("3. Cari berdasarkan nama pelanggan")
        print("4. Ringkasan saja")
        print("5. Simpan laporan terakhir ke file .txt")
        print("0. Kembali ke Menu Utama")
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
            print("Kembali ke menu utama.")
            break

        else:
            print("Pilihan tidak valid, masukkan angka 0-5.")


if __name__ == "__main__":
    tampilkan_laporan()
