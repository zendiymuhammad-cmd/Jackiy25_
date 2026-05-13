import socket
import time
import os
from colorama import Fore, init

init()

os.system("clear")

banner = f"""{Fore.GREEN}

██╗ █████╗  ██████╗██╗  ██╗██╗   ██╗
██║██╔══██╗██╔════╝██║ ██╔╝╚██╗ ██╔╝
██║███████║██║     █████╔╝  ╚████╔╝
██║██╔══██║██║     ██╔═██╗   ╚██╔╝
██║██║  ██║╚██████╗██║  ██╗   ██║
╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝   ╚═╝

======== JACKY SCANNER ========
"""

print(banner)

target = input(Fore.CYAN + "Masukkan IP target: ")

print(Fore.YELLOW + "\n[+] Scanning dimulai...\n")

open_ports = []

for port in range(1, 9001):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)

    result = s.connect_ex((target, port))

    if result == 0:
        print(Fore.GREEN + f"[OPEN] Port {port}")
        open_ports.append(port)

    s.close()

print(Fore.RED + "\n===== HASIL SCAN =====")

if len(open_ports) == 0:
    print("Tidak ada port terbuka")
else:
    print(Fore.GREEN + f"Total port terbuka: {len(open_ports)}")

print(Fore.CYAN + "\nScan selesai")
