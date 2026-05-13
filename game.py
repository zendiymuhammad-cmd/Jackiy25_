while True:
    print("\n=== GAME MENU ===")
    print("1. Halo")
    print("2. Tebak angka")
    print("3. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        print("Halo Jackiy25")

    elif pilih == "2":
        angka = input("Tebak angka rahasia: ")

        if angka == "7":
            print("Benar!")
        else:
            print("Salah!")

    elif pilih == "3":
        print("Program selesai")
        break

    else:
        print("Menu tidak ada")
