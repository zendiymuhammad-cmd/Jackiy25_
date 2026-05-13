import os
import random
import time

os.system("clear")

chars = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for i in range(30):

    text = ""

    for j in range(50):
        text += random.choice(chars)

    print("\033[92m" + text)

    time.sleep(0.05)

print("\nACCESS GRANTED")
