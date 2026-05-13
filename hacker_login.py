import os
import time
import getpass

os.system("clear")

print("\033[92m")
print("================================")
print("       JACKY SECURE LOGIN")
print("================================")

username = input("Username : ")
password = getpass.getpass("Password : ")

print("\nMemeriksa akses...")
time.sleep(2)

if username == "jacky" and password == "12345":
    print("\033[92mACCESS GRANTED")
else:
    print("\033[91mACCESS DENIED")
