def tentukan_status(nilai):
    if nilai >= 60:
        return "Lulus"
    else:
        return "Tidak Lulus"


def input_data_mahasiswa():
    mahasiswa = []
    jumlah = int(input("Masukkan jumlah mahasiswa: "))

    for i in range(jumlah):
        print("\nData Mahasiswa ke-", i+1)

        nim = input("NIM: ")
        nama = input("Nama: ")

        while True:
            try:
                nilai = float(input("Nilai: "))
                break
            except:
                print("Input nilai harus angka!")

        status = tentukan_status(nilai)

        data = {
            "nim": nim,
            "nama": nama,
            "nilai": nilai,
            "status": status
        }

        mahasiswa.append(data)

    return mahasiswa


def hitung_rata_rata(mahasiswa):
    total = 0
    for mhs in mahasiswa:
        total += mhs["nilai"]

    return total / len(mahasiswa)


def tampilkan_daftar(mahasiswa):
    print("\nDAFTAR MAHASISWA")
    for mhs in mahasiswa:
        print(mhs["nim"], "-", mhs["nama"], "-", mhs["nilai"], "-", mhs["status"])


def main():
    mahasiswa = input_data_mahasiswa()
    rata = hitung_rata_rata(mahasiswa)
    tampilkan_daftar(mahasiswa)

    print("\nRata-rata kelas:", rata)


main()