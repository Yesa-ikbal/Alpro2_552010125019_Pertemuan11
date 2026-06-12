# ====================================================
# PROGRAM       : Menyimpan Hasil ke File
# MATA KULIAH   : Algoritma dan Pemrograman 2
# PRAKTIKUM     : Pertemuan 11
# NAMA          : Yesa Ikbal Mauza
# NIM           : 552010125019
# DOSEN         : Yudi Herdiana, S.T.,M.T.
# TANGGAL       : 06 Juni 2026
# ====================================================

def simpan_hasil(nama_file, rata):

    with open(nama_file, "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")


rata = 82.5

simpan_hasil("hasil.txt", rata)

print("Rata-rata :", rata)
print("Hasil berhasil disimpan ke file hasil.txt")