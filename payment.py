import json
import os
from datetime import datetime

DEFAULT_FILE = "payments.json"


def muat_data_pembayaran(nama_file=DEFAULT_FILE):
    """Membaca data transaksi dari file JSON."""
    if not os.path.exists(nama_file):
        return []
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        return []


def simpan_data_pembayaran(daftar_transaksi, nama_file=DEFAULT_FILE):
    """Menyimpan daftar transaksi ke dalam file JSON."""
    try:
        with open(nama_file, "w", encoding="utf-8") as file:
            json.dump(daftar_transaksi, file, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"[Error] Gagal menyimpan data: {e}")
        return False


def hitung_total_pembayaran(harga_dasar, pajak_persen=0.0, diskon=0.0):
    """Menghitung total akhir setelah diskon dan pajak."""
    if harga_dasar < 0 or pajak_persen < 0 or diskon < 0:
        raise ValueError("Harga, pajak, dan diskon tidak boleh negatif.")
    subtotal = max(0.0, harga_dasar - diskon)
    total_akhir = subtotal + (subtotal * (pajak_persen / 100.0))
    return round(total_akhir, 2)


def catat_pembayaran_baru(nama_pelanggan, deskripsi, total_tagihan, jumlah_bayar, nama_file=DEFAULT_FILE):
    """FITUR 1: Mencatat transaksi pembayaran baru (DP atau Lunas)."""
    if not nama_pelanggan.strip():
        raise ValueError("Nama pelanggan tidak boleh kosong.")
    if total_tagihan <= 0:
        raise ValueError("Total tagihan harus lebih dari 0.")
    if jumlah_bayar <= 0 or jumlah_bayar > total_tagihan:
        raise ValueError("Jumlah bayar harus lebih dari 0 dan tidak melebihi total tagihan.")

    daftar_transaksi = muat_data_pembayaran(nama_file)
    sisa_tagihan = round(total_tagihan - jumlah_bayar, 2)
    status = "LUNAS" if sisa_tagihan == 0 else "DP (UANG MUKA)"
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    transaksi_baru = {
        "id_transaksi": f"TRX-{len(daftar_transaksi) + 1:04d}",
        "nama_pelanggan": nama_pelanggan.strip(),
        "deskripsi": deskripsi.strip() or "-",
        "total_tagihan": round(total_tagihan, 2),
        "total_dibayar": round(jumlah_bayar, 2),
        "sisa_tagihan": sisa_tagihan,
        "status": status,
        "riwayat_pembayaran": [
            {
                "tanggal": waktu_sekarang,
                "jenis": "Pelunasan Awal" if sisa_tagihan == 0 else "Uang Muka (DP)",
                "nominal": round(jumlah_bayar, 2)
            }
        ]
    }

    daftar_transaksi.append(transaksi_baru)
    simpan_data_pembayaran(daftar_transaksi, nama_file)
    return transaksi_baru


def proses_pelunasan(id_transaksi, jumlah_bayar, nama_file=DEFAULT_FILE):
    """FITUR 2: Memproses pembayaran sisa tagihan / pelunasan transaksi."""
    daftar_transaksi = muat_data_pembayaran(nama_file)
    trx = next((t for t in daftar_transaksi if t["id_transaksi"].lower() == id_transaksi.lower()), None)

    if not trx:
        raise LookupError(f"Transaksi '{id_transaksi}' tidak ditemukan.")
    if trx["status"] == "LUNAS":
        raise ValueError("Transaksi ini sudah LUNAS.")
    if jumlah_bayar <= 0 or jumlah_bayar > trx["sisa_tagihan"]:
        raise ValueError(f"Nominal bayar harus antara Rp 1 dan Rp {trx['sisa_tagihan']:,.2f}.")

    trx["total_dibayar"] = round(trx["total_dibayar"] + jumlah_bayar, 2)
    trx["sisa_tagihan"] = round(trx["total_tagihan"] - trx["total_dibayar"], 2)
    trx["status"] = "LUNAS" if trx["sisa_tagihan"] == 0 else "DP (UANG MUKA)"
    trx["riwayat_pembayaran"].append({
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "jenis": "Pelunasan" if trx["sisa_tagihan"] == 0 else "Cicilan DP",
        "nominal": round(jumlah_bayar, 2)
    })

    simpan_data_pembayaran(daftar_transaksi, nama_file)
    return trx


def tampilkan_struk(trx):
    """Menampilkan rincian transaksi setelah diproses."""
    print("\n" + "=" * 45)
    print(f"ID Transaksi  : {trx['id_transaksi']} ({trx['status']})")
    print(f"Pelanggan     : {trx['nama_pelanggan']} - {trx['deskripsi']}")
    print(f"Total Tagihan : Rp {trx['total_tagihan']:,.2f}")
    print(f"Sudah Dibayar : Rp {trx['total_dibayar']:,.2f}")
    print(f"Sisa Tagihan  : Rp {trx['sisa_tagihan']:,.2f}")
    print("=" * 45 + "\n")


def input_angka_valid(pesan, minimal=0.0):
    """Validasi input numerik dari pengguna."""
    while True:
        try:
            nilai = float(input(pesan))
            if nilai < minimal:
                print(f"[Error] Nilai minimal adalah {minimal}.")
                continue
            return nilai
        except ValueError:
            print("[Error] Masukkan angka yang valid.")


def jalankan_menu_pembayaran(nama_file=DEFAULT_FILE):
    """Antarmuka CLI dengan 2 fitur utama."""
    while True:
        print("=== SISTEM MANAJEMEN PEMBAYARAN ===")
        print("1. Catat Pembayaran Baru (DP / Lunas)")
        print("2. Proses Pelunasan Tagihan")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-2): ").strip()

        if pilihan == "1":
            try:
                nama = input("Nama Pelanggan          : ").strip()
                deskripsi = input("Deskripsi Pesanan       : ").strip()
                harga = input_angka_valid("Harga Dasar (Rp)        : ", minimal=1)
                diskon = input_angka_valid("Diskon (Rp)             : ", minimal=0)
                pajak = input_angka_valid("Pajak (%)               : ", minimal=0)

                total = hitung_total_pembayaran(harga, pajak, diskon)
                print(f"--> Total Tagihan: Rp {total:,.2f}")

                bayar = input_angka_valid("Nominal Bayar Sekarang  : ", minimal=1)
                hasil = catat_pembayaran_baru(nama, deskripsi, total, bayar, nama_file)
                print("[Sukses] Transaksi baru berhasil dicatat!")
                tampilkan_struk(hasil)
            except ValueError as e:
                print(f"[Error] {e}\n")

        elif pilihan == "2":
            daftar = muat_data_pembayaran(nama_file)
            belum_lunas = [t for t in daftar if t["status"] != "LUNAS"]

            if not belum_lunas:
                print("\n[Info] Tidak ada tagihan yang belum lunas.\n")
                continue

            print("\nDaftar Tagihan Belum Lunas:")
            for t in belum_lunas:
                print(f"- {t['id_transaksi']} | {t['nama_pelanggan']} | Sisa: Rp {t['sisa_tagihan']:,.2f}")

            id_trx = input("\nMasukkan ID Transaksi   : ").strip()
            bayar = input_angka_valid("Nominal Pelunasan (Rp)  : ", minimal=1)

            try:
                hasil = proses_pelunasan(id_trx, bayar, nama_file)
                print("[Sukses] Pelunasan berhasil diproses!")
                tampilkan_struk(hasil)
            except (ValueError, LookupError) as e:
                print(f"[Error] {e}\n")

        elif pilihan == "0":
            print("Sistem pembayaran ditutup.")
            break

        else:
            print("[Error] Pilihan tidak valid. Pilih 0, 1, atau 2.\n")


if __name__ == "__main__":
    jalankan_menu_pembayaran()