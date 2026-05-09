import random
import string

panjang = int(input("Panjang password: "))

karakter = string.ascii_letters + string.digits + string.punctuation

password = "".join(random.choice(karakter) for i in range(panjang))

print("Password:", password)
