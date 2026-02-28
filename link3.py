# Membuat data kamus
kamus = {
    
    "saya": "kaji",
    "kamu": "sia",
    "mandi": "maneng",
    "makan": "mangan",
    "minum": "inum",      # Tambah di sini
    "jalan": "lalo",      # Tambah di sini
    "rumah": "balè"       # Jangan lupa koma di setiap akhir baris
}


# Membungkus kode dengan while True agar terus berjalan
while True:
    print("-" * 30)
    input_user = input("Masukkan satu kata yang ingin di translate (ketik 'exit' untuk keluar): ")

    # Logika untuk menghentikan program
    if input_user.lower() == 'exit':
        print("Program selesai. Terima kasih!")
        break

    # Memecah input menjadi list kata
    kata_kata = input_user.lower().split()

    # Proses pencarian dan cetak hasil
    for kata in kata_kata:
        if kata in kamus:
            print(f"translata dari kata {kata_kata} adalah = {kamus[kata]}")
        else:
            print(f"translata dari kata {kata_kata} adalah = (Kata '{kata}' tidak ditemukan)")