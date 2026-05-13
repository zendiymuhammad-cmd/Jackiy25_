import os

while True:
    os.system("clear")

    print("=== JACKY TOOLS ===")
    print("1. Scanner")
    print("2. Password Generator")
    print("3. Kalkulator")
    print("4. Exit")

    pilih = input("Pilih: ")

    if pilih == "1":
        os.system("python scanner.py")

    elif pilih == "2":
        os.system("python password_generator.py")

    elif pilih == "3":
        os.system("python kalkulator.py")

    elif pilih == "4":
        print("Keluar...")
        break

    else:
        print("Menu tidak ada")
