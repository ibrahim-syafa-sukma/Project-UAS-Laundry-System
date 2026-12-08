import json
import os
from datetime import datetime

DEFAULT_FILE = "payments.json"


def muat_data_pembayaran(nama_file=DEFAULT_FILE):
    """Membaca data transaksi dari file JSON. Mengembalikan list kosong jika file belum ada."""
    if not os.path.exists(nama_file):
        return []
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError) as e:
        print(f"[Peringatan] Gagal membaca file JSON ({e}). Memulai dengan data kosong.")
        return []


def simpan_data_pembayaran(daftar_transaksi, nama_file=DEFAULT_FILE):
    """Menyimpan list dictionary transaksi ke dalam file JSON."""
    try:
        with open(nama_file, "w", encoding="utf-8") as file:
            json.dump(daftar_transaksi, file, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"[Error] Gagal menyimpan data ke file: {e}")
        return False



def hitung_total_pembayaran(harga_dasar, pajak_persen=0.0, diskon=0.0):
    """Menghitung total akhir setelah dikurangi diskon dan ditambah pajak."""
    if harga_dasar < 0 or pajak_persen < 0 or diskon < 0:
        raise ValueError("Harga, pajak, dan diskon tidak boleh bernilai negatif.")
    
    subtotal = max(0.0, harga_dasar - diskon)
    nilai_pajak = subtotal * (pajak_persen / 100.0)
    total_akhir = subtotal + nilai_pajak
    return round(total_akhir, 2)


def buat_id_transaksi(daftar_transaksi):
    """Membuat ID transaksi unik berurutan (contoh: TRX-0001)."""
    nomor = len(daftar_transaksi) + 1
    return f"TRX-{nomor:04d}"


def cari_transaksi(daftar_transaksi, id_transaksi):
    """Mencari dictionary transaksi berdasarkan ID."""
    for trx in daftar_transaksi:
        if trx.get("id_transaksi", "").upper() == id_transaksi.strip().upper():
            return trx
    return None



def catat_pembayaran_baru(nama_pelanggan, deskripsi, total_tagihan, jumlah_bayar, nama_file=DEFAULT_FILE):
    """
    Mencatat transaksi baru (mendukung Uang Muka / DP maupun Lunas langsung)
    dan menyimpannya ke file JSON.
    """
    if not nama_pelanggan.strip():
        raise ValueError("Nama pelanggan tidak boleh kosong.")
    if total_tagihan <= 0:
        raise ValueError("Total tagihan harus lebih dari 0.")
    if jumlah_bayar <= 0 or jumlah_bayar > total_tagihan:
        raise ValueError("Jumlah bayar harus lebih dari 0 dan tidak boleh melebihi total tagihan.")

    daftar_transaksi = muat_data_pembayaran(nama_file)
    sisa_tagihan = round(total_tagihan - jumlah_bayar, 2)
    status = "LUNAS" if sisa_tagihan == 0 else "DP (UANG MUKA)"
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    transaksi_baru = {
        "id_transaksi": buat_id_transaksi(daftar_transaksi),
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
    """Mencatat pembayaran lanjutan atau pelunasan untuk transaksi berstatus DP."""
    daftar_transaksi = muat_data_pembayaran(nama_file)
    transaksi = cari_transaksi(daftar_transaksi, id_transaksi)

    if not transaksi:
        raise LookupError(f"Transaksi dengan ID '{id_transaksi}' tidak ditemukan.")
    if transaksi["status"] == "LUNAS":
        raise ValueError("Transaksi ini sudah berstatus LUNAS.")
    if jumlah_bayar <= 0 or jumlah_bayar > transaksi["sisa_tagihan"]:
        raise ValueError(
            f"Nominal pembayaran harus antara Rp1 hingga Rp{transaksi['sisa_tagihan']:,.2f}."
        )

    transaksi["total_dibayar"] = round(transaksi["total_dibayar"] + jumlah_bayar, 2)
    transaksi["sisa_tagihan"] = round(transaksi["total_tagihan"] - transaksi["total_dibayar"], 2)
    transaksi["status"] = "LUNAS" if transaksi["sisa_tagihan"] == 0 else "DP (UANG MUKA)"

    transaksi["riwayat_pembayaran"].append({
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "jenis": "Pelunasan" if transaksi["sisa_tagihan"] == 0 else "Cicilan / Tambahan DP",
        "nominal": round(jumlah_bayar, 2)
    })

    simpan_data_pembayaran(daftar_transaksi, nama_file)
    return transaksi



def tampilkan_detail_transaksi(transaksi):
    """Menampilkan rincian lengkap satu transaksi ke terminal."""
    print("\n" + "=" * 48)
    print(f"DETAIL TRANSAKSI : {transaksi['id_transaksi']}")
    print("=" * 48)
    print(f"Pelanggan        : {transaksi['nama_pelanggan']}")
    print(f"Keterangan       : {transaksi['deskripsi']}")
    print(f"Status           : {transaksi['status']}")
    print("-" * 48)
    print(f"Total Tagihan    : Rp {transaksi['total_tagihan']:,.2f}")
    print(f"Total Dibayar    : Rp {transaksi['total_dibayar']:,.2f}")
    print(f"Sisa Tagihan     : Rp {transaksi['sisa_tagihan']:,.2f}")
    print("-" * 48)
    print("Riwayat Pembayaran:")
    for idx, item in enumerate(transaksi["riwayat_pembayaran"], start=1):
        print(f"  {idx}. [{item['tanggal']}] {item['jenis']} - Rp {item['nominal']:,.2f}")
    print("=" * 48 + "\n")


def tampilkan_semua_transaksi(nama_file=DEFAULT_FILE):
    """Menampilkan ringkasan seluruh transaksi yang tersimpan."""
    daftar = muat_data_pembayaran(nama_file)
    if not daftar:
        print("\n[Info] Belum ada data transaksi tersimpan.\n")
        return

    print("\n" + "=" * 76)
    print(f"{'ID':<10} | {'Pelanggan':<18} | {'Total':>13} | {'Sisa':>13} | {'Status':<14}")
    print("-" * 76)
    for trx in daftar:
        print(
            f"{trx['id_transaksi']:<10} | "
            f"{trx['nama_pelanggan'][:18]:<18} | "
            f"{trx['total_tagihan']:>13,.0f} | "
            f"{trx['sisa_tagihan']:>13,.0f} | "
            f"{trx['status']:<14}"
        )
    print("=" * 76 + "\n")


def input_angka_valid(pesan, minimal=0.0):
    """Memastikan input pengguna berupa angka valid sesuai batas minimum."""
    while True:
        try:
            nilai = float(input(pesan))
            if nilai < minimal:
                print(f"[Error] Nilai tidak boleh kurang dari {minimal}.")
                continue
            return nilai
        except ValueError:
            print("[Error] Input tidak valid! Masukkan angka yang benar.")


def jalankan_menu_pembayaran(nama_file=DEFAULT_FILE):
    """Antarmuka CLI interaktif untuk modul pembayaran (dapat dipanggil dari main.py)."""
    while True:
        print("=== SISTEM MANAJEMEN PEMBAYARAN ===")
        print("1. Catat Pembayaran Baru (DP / Lunas)")
        print("2. Proses Pelunasan Tagihan")
        print("3. Lihat Detail Transaksi (berdasarkan ID)")
        print("4. Lihat Semua Daftar Transaksi")
        print("5. Batalkan Transaksi")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-5): ").strip()

        if pilihan == "1":
            try:
                nama = input("Nama Pelanggan       : ").strip()
                if not nama:
                    print("[Error] Nama pelanggan wajib diisi.\n")
                    continue
                deskripsi = input("Deskripsi Pesanan    : ").strip()
                harga = input_angka_valid("Harga Dasar (Rp)     : ", minimal=1)
                diskon = input_angka_valid("Diskon (Rp)          : ", minimal=0)
                pajak = input_angka_valid("Pajak (%)            : ", minimal=0)

                total = hitung_total_pembayaran(harga, pajak, diskon)
                print(f"--> Total yang harus dibayar: Rp {total:,.2f}")

                bayar = input_angka_valid("Nominal Bayar (DP/Lunas): ", minimal=1)
                hasil = catat_pembayaran_baru(nama, deskripsi, total, bayar, nama_file)
                print("[Sukses] Pembayaran berhasil dicatat!")
                tampilkan_detail_transaksi(hasil)
            except ValueError as e:
                print(f"[Error] {e}\n")

        elif pilihan == "2":
            tampilkan_semua_transaksi(nama_file)
            id_trx = input("Masukkan ID Transaksi yang akan dilunasi: ").strip()
            daftar = muat_data_pembayaran(nama_file)
            trx = cari_transaksi(daftar, id_trx)

            if not trx:
                print(f"[Error] ID Transaksi '{id_trx}' tidak ditemukan.\n")
                continue
            if trx["status"] == "LUNAS":
                print("[Info] Transaksi tersebut sudah LUNAS.\n")
                continue

            print(f"Sisa tagihan saat ini: Rp {trx['sisa_tagihan']:,.2f}")
            bayar = input_angka_valid("Masukkan nominal pelunasan: ", minimal=1)
            try:
                hasil = proses_pelunasan(id_trx, bayar, nama_file)
                print("[Sukses] Pembayaran berhasil diperbarui!")
                tampilkan_detail_transaksi(hasil)
            except (ValueError, LookupError) as e:
                print(f"[Error] {e}\n")

        elif pilihan == "3":
            id_trx = input("Masukkan ID Transaksi (contoh: TRX-0001): ").strip()
            daftar = muat_data_pembayaran(nama_file)
            trx = cari_transaksi(daftar, id_trx)
            if trx:
                tampilkan_detail_transaksi(trx)
            else:
                print(f"[Error] Transaksi '{id_trx}' tidak ditemukan.\n")

        elif pilihan == "4":
            tampilkan_semua_transaksi(nama_file)

        elif pilihan == "5":
            id_trx = input("Masukkan ID Transaksi yang akan dibatalkan: ").strip()
            alasan = input("Alasan pembatalan (opsional): ").strip()
            try:
                hasil = batalkan_transaksi(id_trx, alasan, nama_file)
                print("[Sukses] Transaksi berhasil dibatalkan.")
                tampilkan_detail_transaksi(hasil)
            except (ValueError, LookupError) as e:
                print(f"[Error] {e}\n")

        elif pilihan == "0":
            print("Keluar dari menu pembayaran.")
            break

        else:
            print("[Error] Pilihan tidak tersedia. Silakan pilih 0-5.\n")

        

def batalkan_transaksi(id_transaksi, alasan, nama_file=DEFAULT_FILE):
    """Mengubah status transaksi menjadi DIBATALKAN tanpa menghapus riwayat JSON."""
    daftar_transaksi = muat_data_pembayaran(nama_file)
    transaksi = cari_transaksi(daftar_transaksi, id_transaksi)

    if not transaksi:
        raise LookupError(f"Transaksi '{id_transaksi}' tidak ditemukan.")
    if transaksi["status"] == "DIBATALKAN":
        raise ValueError("Transaksi ini sudah dibatalkan sebelumnya.")

    transaksi["status"] = "DIBATALKAN"
    transaksi["sisa_tagihan"] = 0.0
    transaksi["riwayat_pembayaran"].append({
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "jenis": f"Pembatalan ({alasan.strip() or 'Tanpa keterangan'})",
        "nominal": 0.0
    })

    simpan_data_pembayaran(daftar_transaksi, nama_file)
    return transaksi

if __name__ == "__main__":
    jalankan_menu_pembayaran()

    