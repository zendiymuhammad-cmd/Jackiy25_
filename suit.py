import random

while True:
    print("\n=== BATU GUNTING KERTAS ===")
    print("1. Batu")
    print("2. Gunting")
    print("3. Kertas")
    print("4. Keluar")

    pilih = input("Pilih: ")

    bot = random.choice(["1", "2", "3"])

    if pilih == "4":
        print("Game selesai")
        break

    if pilih == bot:
        print("Seri!")

    elif (
        (pilih == "1" and bot == "2") or
        (pilih == "2" and bot == "3") or
        (pilih == "3" and bot == "1")
    ):
        print("Kamu menang!")

    else:
        print("Bot menang!")

    print("Pilihan bot:", bot)
