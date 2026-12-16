# Data order laundry
nama_pelanggan = "Surya"
layanan = "cuci_komplit"   
berat_kg = 5.5
is_member = True           
is_express = True          

print("=== PROSES ORDER LAUNDRY ===")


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


if berat_kg <= 0:
    print("Berat tidak valid, diatur ke 1 kg.")
    berat_kg = 1.0

biaya_cucian = harga_kg * berat_kg


if berat_kg >= 5:
    ongkir = 0
    status_ongkir = "Gratis (berat minimal 5 kg)"
else:
    ongkir = 5000
    status_ongkir = "Rp 5.000"

if is_member:
    diskon = 5000
    status_member = "Member (Diskon Rp 5.000)"
else:
    diskon = 0
    status_member = "Bukan Member"


if is_express:
    biaya_express = 10000
    status_express = "Express (+Rp 10.000)"
    if hari_proses > 1:
        hari_proses -= 1
else:
    biaya_express = 0
    status_express = "Reguler (Rp 0)"

total_bayar = biaya_cucian + ongkir + biaya_express - diskon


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