import os
from datetime import datetime
from math import ceil
from database import load_from_csv, save_all_to_csv, bubble_sort_by_slot

TOTAL_SLOT = 10  # Kapasitas parkir pintar maksimum

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def hitung_biaya(waktu_masuk_str):
    try:
        waktu_masuk = datetime.strptime(waktu_masuk_str, "%Y-%m-%d %H:%M:%S")
        durasi = datetime.now() - waktu_masuk
        jam = max(1, ceil(durasi.total_seconds() / 3600))
        return jam * 7000  # Tarif Flat Rp 7.000 / jam
    except:
        return 7000

def main():
    linked_list, queue = load_from_csv()

    while True:
        clear_screen()
        print("|============================================|")
        print("|             SISTEM PARKIR PINTAR           |")
        print("|============================================|")
        
        
        list_terparkir = linked_list.to_list()
        slot_terisi = len(list_terparkir)
        slot_tersedia = TOTAL_SLOT - slot_terisi
        
        print(f"|         Kapasitas Terisi : {slot_terisi}/{TOTAL_SLOT} Slot      |")
        print(f"|         Sisa Slot Tersedia : {slot_tersedia}             |")
        print(f"|         Jumlah dalam Antrean: {len(queue.to_list())}            |")
        print("|============================================|")
        print("| 1. Masuk Parkir / Tambah Antrian           |")
        print("| 2. Tampilkan Data Kendaraan yang Terparkir |")
        print("| 3. Cari Posisi Slot Kendaraan              |")
        print("| 4. Perbarui Informasi Kendaraan            |")
        print("| 5. Keluar Parkir / Pembayaran              |")
        print("| 6. Tampilkan Antrean Menunggu              |")
        print("| 7. Keluar Aplikasi                         |")
        print("|============================================|")
        
        pilihan = input(" PILIH MENU (1/2/3/4/5/6/7) : ")
        
        if pilihan == '1':
             
            print(f"\n {'KENDARAAN MASUK': ^46} ")
            print("|===============================================|")
            plat = input(" Masukkan Plat Nomor: ").strip().upper()
            
            if linked_list.search(plat):
                print("Error: Kendaraan dengan plat nomor tersebut sudah terparkir!")
                input("\nTekan Enter..."); continue
                
            jenis = input(" Masukkan Jenis Kendaraan (Mobil/Motor/): ").strip().capitalize()
            print("|===============================================|")
            
            if slot_tersedia > 0:
                slot_terpakai = [int(k['slot']) for k in list_terparkir]
                slot_baru = 1
                while slot_baru in slot_terpakai:
                    slot_baru += 1
                
                waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                linked_list.insert(plat, jenis, str(slot_baru), waktu_sekarang)
                print(f"\nSukses! Kendaraan ditempatkan di SLOT kosong {slot_baru}.")
            else:
                print("\nParkiran PENUH! Otomatis masuk ke daftar Antrian berikutnya.")
                queue.enqueue(plat, jenis)
                
            save_all_to_csv(linked_list, queue)
            input("\nTekan Enter untuk Melanjutkan...")

        elif pilihan == '2':
             
            print(f"\n{'DAFTAR KENDARAAN TERPARKIR': ^59}  ")
            print("|---------------------------------------------------------|")
            data = linked_list.to_list()
            if not data:
                print("Tidak ada kendaraan terparkir.")
            else:
                data_sorted = bubble_sort_by_slot(data)
                print(f"{'| SLOT':<6}  | {'PLAT NOMOR':<12} | {'JENIS':<10} | {' WAKTU MASUK        |':<20}")
                print("|---------------------------------------------------------|")        
                for k in data_sorted:
                    print(f"|{k['slot']:<6} | {k['plat_nomor']:<12} | {k['jenis_kendaraan']:<10} | {k['waktu_masuk']:<20}|")
                print("|---------------------------------------------------------|")        
            input("\n Tekan Enter untuk melanjutkan...")

        elif pilihan == '3':
              
            print(f"\n{'CARI KENDARAAN': ^50}  ")
            print("|--------------------------------------------|")        
            plat = input("| Masukkan Plat Nomor: ").strip().upper()
            print("|--------------------------------------------|")        
            found = linked_list.search(plat)
            if found:
                print(f"\n[Data Ditemukan] Slot: {found.slot} | Jenis: {found.jenis_kendaraan} | Masuk: {found.waktu_masuk}")
            else:
                print("\nKendaraan tidak ditemukan di area parkir!")
            input("\nTekan Enter untuk melanjutkan...")

        elif pilihan == '4':
            print(f"\n{'PERBARUI DATA KENDARAAN': ^47}  ")
            print("--------------------------------------------")        
            plat = input("Masukkan Plat Nomor: ").strip().upper()
            found = linked_list.search(plat)
            if found:
                jenis_baru = input("Masukkan Jenis Kendaraan Baru: ").strip().capitalize()
                if jenis_baru:
                    found.jenis_kendaraan = jenis_baru
                    print("\nData Berhasil Update!")
                    save_all_to_csv(linked_list, queue)
            else:
                print("\nKendaraan tidak ditemukan.")     
            print("--------------------------------------------")        
            input("\nTekan Enter untuk melanjutkan...")

        elif pilihan == '5':
            print(f"\n{'KENDARAAN KELUAR': ^47}  ")
            print("--------------------------------------------")        
            plat = input("Masukkan Plat Nomor: ").strip().upper()
            print("--------------------------------------------")        
            removed_node = linked_list.delete(plat)
            
            if removed_node:
                biaya = hitung_biaya(removed_node.waktu_masuk)
                print(f"Kendaraan {removed_node.plat_nomor} keluar dari Slot {removed_node.slot}.")
                print(f"Total Tagihan Parkir: Rp {biaya:,}")
                print("--------------------------------------------")        
                
                # Cek jika ada antrean yang menunggu
                next_in_queue = queue.dequeue()
                if next_in_queue:
                    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    linked_list.insert(next_in_queue.plat_nomor, next_in_queue.jenis_kendaraan, removed_node.slot, waktu_sekarang)
                    print(f"Antrean masuk! Kendaraan {next_in_queue.plat_nomor} mengambil SLOT {removed_node.slot}.")
                
                save_all_to_csv(linked_list, queue)
            else:
                print("\nKendaraan tidak ada di dalam area parkir.")
            input("\nTekan Enter untuk melanjutkan...")

        elif pilihan == '6':
            print(f"\n {'DAFTAR ANTREAN MENUNGGU': ^35}")
            print("-" * 38)
            antrean_list = queue.to_list()
            if not antrean_list:
                print("Daftar antrean kosong.")
            else:
                print(f"{'NO':<4} | {'PLAT NOMOR':<12} | {'JENIS KENDARAAN':<15}")
                print("-" * 38)
                for idx, k in enumerate(antrean_list, 1):
                    print(f"{idx:<4} | {k['plat_nomor']:<12} | {k['jenis_kendaraan']:<15}")
            input("\nTekan Enter untuk melanjutkan...")

        elif pilihan == '7':
            print("\nKeluar dari Program...")
            break

if __name__ == "__main__":
    main()