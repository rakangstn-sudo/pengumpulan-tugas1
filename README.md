# pengumpulan-tugas1 # Sistem Pengelolaan Nilai Mahasiswa

Program Python sederhana untuk mengelola data nilai mahasiswa menggunakan konsep **IPO (Input, Process, Output)** dan **pemrograman modular**.

## Deskripsi

Program ini dibuat sebagai tugas mata kuliah **Algoritma dan Pemrograman**.  
Tujuan utama program adalah mengelola data mahasiswa dan menentukan status kelulusan berdasarkan nilai yang dimasukkan oleh pengguna.

Program akan:
- Menginput data mahasiswa (NIM, Nama, Nilai)
- Menentukan status **Lulus / Tidak Lulus**
- Menghitung **rata-rata nilai kelas**
- Menampilkan daftar mahasiswa beserta hasilnya

Status kelulusan ditentukan dengan aturan:

- **Nilai ≥ 60 → Lulus**
- **Nilai < 60 → Tidak Lulus**

---

## Konsep yang Digunakan

Program ini menggunakan beberapa konsep dasar pemrograman:

- IPO (Input, Process, Output)
- Pseudocode
- Fungsi (Modular Programming)
- Perulangan (`for`)
- Percabangan (`if`)
- Validasi input (`try-except`)
- Struktur data (`list` dan `dictionary`)

---

## Struktur Fungsi Program

Program dibagi menjadi beberapa fungsi agar kode lebih rapi dan mudah dipahami:

| Fungsi | Keterangan |
|------|------|
| `input_data_mahasiswa()` | Menginput data mahasiswa |
| `tentukan_status()` | Menentukan status lulus atau tidak |
| `hitung_rata_rata()` | Menghitung rata-rata nilai kelas |
| `tampilkan_daftar()` | Menampilkan daftar mahasiswa |
| `main()` | Menjalankan program utama |

---

## Contoh Output Program

```
Masukkan jumlah mahasiswa: 2

Data Mahasiswa ke-1
NIM: 22101
Nama: Andi
Nilai: 80

Data Mahasiswa ke-2
NIM: 22102
Nama: Budi
Nilai: 50

DAFTAR MAHASISWA
22101 - Andi - 80 - Lulus
22102 - Budi - 50 - Tidak Lulus

Rata-rata kelas: 65
```

---

## Bahasa Pemrograman

- Python 3

---

## Tujuan Pembuatan

Tugas ini bertujuan untuk melatih:
- Analisis sistem menggunakan **IPO**
- Penyusunan **pseudocode**
- Implementasi algoritma dalam **Python**
- Pembuatan program yang **modular dan terstruktur**

---

## Author

Dibuat untuk keperluan tugas **Algoritma dan Pemrograman**.
