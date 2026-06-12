# ====================================================
# PROGRAM       : Integrasi Program File Processing
# MATA KULIAH   : Algoritma dan Pemrograman 2
# PRAKTIKUM     : Pertemuan 11
# NAMA          : Yesa Ikbal Mauza
# NIM           : 552010125019
# DOSEN         : Yudi Herdiana, S.T.,M.T.
# TANGGAL       : 06 Juni 2026
# ====================================================

def baca_file(nama_file):
    data = {}

    try:
        with open(nama_file, "r") as file:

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


def hitung_rata(data):

    if len(data) == 0:
        return 0

    return sum(data.values()) / len(data)


def simpan_hasil(nama_file, rata):

    with open(nama_file, "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")


def main():

    nama_file = input("Masukkan nama file: ")

    data = baca_file(nama_file)

    if data:

        print("Data :", data)

        rata = hitung_rata(data)

        print("Rata-rata :", rata)

        simpan_hasil("hasil_integrasi.txt", rata)

        print("Hasil disimpan di hasil_integrasi.txt")


main()