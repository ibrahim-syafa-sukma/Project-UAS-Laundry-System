import json
import os
from datetime import datetime
from order import baca_order, simpan_order

DEFAULT_FILE = "payments.json"


def muat_data_pembayaran(nama_file=DEFAULT_FILE):
    """Membaca data transaksi pembayaran dari file JSON."""
    if not os.path.exists(nama_file):
        return []
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        return []


def simpan_data_pembayaran(daftar_transaksi, nama_file=DEFAULT_FILE):
    """Menyimpan daftar transaksi pembayaran ke dalam file JSON."""
    try:
        with open(nama_file, "w", encoding="utf-8") as file:
            json.dump(daftar_transaksi, file, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"[Error] Gagal menyimpan data: {e}")
        return False


def input_angka_valid(pesan, minimal=0.0):
    """Memastikan input pengguna berupa angka valid."""
    while True:
        try:
            nilai = float(input(pesan).strip().replace(",", "."))
            if nilai < minimal:
                print(f"[Error] Nilai minimal adalah {minimal}.")
                continue
            return nilai
        except ValueError:
            print("[Error] Masukkan angka yang valid!")


def perbarui_status_order(id_order, status_baru):
    """Memperbarui status order di orders.json secara otomatis saat lunas."""
    daftar_order = baca_order()
    for order in daftar_order:
        if order["id"] == id_order:
            order["status"] = status_baru
            simpan_order(daftar_order)
            break


def tampilkan_struk(trx):
    """Menampilkan struk pembayaran lengkap dengan rincian order."""
    print("\n" + "=" * 46)
    print("               STRUK PEMBAYARAN               ")
    print("=" * 46)
    print(f"ID Transaksi  : {trx['id_transaksi']}")
    print(f"ID Order      : {trx.get('id_order', '-')}")
    print(f"Pelanggan     : {trx['nama_pelanggan']}")
    print(f"Layanan       : {trx.get('layanan', '-')} ({trx.get('berat_kg', 0)} kg)")
    print("-" * 46)
    print(f"Total Tagihan : Rp {trx['total_tagihan']:,.0f}")
    print(f"Total Dibayar : Rp {trx['total_dibayar']:,.0f}")
    print(f"Sisa Tagihan  : Rp {trx['sisa_tagihan']:,.0f}")
    print(f"Status        : {trx['status']}")
    print("-" * 46)
    print("Riwayat Pembayaran:")
    for idx, item in enumerate(trx["riwayat_pembayaran"], start=1):
        print(f"  {idx}. [{item['tanggal']}] {item['jenis']} - Rp {item['nominal']:,.0f}")
    print("=" * 46 + "\n")


def fitur_proses_pembayaran(nama_file=DEFAULT_FILE):
    """FITUR 1: Mengambil data dari Order berdasarkan ID, lalu memproses bayar (DP / Lunas)."""
    print("\n=== PROSES PEMBAYARAN ORDER ===")
    daftar_order = baca_order()
    daftar_payment = muat_data_pembayaran(nama_file)

    if not daftar_order:
        print("[Info] Belum ada data order di sistem.\n")
        return

    print("Daftar Order Tersedia:")
    for o in daftar_order:
        print(f"- ID: {o['id']} | {o['nama_pelanggan']} | {o['layanan']} | Total: Rp {o['total']:,.0f} | Status: {o['status']}")

    id_order = input("\nMasukkan ID Order: ").strip()
    if id_order.isdigit():
        id_order = id_order.zfill(3)

    order_ditemukan = next((o for o in daftar_order if o["id"] == id_order), None)
    if not order_ditemukan:
        print(f"[Error] Order dengan ID '{id_order}' tidak ditemukan.\n")
        return

    # Menggunakan .get("id_order") agar aman meskipun ada data lama di payments.json
    trx_existing = next((p for p in daftar_payment if p.get("id_order") == id_order), None)

    if trx_existing and trx_existing["status"] == "LUNAS":
        print("[Info] Order ini sudah berstatus LUNAS.")
        tampilkan_struk(trx_existing)
        return

    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")

    if not trx_existing:
        total_tagihan = float(order_ditemukan["total"])
        print(f"\nPelanggan     : {order_ditemukan['nama_pelanggan']}")
        print(f"Layanan       : {order_ditemukan['layanan']} ({order_ditemukan['berat_kg']} kg)")
        print(f"Total Tagihan : Rp {total_tagihan:,.0f}")

        bayar = input_angka_valid("Masukkan Nominal Bayar (DP / Lunas): Rp ", minimal=1)
        if bayar > total_tagihan:
            print(f"[Error] Nominal bayar melebihi total tagihan (Rp {total_tagihan:,.0f}).\n")
            return

        sisa = round(total_tagihan - bayar, 2)
        status_bayar = "LUNAS" if sisa == 0 else "DP (UANG MUKA)"

        transaksi_baru = {
            "id_transaksi": f"TRX-{len(daftar_payment) + 1:04d}",
            "id_order": order_ditemukan["id"],
            "nama_pelanggan": order_ditemukan["nama_pelanggan"],
            "layanan": order_ditemukan["layanan"],
            "berat_kg": order_ditemukan["berat_kg"],
            "total_tagihan": total_tagihan,
            "total_dibayar": bayar,
            "sisa_tagihan": sisa,
            "status": status_bayar,
            "riwayat_pembayaran": [
                {
                    "tanggal": waktu_sekarang,
                    "jenis": "Pelunasan Awal" if sisa == 0 else "Uang Muka (DP)",
                    "nominal": bayar
                }
            ]
        }

        daftar_payment.append(transaksi_baru)
        simpan_data_pembayaran(daftar_payment, nama_file)

        if sisa == 0:
            perbarui_status_order(id_order, "Selesai / Lunas")

        print("\n[Sukses] Pembayaran berhasil diproses!")
        tampilkan_struk(transaksi_baru)

    else:
        sisa_sebelumnya = trx_existing["sisa_tagihan"]
        print(f"\n[Info] Order ini memiliki catatan DP sebelumnya.")
        print(f"Sudah Dibayar : Rp {trx_existing['total_dibayar']:,.0f}")
        print(f"Sisa Tagihan  : Rp {sisa_sebelumnya:,.0f}")

        bayar = input_angka_valid("Masukkan Nominal Pelunasan: Rp ", minimal=1)
        if bayar > sisa_sebelumnya:
            print(f"[Error] Nominal melebihi sisa tagihan (Rp {sisa_sebelumnya:,.0f}).\n")
            return

        trx_existing["total_dibayar"] = round(trx_existing["total_dibayar"] + bayar, 2)
        trx_existing["sisa_tagihan"] = round(trx_existing["total_tagihan"] - trx_existing["total_dibayar"], 2)
        trx_existing["status"] = "LUNAS" if trx_existing["sisa_tagihan"] == 0 else "DP (UANG MUKA)"
        trx_existing["riwayat_pembayaran"].append({
            "tanggal": waktu_sekarang,
            "jenis": "Pelunasan" if trx_existing["sisa_tagihan"] == 0 else "Cicilan DP",
            "nominal": bayar
        })

        simpan_data_pembayaran(daftar_payment, nama_file)

        if trx_existing["sisa_tagihan"] == 0:
            perbarui_status_order(id_order, "Selesai / Lunas")

        print("\n[Sukses] Pelunasan berhasil diperbarui!")
        tampilkan_struk(trx_existing)


def fitur_cetak_struk(nama_file=DEFAULT_FILE):
    """FITUR 2: Mencari dan mencetak ulang struk berdasarkan ID Order atau ID Transaksi."""
    print("\n=== CETAK / LIHAT STRUK PEMBAYARAN ===")
    daftar_payment = muat_data_pembayaran(nama_file)

    if not daftar_payment:
        print("[Info] Belum ada riwayat pembayaran tersimpan.\n")
        return

    print("Daftar Riwayat Transaksi:")
    for p in daftar_payment:
        print(f"- {p['id_transaksi']} (Order: {p.get('id_order', '-')}) | {p['nama_pelanggan']} | Status: {p['status']}")

    kata_kunci = input("\nMasukkan ID Order (misal: 001) atau ID Transaksi (misal: TRX-0001): ").strip()
    if kata_kunci.isdigit():
        kata_kunci = kata_kunci.zfill(3)

    trx = next(
        (p for p in daftar_payment if p.get("id_order") == kata_kunci or p["id_transaksi"].lower() == kata_kunci.lower()),
        None
    )

    if not trx:
        print(f"[Error] Data pembayaran untuk '{kata_kunci}' tidak ditemukan.\n")
        return

    tampilkan_struk(trx)


def payment_menu(nama_file=DEFAULT_FILE):
    """Menu utama modul Payment (dapat dipanggil dari main.py)."""
    while True:
        print("\n================================")
        print("       PAYMENT MANAGEMENT       ")
        print("================================")
        print("1. Proses Pembayaran (via ID Order)")
        print("2. Lihat / Cetak Struk Pembayaran")
        print("0. Kembali ke Menu Utama")
        print("================================")
        pilihan = input("Pilih Menu: ").strip()

        if pilihan == "1":
            fitur_proses_pembayaran(nama_file)
        elif pilihan == "2":
            fitur_cetak_struk(nama_file)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    payment_menu()