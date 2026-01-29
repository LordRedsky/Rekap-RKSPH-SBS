# Aplikasi Manajemen Data Perkebunan

Aplikasi ini digunakan untuk mengelola data perkebunan dengan cara mengupload file Excel dan memproses datanya ke dalam file base data.

## Fitur

- Upload file Excel yang berisi data perkebunan
- Ekstraksi data dari sheet "Sheet1"
- 

## Cara Kerja

1. Upload file data perkebunan (Excel)
2. Aplikasi akan membaca sheet "Sheet1"
3. Aplikasi akan mengambil data dari baris 1 dan seterusnya
4. Data pada kolom (4), (5), (6), (7), (8), (9), (10), (11), dan (12) diambil nilainya
5. Data kemudian diproses ke base data empty:
   - Untuk kolom (4) hingga (11): nilai baru ditambahkan ke nilai yang sudah ada
   - Untuk kolom (12): diambil nilai tertinggi antara nilai lama dan nilai baru
<!-- 6. Hasil akhir disimpan ke file base data -->

Contoh:
- Jika base data empty kolom (4) bernilai 0 dan data yang diambil adalah 500, maka hasilnya menjadi 500
- Jika base data empty kolom (4) bernilai 1000 dan data yang diambil adalah 500, maka hasilnya menjadi 1500
- Jika base data empty kolom (12) bernilai 3000 dan data yang diambil adalah 5000, maka hasilnya menjadi 5000 (nilai tertinggi)

## Teknologi yang Digunakan

- Python
- Streamlit (antarmuka web)
- Pandas (pengolahan data)
- NumPy (komputasi numerik)
- OpenPyXL (penanganan file Excel)

## Cara Menjalankan Aplikasi

1. Pastikan Python 3.8+ terinstal
2. Instal dependensi: `pip install -r requirements.txt`
3. Jalankan aplikasi: `streamlit run app.py`
4. Buka browser dan akses alamat yang ditampilkan di terminal
5. Upload file Excel Anda dan klik tombol "Proses Data"