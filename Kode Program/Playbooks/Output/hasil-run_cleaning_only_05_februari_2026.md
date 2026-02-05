====================================================================================================
PLAYBOOK: DATA CLEANING ONLY
====================================================================================================
Script: run_cleaning_only.py
Tanggal Eksekusi: 5 Februari 2026
Waktu mulai: 2026-02-05 16:02:44
====================================================================================================




TAHAP 1: MEMUAT DATA DARI EXCEL

================================================================================
MEMUAT DATA DARI FILE EXCEL
================================================================================

Ditemukan 1 file Excel:

 Membaca: hasil survey  31 januari 2026.xlsx
    Berhasil dimuat: 55,838 baris x 69 kolom
    Ukuran memori: 203.47 MB

================================================================================
TOTAL: 1 dataset berhasil dimuat
================================================================================

 Berhasil memuat 1 dataset




TAHAP 2: MEMBERSIHKAN DATA (MISSING VALUES TETAP KOSONG)


 Membersihkan dataset: hasil survey  31 januari 2026

================================================================================
MEMBERSIHKAN DATASET: hasil survey  31 januari 2026
================================================================================

1  Menghapus duplikat...
    Dihapus: 0 baris duplikat

2  Menghapus kolom yang 100% kosong...
    Tidak ada kolom yang 100% kosong

3  Menghapus kolom dengan nilai konstan...
    Tidak ada kolom konstan

4  Menganalisis missing values (TIDAK DIISI)...

    Top 10 Kolom dengan Missing Values Terbanyak:
   1. Tujuan Stasiun Kereta Cepat :
       Missing: 55,701 baris (99.75%)
       Terisi: 137 baris
   2. Asal Stasiun Kereta Cepat :
       Missing: 55,694 baris (99.74%)
       Terisi: 144 baris
   3. Tujuan Pelabuhan Penyeberangan :
       Missing: 55,397 baris (99.21%)
       Terisi: 441 baris
   4. Asal Pelabuhan Penyeberangan :
       Missing: 55,389 baris (99.2%)
       Terisi: 449 baris
   5. Transportasi utama apa yang akan Anda gunakan untuk perjalanan pulang/kembali dari libur lebaran?        
       Missing: 54,494 baris (97.59%)
       Terisi: 1,344 baris
   6. Apakah ada rencana menambah orang pada saat balik kembali untuk ikut ke kota/daerah asal dari kampung halaman?
       Missing: 54,464 baris (97.54%)
       Terisi: 1,374 baris
   7. Tujuan Pelabuhan :
       Missing: 53,328 baris (95.5%)
       Terisi: 2,510 baris
   8. Asal Pelabuhan :
       Missing: 53,318 baris (95.49%)
       Terisi: 2,520 baris
   9. Tujuan Bandara :
       Missing: 51,857 baris (92.87%)
       Terisi: 3,981 baris
   10. Asal Bandara :
       Missing: 51,852 baris (92.86%)
       Terisi: 3,986 baris
     Total missing values: 1,958,341 cells
     Missing values akan tetap kosong (tidak diisi)

5  Mendeteksi outlier (Z-score > 3)...
    'Nomor WhatsApp (WA):': 1 outliers terdeteksi
     Total 1 outliers terdeteksi (tidak dihapus, hanya dicatat)

================================================================================
RINGKASAN PEMBERSIHAN
================================================================================
Baris: 55,838  55,838 (-0)
Kolom: 69  69 (-0)
Missing values: 1,958,341 cells (tetap kosong)
================================================================================

 Laporan Cleaning:
    Baris dihapus    : 0
    Kolom dihapus    : 0
    Baris akhir      : 55,838
    Kolom akhir      : 69




TAHAP 3: VISUALISASI MISSING VALUES


 Membuat visualisasi untuk: hasil survey  31 januari 2026

================================================================================
MEMBUAT VISUALISASI MISSING VALUES: hasil survey  31 januari 2026
================================================================================

1  Bar Chart: Missing Values per Kolom...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_values_barplot.png

2  Heatmap: Pattern Missing Values...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_heatmap.png

3  Pie Chart: Proporsi Missing vs Terisi...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_proportion_pie.png

4  Matrix: Missing Values Distribution...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_distribution.png

================================================================================
 VISUALISASI SELESAI
================================================================================




TAHAP 4: EXPORT HASIL KE EXCEL


 Menyimpan dataset yang telah dibersihkan...

    Menyimpan: hasil survey  31 januari 2026_cleaned.xlsx
    Baris: 55,838
    Kolom: 69
    Ukuran: 204.49 MB
    Tersimpan di: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx



====================================================================================================
RINGKASAN CLEANING
====================================================================================================

 Dataset: hasil survey  31 januari 2026
   Original : 55,838 baris x 69 kolom
   Cleaned  : 55,838 baris x 69 kolom

   Perubahan:
    Baris dihapus : 0
    Kolom dihapus : 0

   Detail pembersihan:
    Duplikat dihapus: 0 baris
    Kolom kosong dihapus: 0
    Kolom konstan dihapus: 0
    Missing values: 1,958,341 (tetap kosong)
    Outliers terdeteksi: 1

====================================================================================================
 CLEANING SELESAI!
====================================================================================================
Waktu selesai: 2026-02-05 16:03:27
Durasi: ~43 detik
====================================================================================================

 File Output:
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx

 Visualisasi Missing Values:
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_distribution.png
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_heatmap.png
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_proportion_pie.png
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  31 januari 2026_missing_values_barplot.png

====================================================================================================
 RINGKASAN MISSING VALUES
====================================================================================================

 Dataset: hasil survey  31 januari 2026
   Total kolom dengan missing: 64

   Top 5 Kolom dengan Missing Terbanyak:
   1. Tujuan Stasiun Kereta Cepat :
       Missing: 55,701 baris (99.75%)
   2. Asal Stasiun Kereta Cepat :
       Missing: 55,694 baris (99.74%)
   3. Tujuan Pelabuhan Penyeberangan :
       Missing: 55,397 baris (99.21%)
   4. Asal Pelabuhan Penyeberangan :
       Missing: 55,389 baris (99.2%)
   5. Transportasi utama apa yang akan Anda gunakan untuk perjalanan pulang/kembali dari libur lebaran?        
       Missing: 54,494 baris (97.59%)

====================================================================================================
 LANGKAH SELANJUTNYA:
====================================================================================================

1  BUKA FILE CLEANED
    Gunakan Excel atau pandas untuk membuka file
    Review data yang sudah dibersihkan
    Pastikan semua kolom sesuai kebutuhan

2  LAKUKAN EXPLORATORY DATA ANALYSIS (EDA)
    Analisis distribusi data
    Cari pattern dan insight
    Identifikasi kolom penting

3  TRANSFORMASI DATA (Opsional)
    Jika perlu untuk Machine Learning, jalankan:
    python run_transformation_only.py

4  DISKUSI DENGAN INSTRUKTUR
    Tunjukkan hasil cleaning
    Diskusikan tujuan analisis
    Tentukan langkah selanjutnya

====================================================================================================

