from termcolor import colored
import os
import time

while True:

    os.system("clear")
    os.system("figlet -f big JACKY | lolcat")
    print("\033[1;32m")
    os.system("echo 'WELCOME TO JACKY TOOLS' | lolcat")

    print("\033[92m")
    print("================================")
    print("         JACKY TOOLS")
    print("================================")
    print("1. Matrix")
    print("2. Scanner")
    print("3. Login")
    print("4. Password Generator")
    print("5. Exit")
    print("================================")
  

    pilih = input("Pilih menu: ")

    if pilih == "1":
        os.system("python matrix.py")

    elif pilih == "2":
        os.system("python scanner.py")

    elif pilih == "3":
        os.system("python hacker_login.py")

    elif pilih == "4":
        os.system("python password_generator.py")

    elif pilih == "5":
         print("Keluar...")
         break
