from src.node import Node

class CinemaCluster:
    def __init__(self):
        # Inisialisasi 3 server bioskop
        self.nodes = {
            'A': Node('A'),
            'B': Node('B'),
            'C': Node('C')
        }
        self.network_partition = False

    def create_partition(self):
        self.network_partition = True
        print("\n[!] GANGGUAN JARINGAN: Node C terisolasi dari Node A dan B!")

    def fix_partition(self):
        self.network_partition = False
        print("\n[+] JARINGAN PULIH: Semua node server kembali terhubung.")

    def book_CP(self, target_node, user_name):
        print(f"\n--- [Mode CP] {user_name} mencoba memesan Kursi A1 via Node {target_node} ---")
        
        if self.network_partition:
            if target_node == 'C':
                print(" -> [X] Gagal: Node C terisolasi. Pemesanan ditolak demi KONSISTENSI data!")
                return False
            else:
                print(f" -> Node {target_node} menerima data pemesanan...")
                print(" -> Mencoba sinkronisasi otomatis ke Node C...")
                print(" -> [X] Gagal: Node C tidak merespon. Transaksi DIBATALKAN di semua Node demi mencegah double booking.")
                return False
        else:
            for node in self.nodes.values():
                node.update_seat("A1", f"DIPESAN_OLEH_{user_name}")
            print(f" -> [+] Sukses: Kursi A1 berhasil dipesan oleh {user_name} di semua node.")
            return True

    def book_AP(self, target_node, user_name):
        print(f"\n--- [Mode AP] {user_name} mencoba memesan Kursi A1 via Node {target_node} ---")
        
        if self.network_partition:
            if target_node in ['A', 'B']:
                self.nodes['A'].update_seat("A1", f"DIPESAN_OLEH_{user_name}")
                self.nodes['B'].update_seat("A1", f"DIPESAN_OLEH_{user_name}")
                print(f" -> [+] Sukses (Available): Kursi tercatat di Node A & B. Node C dilewati karena terisolasi.")
            elif target_node == 'C':
                self.nodes['C'].update_seat("A1", f"DIPESAN_OLEH_{user_name}")
                print(f" -> [+] Sukses (Available): Kursi tercatat di Node C saja. Node A & B tidak terjangkau.")
        else:
            for node in self.nodes.values():
                node.update_seat("A1", f"DIPESAN_OLEH_{user_name}")
            print(f" -> [+] Sukses: Kursi A1 disinkronkan ke seluruh node.")

    def cetak_status(self):
        print("\n=== STATUS KURSI SAAT INI ===")
        for node in self.nodes.values():
            print(f" {node}")