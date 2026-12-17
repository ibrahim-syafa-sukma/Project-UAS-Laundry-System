from customer import customer_menu
from order import order_menu
from payment import payment_menu
from report import tampilkan_laporan


def main():
    while True:
        print("\n================================")
        print("     SISTEM MANAJEMEN LAUNDRY")
        print("================================")
        print("1. Customer")
        print("2. Order")
        print("3. Payment")
        print("4. Report")
        print("0. Keluar")
        print("================================")
        pilihan = input("Pilih Menu: ").strip()

        if pilihan == "1":
            customer_menu()
        elif pilihan == "2":
            order_menu()
        elif pilihan == "3":
            payment_menu()
        elif pilihan == "4":
            tampilkan_laporan()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()
