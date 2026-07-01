from src.simulation import jalankan_skenario_cp, jalankan_skenario_ap

def main():
    print("=== SIMULASI TEOREMA CAP - SISTEM BIOSKOP ===")
    jalankan_skenario_cp()
    print("\n" + "="*55 + "\n")
    jalankan_skenario_ap()

if __name__ == "__main__":
    main()