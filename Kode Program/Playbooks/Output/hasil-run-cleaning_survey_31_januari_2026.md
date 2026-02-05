====================================================================================================
LAPORAN DATA CLEANING
====================================================================================================
Waktu Eksekusi: 2026-02-03 19:43:10 - 19:44:23
Dataset: hasil survey 31 januari 2026
====================================================================================================

 RINGKASAN DATASET
====================================================================================================

Input:
- File: hasil survey 31 januari 2026.xlsx
- Baris: 55,838
- Kolom: 69
- Ukuran Memori: 203.47 MB

Output:
- File: hasil survey 31 januari 2026_cleaned.xlsx
- Baris: 55,838 (tidak ada yang dihapus)
- Kolom: 69 (semua kolom dipertahankan)
- Ukuran Memori: 204.49 MB

Perubahan:
- Baris dihapus: 0
- Kolom dihapus: 0
- Duplikat dihapus: 0 baris
- Outliers terdeteksi: 1


====================================================================================================
 ANALISIS MISSING VALUES
====================================================================================================

Total Missing Values: 1,958,341 cells (tetap kosong, tidak diisi)
Total Kolom dengan Missing Values: 64 dari 69 kolom

Catatan: Missing values TIDAK DIISI agar data tetap asli untuk analisis lanjutan


----------------------------------------------------------------------------------------------------
Top 20 Kolom dengan Missing Values Terbanyak
----------------------------------------------------------------------------------------------------

1.  Tujuan Stasiun Kereta Cepat :
     Missing: 55,701 baris (99.75%)
     Terisi: 137 baris

2.  Asal Stasiun Kereta Cepat :
     Missing: 55,694 baris (99.74%)
     Terisi: 144 baris

3.  Tujuan Pelabuhan Penyeberangan :
     Missing: 55,397 baris (99.21%)
     Terisi: 441 baris

4.  Asal Pelabuhan Penyeberangan :
     Missing: 55,389 baris (99.20%)
     Terisi: 449 baris

5.  Transportasi utama apa yang akan Anda gunakan untuk perjalanan pulang/kembali dari libur lebaran?
     Missing: 54,494 baris (97.59%)
     Terisi: 1,344 baris

6.  Apakah ada rencana menambah orang pada saat balik kembali untuk ikut ke kota/daerah asal dari kampung halaman?
     Missing: 54,464 baris (97.54%)
     Terisi: 1,374 baris

7.  Tujuan Pelabuhan :
     Missing: 53,328 baris (95.50%)
     Terisi: 2,510 baris

8.  Asal Pelabuhan :
     Missing: 53,318 baris (95.49%)
     Terisi: 2,520 baris

9.  Tujuan Bandara :
     Missing: 51,857 baris (92.87%)
     Terisi: 3,981 baris

10. Asal Bandara :
     Missing: 51,852 baris (92.86%)
     Terisi: 3,986 baris

11. Rest Area
     Missing: 51,107 baris (91.53%)
     Terisi: 4,731 baris

12. Mana Jalur utama yang akan anda lewati?
    (Jika anda melalui Jalur jalan arteri/jalur utama lainnya atau Jalur alternatif lainnya/selain jalur utama, pilih lainnya)
     Missing: 51,382 baris (92.02%)
     Terisi: 4,456 baris

13. Tujuan Terminal Bus :
     Missing: 50,487 baris (90.42%)
     Terisi: 5,351 baris

14. Asal Terminal Bus :
     Missing: 50,473 baris (90.39%)
     Terisi: 5,365 baris

15. Tujuan Stasiun KA :
     Missing: 50,355 baris (90.18%)
     Terisi: 5,483 baris

16. Asal Stasiun KA :
     Missing: 50,322 baris (90.12%)
     Terisi: 5,516 baris

17. Dari media mana, anda mengetahui informasi terkait jalan tol?
     Missing: 49,511 baris (88.67%)
     Terisi: 6,327 baris

18. Apakah anda berencana melakukan istirahat di rest area jalan tol?
     Missing: 49,281 baris (88.26%)
     Terisi: 6,557 baris

19. Apabila diberlakukan rekayasa lalu lintas (seperti contra flow, one way dan sebagainya) apakah anda akan mengubah waktu jadwal perjalanan?
     Missing: 49,268 baris (88.24%)
     Terisi: 6,570 baris

20. Apabila diberlakukan discount tarif tol apakah anda akan mengubah waktu jadwal perjalanan?
     Missing: 49,256 baris (88.21%)
     Terisi: 6,582 baris


====================================================================================================
 DISTRIBUSI MISSING VALUES BERDASARKAN PERSENTASE
====================================================================================================

Kategori Missing 0-10%:    5 kolom
Kategori Missing 10-25%:   0 kolom
Kategori Missing 25-50%:  22 kolom
Kategori Missing 50-75%:  12 kolom
Kategori Missing 75-100%: 25 kolom

Total: 64 kolom dengan missing values


====================================================================================================
 OUTLIERS DETECTION
====================================================================================================

Kolom Numerik Dianalisis: 1 kolom (Nomor WhatsApp (WA):)

Outliers Terdeteksi (Z-score > 3):
- Nomor WhatsApp (WA):: 1 outlier
  
Total Outliers: 1 (tidak dihapus, hanya dicatat untuk referensi)


====================================================================================================
 FILE OUTPUT
====================================================================================================

Dataset Cleaned:
 D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx

Visualisasi Missing Values:
 D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations\hasil survey  31 januari 2026_missing_values_barplot.png
 D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations\hasil survey  31 januari 2026_missing_heatmap.png
 D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations\hasil survey  31 januari 2026_missing_proportion_pie.png
 D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations\hasil survey  31 januari 2026_missing_distribution.png


====================================================================================================
 REKOMENDASI
====================================================================================================

1. REVIEW KOLOM DENGAN MISSING > 50%
   - 37 kolom memiliki lebih dari 50% missing values
   - Pertimbangkan untuk menghapus kolom dengan missing > 90% (25 kolom)
   - Atau isi missing values sesuai kebutuhan analisis

2. ANALISIS PATTERN MISSING VALUES
   - Buka visualisasi heatmap untuk melihat pattern missing
   - Identifikasi apakah missing values bersifat random atau sistematis

3. DISKUSI DENGAN INSTRUKTUR
   - Tunjukkan visualisasi missing values
   - Diskusikan strategi handling missing values
   - Tentukan kolom mana yang penting untuk analisis

4. LANGKAH SELANJUTNYA
   - Untuk analisis deskriptif: gunakan file cleaned.xlsx
   - Untuk machine learning: perlu transformasi data
   - Pertimbangkan imputation atau removal kolom dengan missing tinggi


====================================================================================================
 CATATAN PENTING
====================================================================================================

 Data asli tetap dipertahankan (tidak ada perubahan)
 Missing values tetap kosong untuk fleksibilitas analisis
 Semua 69 kolom original dipertahankan
 Tidak ada duplikat data yang ditemukan
 1 outlier pada kolom Nomor WhatsApp terdeteksi (normal untuk nomor telepon)

Data siap untuk:
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Diskusi dengan stakeholder
- Transformasi lanjutan untuk ML


====================================================================================================
END OF REPORT
====================================================================================================
Generated: 2026-02-03 19:44:23
Script: run_cleaning_only.py
====================================================================================================

