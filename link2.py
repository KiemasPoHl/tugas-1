print("=== Aplikasi Kalkulator Sederhana ===")

while True:
    # Mengambil input operasi dari pengguna
    operasi = input("\nMasukkan Operasi : ")

    # Logika untuk keluar dari aplikasi
    if operasi.lower() == 'exit':
        print("Terima Kasih Sudah Menggunakan Aplikasi Kami")
        break

    # Logika perhitungan berdasarkan simbol
    if operasi == '+':
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Memasukkan Angka Ke Dua : "))
        hasil = angka1 + angka2
        print(f"Hasil : {hasil}")

    elif operasi == '-':
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Memasukkan Angka Ke Dua : "))
        hasil = angka1 - angka2
        print(f"Hasil : {hasil}")

    elif operasi == '*':
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Memasukkan Angka Ke Dua : "))
        hasil = angka1 * angka2
        print(f"Hasil : {hasil}")

    elif operasi == '/':
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Memasukkan Angka Ke Dua : "))
        if angka2 != 0:
            hasil = angka1 / angka2
            print(f"Hasil : {hasil}")
        else:
            print("Error: Tidak bisa membagi dengan nol")

    # Jika input bukan simbol (+, -, *, /) atau 'exit'
    else:
        print("Perintah Tidak Dikenali")