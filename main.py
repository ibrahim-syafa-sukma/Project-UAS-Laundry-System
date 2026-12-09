# Data order laundry
nama_pelanggan = "Surya"
layanan = "cuci_komplit"   # pilihan: "cuci_komplit", "cuci_kering", "setrika"
berat_kg = 5.5
is_member = True           # True untuk member, False untuk non-member

print("=== PROSES ORDER LAUNDRY ===")

# 1. Menentukan harga per kg menggunakan if / elif / else
if layanan == "cuci_komplit":
    harga_kg = 7000
    label_layanan = "Cuci Komplit"
elif layanan == "cuci_kering":
    harga_kg = 5000
    label_layanan = "Cuci Kering"
elif layanan == "setrika":
    harga_kg = 4500
    label_layanan = "Setrika Saja"
else:
    print("Layanan tidak dikenal, memakai Cuci Komplit.")
    harga_kg = 7000
    label_layanan = "Cuci Komplit"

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

total_bayar = biaya_cucian + ongkir - diskon

# 5. Mencetak hasil order dengan print()
print("\n--- STRUK ORDER LAUNDRY ---")
print("Nama Pelanggan :", nama_pelanggan)
print("Status         :", status_member)
print("Layanan        :", label_layanan, f"(Rp {harga_kg}/kg)")
print("Berat Cucian   :", berat_kg, "kg")
print("Biaya Cucian   : Rp", int(biaya_cucian))
print("Antar-Jemput   :", status_ongkir)
print("Diskon         : Rp", diskon)
print("---------------------------")
print("Total Bayar    : Rp", int(total_bayar))
print("---------------------------")

if berat_kg >= 5:
    print
else:
    print