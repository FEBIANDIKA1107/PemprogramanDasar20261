# ============================================================
# SISTEM MANAJEMEN INVENTARIS SEPATU
# Program Pemrograman Dasar
# ============================================================

import sys
import math

# ============================================================
# 1. DEKLARASI VARIABEL DAN ARRAY
# ============================================================
nama_sepatu = []
merek_sepatu = []
ukuran_sepatu = []
harga_sepatu = []
stok_sepatu = []
status_sepatu = []

# Matriks stok untuk 3 gudang
matriks_stok = []

# Kapasitas maksimum data
KAPASITAS = 100

# Batas tipe data primitif
BATAS_INTEGER = sys.maxsize
BATAS_FLOAT = sys.float_info.max

# Konstanta flag menggunakan bitwise
AKTIF = 1
PROMO = 2
STOK_RENDAH = 4

# Variabel dinamis
informasi = "Program Inventaris Sepatu"
jumlah_data = 0

# ============================================================
# 2. FUNGSI MANIPULASI STRING (CHAR ARRAY)
# ============================================================
def manipulasi_string(teks):

    # Mengubah string menjadi array karakter
    karakter = list(teks)

    # Mengubah huruf pertama menjadi kapital
    if len(karakter) > 0:
        karakter[0] = karakter[0].upper()

    # Menggabungkan kembali array karakter
    hasil = "".join(karakter)
    return hasil

# ============================================================
# 3. FUNGSI VALIDASI INPUT
# ============================================================
def input_integer(pesan, minimum=0, maksimum=BATAS_INTEGER):
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimum or nilai > maksimum:
                print("Nilai berada di luar batas!")
                continue
            return nilai

        except ValueError:
            print("Input harus berupa bilangan bulat!")


def input_harga(pesan):
    while True:
        try:
            nilai = float(input(pesan))
            if not math.isfinite(nilai):
                print("Nilai tidak boleh tak hingga atau NaN!")
                continue
            if nilai <= 0 or nilai > BATAS_FLOAT:
                print("Harga tidak valid!")
                continue

            # Konversi eksplisit menjadi integer rupiah
            hasil = int(round(nilai))

            if hasil > BATAS_INTEGER:
                print("Harga melebihi kapasitas integer!")
                continue
            return hasil

        except ValueError:
            print("Input harus berupa angka!")

# ============================================================
# 4. FUNGSI MENAMPILKAN MENU
# ============================================================
def tampilkan_menu():
    print("\n" + "=" * 65)
    print("          SISTEM MANAJEMEN INVENTARIS SEPATU")
    print("=" * 65)

    print("1. Tambah Data Sepatu")
    print("2. Tampilkan Data Sepatu")
    print("3. Cari Data Sepatu (Linear Search)")
    print("4. Urutkan Harga (Bubble Sort)")
    print("5. Urutkan Stok (Selection Sort)")
    print("6. Hitung Total Nilai Inventaris")
    print("7. Statistik Persediaan")
    print("8. Tampilkan Matriks Stok")
    print("9. Keluar")
    print("=" * 65)

# ============================================================
# 5. FUNGSI TAMBAH DATA SEPATU
# ============================================================
def tambah_data():
    global jumlah_data

    if jumlah_data >= KAPASITAS:
        print("\nKapasitas penyimpanan sudah penuh!")
        return False

    print("\n========== TAMBAH DATA SEPATU ==========")
    nama = manipulasi_string(input("Nama sepatu  : ").strip())
    merek = manipulasi_string(input("Merek sepatu : ").strip())

    if nama == "" or merek == "":
        print("Nama dan merek tidak boleh kosong!")
        return False

    ukuran = input_integer("Ukuran sepatu : ", 1, 60)
    harga = input_harga("Harga sepatu (Rp): ")

    print("\nMasukkan stok untuk masing-masing gudang:")
    gudang_1 = input_integer("Gudang A: ", 0)
    gudang_2 = input_integer("Gudang B: ", 0)
    gudang_3 = input_integer("Gudang C: ", 0)

    # Matriks satu baris dengan tiga kolom
    data_gudang = [gudang_1, gudang_2, gudang_3]

    # Menghitung total stok menggunakan sum
    total_stok = sum(data_gudang)

    if total_stok > BATAS_INTEGER:
        print("Total stok melebihi batas integer!")
        return False

    # Menentukan status menggunakan bitwise
    status = AKTIF

    promo = input("Apakah sepatu sedang promo? (y/n): ")

    if promo.lower() == "y":
        status = status | PROMO
    if total_stok <= 5:
        status = status | STOK_RENDAH

    # Menyimpan data ke array satu dimensi
    nama_sepatu.append(nama)
    merek_sepatu.append(merek)
    ukuran_sepatu.append(ukuran)
    harga_sepatu.append(harga)
    stok_sepatu.append(total_stok)
    status_sepatu.append(status)

    # Menyimpan data ke array multidimensi
    matriks_stok.append(data_gudang)

    jumlah_data += 1

    print("\nData sepatu berhasil ditambahkan!")
    return True

# ============================================================
# 6. FUNGSI MENAMPILKAN DATA SEPATU
# ============================================================
def tampilkan_data():

    print("\n================ DATA INVENTARIS ================")
    if jumlah_data == 0:
        print("Belum terdapat data sepatu.")
        return

    print("-" * 95)

    print(
        f"{'No':<5}"
        f"{'Nama Sepatu':<20}"
        f"{'Merek':<15}"
        f"{'Ukuran':<10}"
        f"{'Harga':<20}"
        f"{'Stok':<10}"
    )

    print("-" * 95)

    # Perulangan for
    for i in range(jumlah_data):
        print(
            f"{i + 1:<5}"
            f"{nama_sepatu[i]:<20}"
            f"{merek_sepatu[i]:<15}"
            f"{ukuran_sepatu[i]:<10}"
            f"Rp{harga_sepatu[i]:<18,}"
            f"{stok_sepatu[i]:<10}"
        )

    print("-" * 95)
    print(f"Jumlah jenis sepatu: {jumlah_data}")

# ============================================================
# 7. FUNGSI LINEAR SEARCH
# ============================================================
def linear_search(kata_kunci):

    # Mencari data satu per satu
    for i in range(jumlah_data):
        if (kata_kunci.lower() in nama_sepatu[i].lower()
                or kata_kunci.lower() in merek_sepatu[i].lower()):
            return i
    return -1

def cari_data():
    print("\n========== PENCARIAN DATA SEPATU ==========")

    if jumlah_data == 0:
        print("Belum terdapat data untuk dicari.")
        return

    kata_kunci = input("Masukkan nama atau merek sepatu: ").strip()

    if kata_kunci == "":
        print("Kata kunci tidak boleh kosong!")
        return

    hasil = linear_search(kata_kunci)

    if hasil != -1:
        print("\nData sepatu ditemukan!")

        print("Nama  :", nama_sepatu[hasil])
        print("Merek :", merek_sepatu[hasil])
        print("Ukuran:", ukuran_sepatu[hasil])
        print("Harga : Rp", format(harga_sepatu[hasil], ","))
        print("Stok  :", stok_sepatu[hasil])
    else:
        print("Data sepatu tidak ditemukan.")

# ============================================================
# 8. FUNGSI BUBBLE SORT
# ============================================================
def bubble_sort():
    if jumlah_data == 0:
        print("\nBelum ada data untuk diurutkan.")
        return

    # Membuat array indeks
    indeks = list(range(jumlah_data))

    n = len(indeks)

    # Bubble Sort
    for i in range(n - 1):
        for j in range(n - i - 1):
            if harga_sepatu[indeks[j]] > harga_sepatu[indeks[j + 1]]:

                indeks[j], indeks[j + 1] = indeks[j + 1], indeks[j]

    print("\n========== URUTAN HARGA TERMURAH ==========")

    for i in indeks:
        print(
            nama_sepatu[i],
            "- Rp",
            format(harga_sepatu[i], ",")
        )

# ============================================================
# 9. FUNGSI SELECTION SORT
# ============================================================
def selection_sort():
    if jumlah_data == 0:
        print("\nBelum ada data untuk diurutkan.")
        return

    indeks = list(range(jumlah_data))

    n = len(indeks)

    # Selection Sort
    for i in range(n - 1):
        posisi_minimum = i
        for j in range(i + 1, n):
            if stok_sepatu[indeks[j]] < stok_sepatu[indeks[posisi_minimum]]:
                posisi_minimum = j

        indeks[i], indeks[posisi_minimum] = (
            indeks[posisi_minimum],
            indeks[i]
        )

    print("\n========== URUTAN STOK TERSEDIKIT ==========")

    for i in indeks:
        print(
            nama_sepatu[i],
            "- Stok:",
            stok_sepatu[i]
        )

# ============================================================
# 10. FUNGSI REKURSIF
# ============================================================
def hitung_total_stok(indeks):

    # Base case / kondisi berhenti
    if indeks == jumlah_data:
        return 0

    # Recursive call / pemanggilan fungsi sendiri
    return stok_sepatu[indeks] + hitung_total_stok(indeks + 1)

# ============================================================
# 11. FUNGSI HITUNG NILAI INVENTARIS
# ============================================================
def hitung_nilai_inventaris():

    print("\n========== NILAI INVENTARIS ==========")
    if jumlah_data == 0:
        print("Belum ada data inventaris.")
        return

    total_nilai = 0

    for i in range(jumlah_data):
        nilai = harga_sepatu[i] * stok_sepatu[i]
        total_nilai += nilai

    print("Total nilai inventaris: Rp", format(total_nilai, ","))

    # Demonstrasi type casting implisit
    contoh_integer = 10
    contoh_float = 2.5

    hasil_implisit = contoh_integer + contoh_float

    # Demonstrasi type casting eksplisit
    hasil_eksplisit = float(contoh_integer)

    print("\nDemonstrasi Type Casting:")
    print("Integer + Float:", hasil_implisit)
    print("Konversi integer ke float:", hasil_eksplisit)

    # Demonstrasi akurasi floating-point
    angka_a = 0.1
    angka_b = 0.2
    hasil_float = angka_a + angka_b

    print("\nDemonstrasi Floating-Point:")
    print("0.1 + 0.2 =", hasil_float)
    print(
        "Apakah mendekati 0.3?",
        math.isclose(hasil_float, 0.3, rel_tol=1e-09)
    )

# ============================================================
# 12. FUNGSI STATISTIK PERSEDIAAN
# ============================================================
def statistik_persediaan():

    print("\n========== STATISTIK PERSEDIAAN ==========")
    if jumlah_data == 0:
        print("Belum ada data inventaris.")
        return

    total_stok = hitung_total_stok(0)
    rata_rata = total_stok / jumlah_data

    stok_terbanyak = max(stok_sepatu)
    stok_tersedikit = min(stok_sepatu)

    print("Jumlah jenis sepatu :", jumlah_data)
    print("Total seluruh stok  :", total_stok)
    print("Rata-rata stok      :", round(rata_rata, 2))
    print("Stok terbanyak      :", stok_terbanyak)
    print("Stok tersedikit     :", stok_tersedikit)
    print("\nStatus setiap sepatu:")

    for i in range(jumlah_data):
        status = status_sepatu[i]
        print("\nNama:", nama_sepatu[i])

        # Operasi bitwise AND
        if status & AKTIF:
            print("- Status: Aktif")
        if status & PROMO:
            print("- Status: Sedang Promo")
        if status & STOK_RENDAH:
            print("- Peringatan: Stok Rendah")
        else:
            print("- Stok mencukupi")

        # Operasi logika
        if stok_sepatu[i] > 0 and status & AKTIF:
            print("- Sepatu tersedia untuk dijual")

# ============================================================
# 13. FUNGSI MENAMPILKAN MATRIKS STOK
# ============================================================
def tampilkan_matriks():

    print("\n========== MATRIKS STOK SEPATU ==========")
    if jumlah_data == 0:
        print("Belum ada data inventaris.")
        return

    print(
        f"{'Nama Sepatu':<20}"
        f"{'Gudang A':<12}"
        f"{'Gudang B':<12}"
        f"{'Gudang C':<12}"
    )

    print("-" * 56)

    # Nested loop untuk membaca matriks
    for i in range(jumlah_data):
        print(f"{nama_sepatu[i]:<20}", end="")
        for j in range(3):

            print(f"{matriks_stok[i][j]:<12}", end="")
        print()
    print("-" * 56)

# ============================================================
# 14. FUNGSI DEMONSTRASI BITWISE
# ============================================================
def demonstrasi_bitwise():

    print("\n========== DEMONSTRASI BITWISE ==========")

    angka_a = 5
    angka_b = 3

    print("Angka A:", angka_a)
    print("Angka B:", angka_b)

    print("AND :", angka_a & angka_b)
    print("OR  :", angka_a | angka_b)
    print("XOR :", angka_a ^ angka_b)
    print("NOT :", ~angka_a)
    print("LEFT SHIFT :", angka_a << 1)
    print("RIGHT SHIFT:", angka_a >> 1)

# ============================================================
# 15. FUNGSI DEMONSTRASI BATAS TIPE DATA
# ============================================================
def demonstrasi_batas_data():

    print("\n========== BATAS TIPE DATA ==========")

    print("Batas integer platform:")
    print(BATAS_INTEGER)

    print("\nBatas maksimum float:")
    print(BATAS_FLOAT)

    print("\nPengecekan nilai integer:")

    nilai = input_integer(
        "Masukkan angka integer: ",
        0,
        BATAS_INTEGER
    )

    print("Nilai diterima:", nilai)

# ============================================================
# 16. FUNGSI MENU UTAMA DAN LABEL KONTROL ALUR
# ============================================================
def menu_utama():

    global informasi

    # Variabel dinamis: tipe data berubah
    informasi = 2026

    print("Informasi awal:", informasi)
    informasi = "Sistem Inventaris Sepatu"
    print("Informasi setelah berubah:", informasi)

    # Simulasi label dan goto menggunakan dispatcher
    # Python tidak memiliki perintah goto bawaan.
    tujuan = "LABEL_MENU"

    while tujuan != "LABEL_SELESAI":
        if tujuan == "LABEL_MENU":
            tampilkan_menu()
            tujuan = "LABEL_PILIHAN"

        elif tujuan == "LABEL_PILIHAN":
            pilihan = input("Pilih menu (1-9): ")

            if pilihan == "1":
                tambah_data()
                tujuan = "LABEL_MENU"
            elif pilihan == "2":
                tampilkan_data()
                tujuan = "LABEL_MENU"
            elif pilihan == "3":
                cari_data()
                tujuan = "LABEL_MENU"
            elif pilihan == "4":
                bubble_sort()
                tujuan = "LABEL_MENU"
            elif pilihan == "5":
                selection_sort()
                tujuan = "LABEL_MENU"
            elif pilihan == "6":
                hitung_nilai_inventaris()
                tujuan = "LABEL_MENU"
            elif pilihan == "7":
                statistik_persediaan()
                tujuan = "LABEL_MENU"
            elif pilihan == "8":
                tampilkan_matriks()
                tujuan = "LABEL_MENU"
            elif pilihan == "9":
                print("\nTerima kasih telah menggunakan program.")
                tujuan = "LABEL_SELESAI"
            elif pilihan == "10":
                demonstrasi_bitwise()
                tujuan = "LABEL_MENU"
            elif pilihan == "11":
                demonstrasi_batas_data()
                tujuan = "LABEL_MENU"

            else:
                print("\nPilihan tidak valid!")
                tujuan = "LABEL_MENU"

# ============================================================
# 17. PROGRAM UTAMA
# ============================================================
def program_utama():

    print("=" * 65)
    print("          SELAMAT DATANG DI PROGRAM INVENTARIS")
    print("=" * 65)
    menu_utama()


# Menjalankan program
program_utama()

# ============================================================
# AKHIR PROGRAM
# ============================================================
