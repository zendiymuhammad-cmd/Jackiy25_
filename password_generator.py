import random

huruf = "abcdefghijklmnopqrstuvwxyz"
angka = "1234567890"
simbol = "!@#$%"

gabung = huruf + angka + simbol

password = ""

for i in range(8):
    password += random.choice(gabung)

print("Password:", password)
