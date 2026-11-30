# --- 1. TIPE DATA & ARRAY ---
# Array menggunakan list dan dictionary
daftar_sepatu = [
    {"nama": "Novablast 5", "merek": "Asics", "ukuran": 42,
    "harga": 2500000.0, "stok": 10, "gudang": 1, "kategori": "Running"},
    {"nama": "Evo SL", "merek": "Adidas", "ukuran": 41,
    "harga": 2000000.0, "stok": 15, "gudang": 2, "kategori": "Training"},
    {"nama": "Vaporfly 3", "merek": "Nike", "ukuran": 42,
    "harga": 3500000.0, "stok": 5, "gudang": 3, "kategori": "Running"},
]
# Matriks 2 dimensi untuk stok gudang
matriks_gudang = [[0] * 3 for _ in range(3)]
# --- 2. FUNCTION & PERCABANGAN ---
def tentukan_status(stok: int) -> str:
    """Menentukan status ketersediaan stok."""
    if stok == 0:
        return "Habis"
    elif stok <= 5:
        return "Menipis"
    else:
        return "Tersedia"
def tambah_sepatu(data: list):
    """Menambahkan data sepatu ke dalam inventaris."""
    if len(data) >= 100:
        print("Kapasitas inventaris penuh!")
        return
    nama = input("Nama sepatu   : ").strip()
    merek = input("Merek         : ").strip()
    ukuran = int(input("Ukuran        : "))
    harga = float(input("Harga         : Rp"))
    stok = int(input("Jumlah stok   : "))
    gudang = int(input("Gudang (1-3)  : "))
    kategori = input("Kategori      : ").strip()
    if not nama or not merek or not kategori:
        print("Data teks tidak boleh kosong!")
        return
    if not 30 <= ukuran <= 50 or harga <= 0 or stok < 0:
        print("Ukuran, harga, atau stok tidak valid!")
        return
    if not 1 <= gudang <= 3:
        print("Nomor gudang harus 1-3!")
        return
    sepatu_baru = {
        "nama": nama, "merek": merek, "ukuran": ukuran,
        "harga": harga, "stok": stok, "gudang": gudang,
        "kategori": kategori
    }
    data.append(sepatu_baru)
    print(f"Data {nama} berhasil ditambahkan!\n")
# --- 3. PENGULANGAN (FOR) ---
def tampilkan_data(data: list):
    """Menampilkan seluruh inventaris sepatu."""
    if not data:
        print("Inventaris masih kosong!\n")
        return
    print("\n" + "=" * 95)
    print(f"{'NO':<4} {'NAMA':<18} {'MEREK':<12} {'UK':<5} {'HARGA':<17} {'STOK':<7} {'GDG':<5} {'STATUS'}")
    print("-" * 95)
    for i, sepatu in enumerate(data, 1):
        status = tentukan_status(sepatu["stok"])
        print(f"{i:<4} {sepatu['nama']:<18} {sepatu['merek']:<12} "
            f"{sepatu['ukuran']:<5} Rp{sepatu['harga']:<15,.0f} "
            f"{sepatu['stok']:<7} {sepatu['gudang']:<5} {status}")
    print("=" * 95 + "\n")
# --- 4. PENCARIAN (LINEAR SEARCH) ---
def cari_sepatu(data: list, target: str):
    """Mencari sepatu berdasarkan nama atau merek."""
    for sepatu in data:
        if target.lower() in sepatu["nama"].lower() or target.lower() in sepatu["merek"].lower():
            print(f"\nDitemukan: {sepatu['nama']} | {sepatu['merek']}")
            print(f"Harga: Rp{sepatu['harga']:,.0f} | Stok: {sepatu['stok']}")
            print(f"Status: {tentukan_status(sepatu['stok'])}\n")
            return
    print("Sepatu tidak ditemukan!\n")
# --- 5. PENGURUTAN (BUBBLE SORT & SELECTION SORT) ---
def bubble_sort(data: list):
    """Mengurutkan sepatu berdasarkan harga termurah."""
    n = len(data)
    for i in range(n):
        for j in range(n - i - 1):
            if data[j]["harga"] > data[j + 1]["harga"]:
                data[j], data[j + 1] = data[j + 1], data[j]
    print("\nData berhasil diurutkan berdasarkan harga!")
    tampilkan_data(data)
def selection_sort(data: list):
    """Mengurutkan sepatu berdasarkan stok paling sedikit."""
    n = len(data)
    for i in range(n):
        minimum = i
        for j in range(i + 1, n):
            if data[j]["stok"] < data[minimum]["stok"]:
                minimum = j
        data[i], data[minimum] = data[minimum], data[i]
    print("\nData berhasil diurutkan berdasarkan stok!")
    tampilkan_data(data)
# --- 6. REKURSIF ---
def hitung_total_stok(data: list, index: int = 0) -> int:
    """Menghitung seluruh stok sepatu menggunakan rekursi."""
    if index >= len(data):
        return 0
    return data[index]["stok"] + hitung_total_stok(data, index + 1)
def tampilkan_statistik(data: list):
    """Menampilkan statistik inventaris."""
    if not data:
        print("Inventaris masih kosong!\n")
        return
    total = hitung_total_stok(data)
    nilai = sum(s["harga"] * s["stok"] for s in data)
    print(f"\nJumlah jenis sepatu : {len(data)}")
    print(f"Total seluruh stok  : {total} pasang")
    print(f"Nilai inventaris    : Rp{nilai:,.0f}\n")
# --- 7. MATRIKS & OPERATOR ---
def tampilkan_matriks(data: list):
    """Menampilkan jumlah stok berdasarkan gudang dan kategori."""
    global matriks_gudang
    matriks_gudang = [[0] * 3 for _ in range(3)]
    kategori = ["Running", "Training", "Casual"]
    for sepatu in data:
        if sepatu["kategori"] in kategori:
            kolom = kategori.index(sepatu["kategori"])
            baris = sepatu["gudang"] - 1
            matriks_gudang[baris][kolom] += sepatu["stok"]
    print("\nMATRIKS STOK GUDANG")
    print("Gudang | Running | Training | Casual")
    for i in range(3):
        for j in range(3):
            print(f"{matriks_gudang[i][j]:^9}", end="")
        print()
def demonstrasi_operator():
    """Demonstrasi operator dan tipe data."""
    a, b = 10, 3
    print("\nAritmatika:", a+b, a-b, a*b, a//b, a%b)
    print("Logika:", a>b and b<5, a<5 or b<5)
    print("Bitwise:", a&b, a|b, a^b)
    print("Prioritas:", 2+3*4)
    print("Casting:", float(a), int("25"))
    print("Floating point:", 0.1+0.2)
    print("Kapasitas integer 32-bit:", (1 << 31)-1)
    dinamis = 10
    dinamis = "Inventaris Sepatu"
    print("Variabel dinamis:", dinamis)
# --- 8. PROGRAM UTAMA (WHILE & PERCABANGAN) ---
def main():
    while True:
        print("""
=== SISTEM MANAJEMEN INVENTARIS SEPATU ===
1. Tambah Data Sepatu
2. Tampilkan Data Sepatu
3. Cari Sepatu
4. Urutkan Harga (Bubble Sort)
5. Urutkan Stok (Selection Sort)
6. Statistik Inventaris (Rekursif)
7. Matriks Gudang
8. Demonstrasi Operator
0. Keluar
""")
        pilihan = input("Pilih menu (0-8): ").strip()
        if pilihan == "1":
            tambah_sepatu(daftar_sepatu)
        elif pilihan == "2":
            tampilkan_data(daftar_sepatu)
        elif pilihan == "3":
            cari_sepatu(daftar_sepatu, input("Nama/merek: ").strip())
        elif pilihan == "4":
            bubble_sort(daftar_sepatu)
        elif pilihan == "5":
            selection_sort(daftar_sepatu)
        elif pilihan == "6":
            tampilkan_statistik(daftar_sepatu)
        elif pilihan == "7":
            tampilkan_matriks(daftar_sepatu)
        elif pilihan == "8":
            demonstrasi_operator()
        elif pilihan == "0":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!\n")
if __name__ == "__main__":
    main()
