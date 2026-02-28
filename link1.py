import os
def main():
    # Daftar nama sesuai gambar
    daftar_nama = "Septi, Bayu, Budi, Tono, Dika, Danu, Anto, Elga, Safi, Anto"
    
    print("Selamat datang di game sederhana Kami")
    print("#" * 60)
    print(f"\nDaftar Nama : {daftar_nama}")
    
    # Bagian Player 1
    print("player 1: Buatlah Secret Name Berdasarkan dari daftar Nama di atas")
    secret_name = input("Masukkan Secret Name yang akan di tebak oleh lawan main anda berdasarkan Daftar Nama atas : ")

    # Membersihkan layar agar Player 2 tidak melihat jawaban Player 1
    # (Opsional: Gunakan '\n' yang banyak jika di terminal biasa)
    print("\n" * 50) 

    # Bagian Player 2
    print("Secret name yang anda masukkan sudah tersimpan di sitem kami, biarkan teman anda untuk menebaknya")
    print(f"Daftar Nama : {daftar_nama}")
    print("Sekarang Giliaran Lawan mu yang menebak")

    nyawa = 3
    percobaan = 1

    while nyawa > 0:
        tebakan = input(f"Player 2: Masukkan secret name yang akan kamu akan ditebak  : ")

        if tebakan.lower() == secret_name.lower():
            print("Selamat, Tebakan Mu Benar")
            break
        else:
            nyawa -= 1
            if nyawa > 0:
                print(f"{percobaan} . Maaf Tebakan mu salah | coba lagi ya...")
                print(f"sisa anda mencoba {nyawa} kali lagi")
                percobaan += 1
            else:
                print(f"Maaf, kesempatan habis. Secret Name-nya adalah: {secret_name}")

    print("TeimaKasih Sudah Mencoba Games Kami")

if __name__ == "__main__":
    main()