from app.tabungan import Tabungan 

FILE = "tabungan.json"
def main():
    t = Tabungan()
    t.muat(FILE)

    while True:
        print("\n1. Setor   2.Tarik   3.Riwayat     4.Keluar")
        pilih = input("Pilih:  ")

        try:
            if pilih == "1":
                jumlah = int(input("Jumlah:  "))
                t.setor(jumlah)
                t.simpan(FILE)

            elif pilih == "2":
                jumlah = int(input("Jumlah:  "))
                if t.tarik(jumlah):
                    t.simpan(FILE)

                else:
                    print("saldo tidak cukup")

            elif pilih == "3":
                for jenis, nilai in t.riwayat:
                    print(jenis, nilai)

            elif pilih == "4":
                break

            else:
                print("Pilihan tidak ada")

        except ValueError:
            print("Masukkan angka lebih dari 0")

        print("Saldo:", t.saldo)

if __name__ == "__main__":
    main()
            
                


