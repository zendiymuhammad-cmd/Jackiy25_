print("=== MENU ===")
print("1. Halo")
print("2. Kalkulator")

pilihan = input("Pilih menu: ")

if pilihan == "1":
    print("Halo Jackiy25")

elif pilihan == "2":
    angka1 = int(input("Angka pertama: "))
    angka2 = int(input("Angka kedua: "))
    print("Hasil =", angka1 + angka2)

else:
    print("Menu tidak ada")
