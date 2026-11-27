# Program menampilkan nama DAFFA menggunakan pola bintang

huruf = {
    "D": [
        "**** ",
        "*   *",
        "*   *",
        "*   *",
        "*   *",
        "*   *",
        "**** ",
    ],
    "A": [
        " *** ",
        "*   *",
        "*   *",
        "*****",
        "*   *",
        "*   *",
        "*   *",
    ],
    "F": [
        "*****",
        "*    ",
        "*    ",
        "**** ",
        "*    ",
        "*    ",
        "*    ",
    ],
}

nama = "DAFFA"
for baris in range(7):
    print("  ".join(huruf[h][baris] for h in nama))

print()
print("=" * 45)
print("Nama  : Daffa")
print("NIM   : 26012075")
print("Kelas : 26M13")
print("Prodi : Manajemen Informatika")
print("=" * 45)
