from src.cluster import CinemaCluster

def jalankan_skenario_cp():
    print("\n" + "="*50)
    print("  SKENARIO 1: MODE CP (CONSISTENCY SELECTED)")
    print("="*50)
    
    klaster = CinemaCluster()
    klaster.cetak_status()
    
    # 1. Kondisi Normal
    klaster.book_CP('A', 'Andi')
    klaster.cetak_status()
    
    # 2. Terjadi gangguan jaringan
    klaster.create_partition()
    
    # 3. Budi mencoba memesan saat jaringan rusak
    klaster.book_CP('A', 'Budi')
    klaster.cetak_status()
    print("\n Penjelasan CP: Sistem menolak booking baru agar tidak ada dua orang memesan kursi yang sama.")

def jalankan_skenario_ap():
    print("\n" + "="*50)
    print("  SKENARIO 2: MODE AP (AVAILABILITY SELECTED)")
    print("="*50)
    
    klaster = CinemaCluster()
    klaster.cetak_status()
    
    # 1. Terjadi gangguan jaringan langsung
    klaster.create_partition()
    
    # 2. Budi memesan di Node A (Pusat)
    klaster.book_AP('A', 'Budi')
    
    # 3. Citra memesan di Node C (Cabang Terisolasi)
    klaster.book_AP('C', 'Citra')
    
    klaster.cetak_status()
    print("\n Penjelasan AP: Pemesanan selalu berhasil (Aplikasi tidak error), namun terjadi 'Double Booking' (Inkonsisten) antara Budi dan Citra.")