# =========================================================
# PROGRAM       : Membaca dan Parsing File
# MATA KULIAH   : Algoritma dan Pemrograman 2
# PRAKTIKUM     : Pertemuan 11
# NAMA          : Yesa Ikbal Mauza
# NIM           : 552010125019
# DOSEN         : Yudi Herdiana, S.T.,M.T.
# TANGGAL       : 06 Juni 2026
# =========================================================

def baca_file(nilai_latihan1):
    data = {}

    try:
        with open(nilai_latihan1, "r") as file:
            for baris in file:
                baris = baris.strip()
                bagian = baris.split(",")

                if len(bagian) != 2:
                    print("Format data salah :", baris)
                    continue

                nim = bagian[0]
                nilai = float(bagian[1])

                data[nim] = nilai

        return data

    except FileNotFoundError:
        print("File tidak ditemukan.")
        return {}
        
data = baca_file("nilai_latihan1.txt")

print("Data Nilai")

for nim, nilai in data.items():
    print(f"{nim} : {int(nilai)}")