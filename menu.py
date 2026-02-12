import os
import time

def menu():
    os.system('clear')
    # Header XYANZ yang sudah benar
    print("\033[1;31m")
    print("  __  ____     _    _   _ _____ ")
    print("  \ \/ / \ \   / /  / \ | \ | |__  |")
    print("   \  /   \ \_/ /  / _ \|  \| | / / ")
    print("   /  \    \   /  / ___ \ |\  |/ /_ ")
    print("  /_/\_\    |_|  /_/   \_\_| \_|____|")
    print("      [ XYANZ PROJECT MENU V2 ]")
    print("\033[0m")
    print("1. Cek Info Sistem")
    print("2. WhatsApp Spammer")
    print("3. Track IP Saya (Security Check)")
    print("4. Bersihkan & Update Termux")
    print("5. Update Tools (GitHub)")
    print("0. Keluar")
    print("-" * 35)
    
    pilih = input("Pilih nomor Master: ")

    if pilih == '1':
        os.system('python info.py')
        input("\nTekan Enter...")
        menu()
    elif pilih == '2':
        os.system('python spamwa_v2.py')
        input("\nTekan Enter...")
        menu()
    elif pilih == '3':
        print("\033[1;32mMenarik data IP Master...\033[0m")
        os.system('curl ifconfig.me')
        print("\n")
        os.system('curl ip-api.com/line/?fields=continent,country,regionName,city,isp')
        input("\nTekan Enter...")
        menu()
    elif pilih == '4':
        print("Sabar ya Master, lagi bersih-bersih...")
        os.system('pkg update && pkg upgrade -y')
        print("Termux Master sudah seger lagi!")
        time.sleep(2)
        menu()
    elif pilih == '5':
        os.system('git pull')
        input("\nTekan Enter...")
        menu()
    elif pilih == '0':
        print("Sampai jumpa lagi, Master XyanZ!")
        exit()
    else:
        print("Aduh, pilihan salah Master!")
        time.sleep(1)
        menu()

if __name__ == "__main__":
    menu()
