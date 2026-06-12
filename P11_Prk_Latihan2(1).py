# =========================================================
# PROGRAM       : Menghitung Rata-rata Nilai
# MATA KULIAH   : Algoritma dan Pemrograman 2
# PRAKTIKUM     : Pertemuan 11
# NAMA          : Yesa Ikbal Mauza
# NIM           : 552010125019
# DOSEN         : Yudi Herdiana, S.T.,M.T.
# TANGGAL       : 06 Juni 2026
# =========================================================

def hitung_rata(data):
    if len(data) == 0:
        return 0

    return sum(data.values()) / len(data)


data = {
    "A001": 80,
    "A002": 75,
    "A003": 90,
    "A004": 85
}

rata = hitung_rata(data)

print("Data Nilai")

for nim, nilai in data.items():
    print(f"{nim} : {nilai}")

print("\nRata-rata Nilai :", rata)