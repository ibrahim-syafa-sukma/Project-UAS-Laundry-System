
    # Data order laundry
nama_pelanggan = "Surya"
layanan = "cuci_komplit"   # pilihan: "cuci_komplit", "cuci_kering", "setrika"
berat_kg = 5.5
is_member = True           # True untuk member, False untuk non-member
is_express = True          # True untuk layanan express (+Rp 10.000), False untuk reguler

print("=== PROSES ORDER LAUNDRY ===")

# 1. Menentukan harga per kg menggunakan if / elif / else
if layanan == "cuci_komplit":
    harga_kg = 7000
    label_layanan = "Cuci Komplit"
    hari_proses = 2
elif layanan == "cuci_kering":
    harga_kg = 5000
    label_layanan = "Cuci Kering"
    hari_proses = 2
elif layanan == "setrika":
    harga_kg = 4500
    label_layanan = "Setrika Saja"
    hari_proses = 1
else:
    print("Layanan tidak dikenal, memakai Cuci Komplit.")
    harga_kg = 7000
    label_layanan = "Cuci Komplit"
    hari_proses = 2

# 2. Validasi berat cucian
if berat_kg <= 0:
    print("Berat tidak valid, diatur ke 1 kg.")
    berat_kg = 1.0

biaya_cucian = harga_kg * berat_kg

# 3. Cek biaya antar-jemput dengan if / else
if berat_kg >= 5:
    ongkir = 0
    status_ongkir = "Gratis (berat minimal 5 kg)"
else:
    ongkir = 5000
    status_ongkir = "Rp 5.000"

# 4. Cek diskon member dengan if / else
if is_member:
    diskon = 5000
    status_member = "Member (Diskon Rp 5.000)"
else:
    diskon = 0
    status_member = "Bukan Member"

# 5. Fitur baru: Layanan Express (biaya tambahan & percepatan proses)
if is_express:
    biaya_express = 10000
    status_express = "Express (+Rp 10.000)"
    if hari_proses > 1:
        hari_proses -= 1
else:
    biaya_express = 0
    status_express = "Reguler (Rp 0)"

total_bayar = biaya_cucian + ongkir + biaya_express - diskon

# 6. Mencetak hasil order dengan print()
print("\n--- STRUK ORDER LAUNDRY ---")
print("Nama Pelanggan :", nama_pelanggan)
print("Status         :", status_member)
print("Layanan        :", label_layanan, f"(Rp {harga_kg}/kg)")
print("Mode Proses    :", status_express)
print("Estimasi Jadi  :", hari_proses, "hari")
print("Berat Cucian   :", berat_kg, "kg")
print("Biaya Cucian   : Rp", int(biaya_cucian))
print("Antar-Jemput   :", status_ongkir)
print("Biaya Express  : Rp", biaya_express)
print("Diskon         : Rp", diskon)
print("---------------------------")
print("Total Bayar    : Rp", int(total_bayar))
print("---------------------------")