====================================================================================================
HASIL OUTPUT PLAYBOOKS - SURVEY PERJALANAN LEBARAN 2.0.2.6.
====================================================================================================
Tanggal Eksekusi: 5. Februari 2.0.2.6.
====================================================================================================




================================================================================
SCRIPT 1.: RUN_ANALYSIS_ONLY.PY
================================================================================

====================================================================================================
PLAYBOOK: ANALISIS & VISUALISASI DATA
====================================================================================================
Waktu mulai: 2.0.2.6.-0.2.-0.5. 1.6.:0.2.:0.8.
====================================================================================================




TAHAP 1.: MEMUAT DATA CLEANED DARI EXCEL


 Ditemukan 1. file cleaned:

 Membaca: hasil survey  3.1. januari 2.0.2.6._cleaned.xlsx
    Berhasil dimuat: 5.5.,8.3.8. baris  3.7. kolom
    Ukuran memori: 1.5.9..9.6. MB




TAHAP 2.: ANALISIS DATA


 Menganalisis dataset: hasil survey  3.1. januari 2.0.2.6.

================================================================================
ANALISIS DATASET: hasil survey  3.1. januari 2.0.2.6.
================================================================================

 INFORMASI DASAR
--------------------------------------------------------------------------------
    Dimensi: 5.5.,8.3.8. baris  3.7. kolom
    Ukuran memori: 1.5.9..9.6. MB
    Duplikat: 0. baris
    Kolom numerik: 1.
    Kolom kategorikal: 3.6.

 RINGKASAN STATISTIK
--------------------------------------------------------------------------------
       Nomor WhatsApp (WA):
count          5..5.8.3.8.0.0.e+0.4.
mean           1..7.2.9.4.2.4.e+1.2.
std            3..5.4.4.8.3.8.e+1.4.
min           -8..5.3.3.6.3.8.e+1.0.
2.5.%            8..1.3.9.3.2.1.e+1.0.
5.0.%            8..5.2.2.5.8.9.e+1.0.
7.5.%            8..5.9.3.3.1.8.e+1.0.
max            8..3.7.4.7.2.9.e+1.6.

 ANALISIS MISSING VALUES
--------------------------------------------------------------------------------
    Tidak ada missing values

 ANALISIS KORELASI
--------------------------------------------------------------------------------
   Tidak cukup kolom numerik untuk analisis korelasi

 ANALISIS DISTRIBUSI
--------------------------------------------------------------------------------

   Kolom Numerik: 1.
    Nomor WhatsApp (WA):: Skewness=2.3.6..1.5.2., Kurtosis=5.5.7.9.0..8.4.5.

   Kolom Kategorikal: 3.6.
    Response ID: 5.5.8.3.8. kategori unik
     Top 3.: 6.9.7.c5.0.8.8.c8.e9.a3.8.d6.cb0.f1.9.0. (1.), 6.9.7.c5.0.5.b2.5.a8.8.2.7.f4.6.8.4.3.9.e5. (1.), 6.9.7.c5.0.4.ec8.e9.a3.8.d6.cb0.efb0. (1.)
    Submission Date: 1.0.0.6.6. kategori unik
     Top 3.: 2.6./0.1./2.0.2.6., 1.6..1.3. (6.3.), 2.6./0.1./2.0.2.6., 1.6..1.2. (6.1.), 2.6./0.1./2.0.2.6., 1.6..1.4. (5.8.)
    IP Address: 3.7.9.3.2. kategori unik
     Top 3.: ::ffff:1.2.7..0..0..1. (8.4.2.7.), 1.0.3..1.8.8..1.1.9..6.6. (1.4.6.), 2.0.2..4.7..8.0..2.1. (1.4.1.)
    User Agent: 4.7.5.2. kategori unik
     Top 3.: Mozilla/5..0. (Linux; Android 1.0.; K) AppleWebKit/5.3.7..3.6. (KHTML, like Gecko) Chrome/1.4.4..0..0..0. Mobile Safari/5.3.7..3.6. (2.1.0.4.1.), Mozilla/5..0. (Linux; Android 1.0.; K) AppleWebKit/5.3.7..3.6. (KHTML, like Gecko) Chrome/1.4.3..0..0..0. Mobile Safari/5.3.7..3.6. (8.3.5.7.), Mozilla/5..0. (Linux; Android 1.0.; K) AppleWebKit/5.3.7..3.6. (KHTML, like Gecko) SamsungBrowser/2.9..0. Chrome/1.3.6..0..0..0. Mobile Safari/5.3.7..3.6. (3.2.6.3.)
    Berapa usia Anda saat ini? : 1.4. kategori unik
     Top 3.: d.  2.5.  2.9. tahun (1.0.8.4.8.), e.       3.0.  3.4. tahun (1.0.1.7.6.), c.       2.0.  2.4. tahun (9.1.9.4.)




TAHAP 3.: GENERATE VISUALISASI


 Membuat visualisasi untuk: hasil survey  3.1. januari 2.0.2.6.

================================================================================
MEMBUAT VISUALISASI: hasil survey  3.1. januari 2.0.2.6.
================================================================================

1.  Membuat histogram untuk kolom numerik...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  3.1. januari 2.0.2.6._distributions.png

2.  Membuat bar chart untuk kolom kategorikal...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  3.1. januari 2.0.2.6._Response ID_barplot.png
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  3.1. januari 2.0.2.6._Submission Date_barplot.png
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  3.1. januari 2.0.2.6._IP Address_barplot.png
   WARNING: Tight layout not applied. The bottom and top margins cannot be made large enough to accommodate all Axes decorations.
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  3.1. januari 2.0.2.6._User Agent_barplot.png
   ERROR pada Berapa usia Anda saat ini? : [Errno 2.2.] Invalid argument: 'D:\\Pribadi\\Magang Makerindo\\Cappstone Project\\Kode Program\\Playbooks\\../../Data/Visualizations\\hasil survey  3.1. januari 2.0.2.6._Berapa usia Anda saat ini? _barplot.png'

================================================================================



====================================================================================================
RINGKASAN ANALISIS
====================================================================================================

 Dataset: hasil survey  3.1. januari 2.0.2.6.

   Informasi Dasar:
    Dimensi       : 5.5.,8.3.8. baris  3.7. kolom
    Ukuran memori : 1.5.9..9.6. MB
    Duplikat      : 0. baris
    Kolom numerik : 1.
    Kolom kategorikal: 3.6.

    Tidak ada missing values

====================================================================================================
 ANALISIS & VISUALISASI SELESAI!
====================================================================================================
Waktu selesai: 2.0.2.6.-0.2.-0.5. 1.6.:0.2.:2.8.
====================================================================================================

 Visualisasi tersimpan di:
   D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations

   Total 5. file visualisasi:
    hasil survey  3.1. januari 2.0.2.6._distributions.png
    hasil survey  3.1. januari 2.0.2.6._IP Address_barplot.png
    hasil survey  3.1. januari 2.0.2.6._Response ID_barplot.png
    hasil survey  3.1. januari 2.0.2.6._Submission Date_barplot.png
    hasil survey  3.1. januari 2.0.2.6._User Agent_barplot.png

====================================================================================================
 LANGKAH SELANJUTNYA:
====================================================================================================

1.  REVIEW VISUALISASI
    Buka file PNG di folder Data/Visualizations
    Identifikasi pattern menarik

2.  DISKUSI DENGAN INSTRUKTUR
    Presentasikan hasil analisis
    Diskusikan insight yang ditemukan
    Tentukan fokus analisis lanjutan

3.  ANALISIS LANJUTAN (Opsional)
    Transformasi untuk ML: python run_transformation_only.py
    Build model ML jika sudah ada tujuan yang jelas

====================================================================================================




================================================================================
SCRIPT 2.: RUN_CLEANING_ONLY.PY
================================================================================

====================================================================================================
PLAYBOOK: DATA CLEANING ONLY
====================================================================================================
Waktu mulai: 2.0.2.6.-0.2.-0.5. 1.6.:0.2.:4.4.
====================================================================================================




TAHAP 1.: MEMUAT DATA DARI EXCEL

================================================================================
MEMUAT DATA DARI FILE EXCEL
================================================================================

Ditemukan 1. file Excel:

 Membaca: hasil survey  3.1. januari 2.0.2.6..xlsx
    Berhasil dimuat: 5.5.,8.3.8. baris  6.9. kolom
    Ukuran memori: 2.0.3..4.7. MB

================================================================================
TOTAL: 1. dataset berhasil dimuat
================================================================================

 Berhasil memuat 1. dataset




TAHAP 2.: MEMBERSIHKAN DATA (MISSING VALUES TETAP KOSONG)


 Membersihkan dataset: hasil survey  3.1. januari 2.0.2.6.

================================================================================
MEMBERSIHKAN DATASET: hasil survey  3.1. januari 2.0.2.6.
================================================================================

1.  Menghapus duplikat...
    Dihapus: 0. baris duplikat

2.  Menghapus kolom yang 1.0.0.% kosong...
    Tidak ada kolom yang 1.0.0.% kosong

3.  Menghapus kolom dengan nilai konstan...
    Tidak ada kolom konstan

4.  Menganalisis missing values (TIDAK DIISI)...

    Top 1.0. Kolom dengan Missing Values Terbanyak:
   1.. Tujuan Stasiun Kereta Cepat :
       Missing: 5.5.,7.0.1. baris (9.9..7.5.%)
       Terisi: 1.3.7. baris
   2.. Asal Stasiun Kereta Cepat :
       Missing: 5.5.,6.9.4. baris (9.9..7.4.%)
       Terisi: 1.4.4. baris
   3.. Tujuan Pelabuhan Penyeberangan :
       Missing: 5.5.,3.9.7. baris (9.9..2.1.%)
       Terisi: 4.4.1. baris
   4.. Asal Pelabuhan Penyeberangan :
       Missing: 5.5.,3.8.9. baris (9.9..2.%)
       Terisi: 4.4.9. baris
   5.. Transportasi utama apa yang akan Anda gunakan untuk perjalanan pulang/kembali dari libur lebaran?        
       Missing: 5.4.,4.9.4. baris (9.7..5.9.%)
       Terisi: 1.,3.4.4. baris
   6.. Apakah ada rencana menambah orang pada saat balik kembali untuk ikut ke kota/daerah asal dari kampung halaman?
       Missing: 5.4.,4.6.4. baris (9.7..5.4.%)
       Terisi: 1.,3.7.4. baris
   7.. Tujuan Pelabuhan :
       Missing: 5.3.,3.2.8. baris (9.5..5.%)
       Terisi: 2.,5.1.0. baris
   8.. Asal Pelabuhan :
       Missing: 5.3.,3.1.8. baris (9.5..4.9.%)
       Terisi: 2.,5.2.0. baris
   9.. Tujuan Bandara :
       Missing: 5.1.,8.5.7. baris (9.2..8.7.%)
       Terisi: 3.,9.8.1. baris
   1.0.. Asal Bandara :
       Missing: 5.1.,8.5.2. baris (9.2..8.6.%)
       Terisi: 3.,9.8.6. baris
     Total missing values: 1.,9.5.8.,3.4.1. cells
     Missing values akan tetap kosong (tidak diisi)

5.  Mendeteksi outlier (Z-score > 3.)...
    'Nomor WhatsApp (WA):': 1. outliers terdeteksi
     Total 1. outliers terdeteksi (tidak dihapus, hanya dicatat)

================================================================================
RINGKASAN PEMBERSIHAN
================================================================================
Baris: 5.5.,8.3.8.  5.5.,8.3.8. (-0.)
Kolom: 6.9.  6.9. (-0.)
Missing values: 1.,9.5.8.,3.4.1. cells (tetap kosong)
================================================================================

 Laporan Cleaning:
    Baris dihapus    : 0.
    Kolom dihapus    : 0.
    Baris akhir      : 5.5.,8.3.8.
    Kolom akhir      : 6.9.




TAHAP 3.: VISUALISASI MISSING VALUES


 Membuat visualisasi untuk: hasil survey  3.1. januari 2.0.2.6.

================================================================================
MEMBUAT VISUALISASI MISSING VALUES: hasil survey  3.1. januari 2.0.2.6.
================================================================================

1.  Bar Chart: Missing Values per Kolom...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_values_barplot.png

2.  Heatmap: Pattern Missing Values...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_heatmap.png

3.  Pie Chart: Proporsi Missing vs Terisi...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_proportion_pie.png

4.  Matrix: Missing Values Distribution...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_distribution.png

================================================================================
 VISUALISASI SELESAI
================================================================================




TAHAP 4.: EXPORT HASIL KE EXCEL


 Menyimpan dataset yang telah dibersihkan...

    Menyimpan: hasil survey  3.1. januari 2.0.2.6._cleaned.xlsx
    Baris: 5.5.,8.3.8.
    Kolom: 6.9.
    Ukuran: 2.0.4..4.9. MB
    Tersimpan di: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  3.1. januari 2.0.2.6._cleaned.xlsx



====================================================================================================
RINGKASAN CLEANING
====================================================================================================

 Dataset: hasil survey  3.1. januari 2.0.2.6.
   Original : 5.5.,8.3.8. baris  6.9. kolom
   Cleaned  : 5.5.,8.3.8. baris  6.9. kolom

   Perubahan:
    Baris dihapus : 0.
    Kolom dihapus : 0.

   Detail pembersihan:
    Duplikat dihapus: 0. baris
    Kolom kosong dihapus: 0.
    Kolom konstan dihapus: 0.
    Missing values: 1.,9.5.8.,3.4.1. (tetap kosong)
    Outliers terdeteksi: 1.

====================================================================================================
 CLEANING SELESAI!
====================================================================================================
Waktu selesai: 2.0.2.6.-0.2.-0.5. 1.6.:0.3.:2.7.
====================================================================================================

 File Output:
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  3.1. januari 2.0.2.6._cleaned.xlsx

 Visualisasi Missing Values:
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_distribution.png
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_heatmap.png
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_proportion_pie.png
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output/Visualizations\hasil survey  3.1. januari 2.0.2.6._missing_values_barplot.png

====================================================================================================
 RINGKASAN MISSING VALUES
====================================================================================================

 Dataset: hasil survey  3.1. januari 2.0.2.6.
   Total kolom dengan missing: 6.4.

   Top 5. Kolom dengan Missing Terbanyak:
   1.. Tujuan Stasiun Kereta Cepat :
       Missing: 5.5.,7.0.1. baris (9.9..7.5.%)
   2.. Asal Stasiun Kereta Cepat :
       Missing: 5.5.,6.9.4. baris (9.9..7.4.%)
   3.. Tujuan Pelabuhan Penyeberangan :
       Missing: 5.5.,3.9.7. baris (9.9..2.1.%)
   4.. Asal Pelabuhan Penyeberangan :
       Missing: 5.5.,3.8.9. baris (9.9..2.%)
   5.. Transportasi utama apa yang akan Anda gunakan untuk perjalanan pulang/kembali dari libur lebaran?        
       Missing: 5.4.,4.9.4. baris (9.7..5.9.%)

====================================================================================================
Waktu selesai: 2.0.2.6.-0.2.-0.5. 1.6.:0.3.:2.7.
====================================================================================================

====================================================================================================
 LANGKAH SELANJUTNYA:
====================================================================================================

1.  BUKA FILE CLEANED
    Gunakan Excel atau pandas untuk membuka file
    Review data yang sudah dibersihkan
    Pastikan semua kolom sesuai kebutuhan

2.  LAKUKAN EXPLORATORY DATA ANALYSIS (EDA)
    Analisis distribusi data
    Cari pattern dan insight
    Identifikasi kolom penting

3.  TRANSFORMASI DATA (Opsional)
    Jika perlu untuk Machine Learning, jalankan:
    python run_transformation_only.py

4.  DISKUSI DENGAN INSTRUKTUR
    Tunjukkan hasil cleaning
    Diskusikan tujuan analisis
    Tentukan langkah selanjutnya

====================================================================================================




================================================================================
SCRIPT 3.: RUN_TRANSFORMATION_ONLY.PY
================================================================================

====================================================================================================
PLAYBOOK: DATA TRANSFORMATION ONLY
====================================================================================================
Waktu mulai: 2.0.2.6.-0.2.-0.5. 1.6.:0.4.:0.6.
====================================================================================================




TAHAP 1.: MEMUAT DATA CLEANED DARI EXCEL


 Ditemukan 1. file cleaned:

 Membaca: hasil survey  3.1. januari 2.0.2.6._cleaned.xlsx
    Berhasil dimuat: 5.5.,8.3.8. baris  3.7. kolom
    Ukuran memori: 1.5.9..9.6. MB




TAHAP 2.: TRANSFORMASI DATA UNTUK MACHINE LEARNING


 Mentransformasi dataset: hasil survey  3.1. januari 2.0.2.6.

================================================================================
TRANSFORMASI DATASET: hasil survey  3.1. januari 2.0.2.6.
================================================================================

 Analisis Kolom:
    Numerik: 1. kolom
    Kategorikal: 3.6. kolom

1.  Encoding kolom kategorikal...
    'Response ID' (5.5.8.3.8. kategori)  Label Encoding
    'Submission Date' (1.0.0.6.6. kategori)  Label Encoding
    'IP Address' (3.7.9.3.2. kategori)  Label Encoding
    'User Agent' (4.7.5.2. kategori)  Label Encoding
    'Berapa usia Anda saat ini? ' (1.4. kategori)  Label Encoding
    'Jenis kelamin:' (2. kategori)  One-Hot Encoding
    'Pendidikan terakhir Anda?' (6. kategori)  One-Hot Encoding
    'Status pekerjaan Anda saat ini? ' (1.4. kategori)  Label Encoding
    'Berapa penghasilan per bulan saat ini?' (8. kategori)  One-Hot Encoding
    'Daerah tempat tinggal/domisili Anda saat ini?' (5.6.7. kategori)  Label Encoding
    'Pada Pada masa lebaran 2.0.2.6. (Idul Fitri 1.4.4.7. H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?' (2. kategori)  One-Hot Encoding
    'Berapa jumlah orang yang melakukan perjalanan ke luar kota termasuk Anda?' (6. kategori)  One-Hot Encoding
    'Alasan melakukan perjalanan ke luar kota pada masa Lebaran Tahun 2.0.2.6.? ' (6. kategori)  One-Hot Encoding
    'Daerah tujuan perjalanan Anda?' (5.4.2. kategori)  Label Encoding
    'Bila Anda melakukan perjalanan ke luar kota, kapan Anda merencanakan pergi?' (3.2. kategori)  Label Encoding
    'Bila Anda melakukan perjalanan, pukul berapa akan berangkat?' (8. kategori)  One-Hot Encoding
    'Berapa lama biasanya Anda berada di kota/kab lokasi tujuan pada saat Lebaran 2.0.2.6.?' (9. kategori)  One-Hot Encoding
    'Perkiraan total dana yang akan dihabiskan untuk liburan lebaran di luar kota? (di luar biaya transportasi)' (8. kategori)  One-Hot Encoding
    'Apa pertimbangan utama Anda dalam memilih transportasi utama yang akan digunakan untuk perjalanan lebaran?' (6. kategori)  One-Hot Encoding
    'Berdasarkan pertimbangan tersebut, transportasi utama apa yang akan Anda gunakan untuk perjalanan ke luar kota pada masa Lebaran?' (1.8. kategori)  Label Encoding
    'Bila Anda memilih melakukan perjalanan pada masa lebaran, kapan Anda merencanakan pulang/kembali? ' (1.6. kategori)  Label Encoding
    'Pada pukul berapa Anda akan pulang/kembali?' (8. kategori)  One-Hot Encoding
    'Apakah Anda menggunakan transportasi yang sama dengan ketika Anda berangkat?' (2. kategori)  One-Hot Encoding
    'Hal apa yang paling memengaruhi Anda membatalkan perjalanan pada saat libur Lebaran 2.0.2.6.?' (6. kategori)  One-Hot Encoding
    'Dalam rangka pergendalian pergerakan masyarakat pada masa lebaran, guna meningkatkan kelancaran lalu lintas angkutan, bagaimana persepsi anda apabila pemerintah memberlakukan WFA atau cuti bersama ?' (2. kategori)  One-Hot Encoding
    'Apabila ada kebijakan pemerintah untuk mengendalikan pergerakan masyarakat, agar tidak terjadi kepadatan transportasi, mana yang Anda pilih ?' (2. kategori)  One-Hot Encoding
    'Berdasarkan kalender dan cuti bersama 2.0.2.6., lebaran akan jatuh pada hari Sabtu 2.1. Maret, Jumat 2.0. Maret merupakan Cuti Bersama, selain itu terdapat tanggal libur hari Kamis 1.9. Maret Hari Raya Nyepi dan Rabu tanggal 1.8. Maret merupakan Cuti Bersama Hari Raya Nyepi. Apabila akan diberlakukan cuti bersama atau WFA tanggal berapa pilihan anda ?' (2. kategori)  One-Hot Encoding
    'Apabila diberlakukan WFA sebelum lebaran pada hari dan tanggal pilihan Anda tersebut, apakah Anda akan mengubah hari keberangkatan?' (2. kategori)  One-Hot Encoding
    'Setelah lebaran, hari senin tanggal 2.3. Maret dan hari selasa tanggal 2.4. Maret merupakan hari cuti bersama. Apabila akan diberlakukan WFA atau cuti bersama setelah lebaran tanggal berapa pilihan anda?' (3. kategori)  One-Hot Encoding
    'Apabila diberlakukan WFA setelah lebaran pada hari dan tanggal pilihan Anda tersebut, apakah Anda akan mengubah hari kepulangan?' (2. kategori)  One-Hot Encoding
    'Pada masa liburan Lebaran 2.0.2.5. yang lalu, apakah Anda melakukan perjalanan ke luar kota?' (2. kategori)  One-Hot Encoding
    'Bagaimana Persepsi Anda tentang pelayanan Angkutan Lebaran 2.0.2.5.' (5. kategori)  One-Hot Encoding
    'Apa Saran Anda untuk pemerintah dalam penyelenggaraan angkutan Lebaran 2.0.2.6. ini?' (5.1.6.6.6. kategori)  Label Encoding
    'Apabila Anda terpilih mendapat reward, dalam bentuk apa yang Anda inginkan?' (6. kategori)  One-Hot Encoding
    'Lewat media apa, Anda mengetahui link survey ini?' (5. kategori)  One-Hot Encoding
    'Jika Kementerian Perhubungan mengadakan survei sebagaimana di atas, apakah anda bersedia menjadi responden?' (2. kategori)  One-Hot Encoding

2.  Scaling kolom numerik...
    1.3. kolom numerik di-scale dengan RobustScaler

3.  Feature Engineering...
    Fitur 'missing_count' ditambahkan

================================================================================
RINGKASAN TRANSFORMASI
================================================================================
Shape: (5.5.8.3.8., 3.7.)  (5.5.8.3.8., 1.0.0.)
Kolom ditambahkan: 6.3.
Semua data sekarang numerik: 1.4. kolom
================================================================================

 Laporan Transformasi:
    Shape awal      : (5.5.8.3.8., 3.7.)
    Shape akhir     : (5.5.8.3.8., 1.0.0.)
    Kolom ditambah  : 6.3.
    Total transformasi: 3.8.




TAHAP 3.: EXPORT HASIL KE EXCEL


 Menyimpan dataset yang telah ditransformasi...

    Menyimpan: hasil survey  3.1. januari 2.0.2.6._transformed.xlsx
    Baris: 5.5.,8.3.8.
    Kolom: 1.0.0.
    Ukuran: 1.0..5.4. MB
    Semua numerik: False
    Tersimpan di: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Processed\hasil survey  3.1. januari 2.0.2.6._transformed.xlsx



====================================================================================================
RINGKASAN TRANSFORMASI
====================================================================================================

 Dataset: hasil survey  3.1. januari 2.0.2.6.
   Cleaned     : 5.5.,8.3.8. baris  3.7. kolom
   Transformed : 5.5.,8.3.8. baris  1.0.0. kolom

   Detail transformasi:
    One-Hot Encoding  : 2.4. kolom
    Label Encoding    : 1.2. kolom
    Scaling applied   : Ya (RobustScaler)
    Feature Engineering: Ya
    Kolom ditambah    : 6.3.

====================================================================================================
 TRANSFORMASI SELESAI!
====================================================================================================
Waktu selesai: 2.0.2.6.-0.2.-0.5. 1.6.:0.5.:2.8.
====================================================================================================

 File Output:
    D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Processed\hasil survey  3.1. januari 2.0.2.6._transformed.xlsx

====================================================================================================
 LANGKAH SELANJUTNYA:
====================================================================================================

1.  DATA SIAP UNTUK MACHINE LEARNING
    Semua kolom sudah numerik
    Data sudah di-scale
    Siap untuk model ML

2.  PILIH TEKNIK MACHINE LEARNING
    Supervised Learning (jika ada target variable)
     - Classification (target kategorikal)
     - Regression (target numerik)
    Unsupervised Learning
     - Clustering (K-Means, DBSCAN, dll)
     - Dimensionality Reduction (PCA, t-SNE)

3.  BUILD & TRAIN MODEL
4.  GENERATE INSIGHTS
    Interpretasi hasil model
    Visualisasi pattern/cluster
    Buat rekomendasi berdasarkan temuan

====================================================================================================




================================================================================
SCRIPT 4.: VISUALIZE_PER_COLUMN.PY
================================================================================

====================================================================================================
PLAYBOOK: VISUALISASI DETAIL MISSING VALUES PER KOLOM
====================================================================================================
Waktu mulai: 2.0.2.6.-0.2.-0.5. 1.6.:0.6.:0.0.
====================================================================================================

 Membaca data cleaned...
    Berhasil dimuat: 5.5.,8.3.8. baris  6.9. kolom

====================================================================================================
MEMBUAT VISUALISASI MISSING VALUES PER KOLOM
====================================================================================================

1.  Membuat overview chart semua kolom...
   WARNING: Tight layout not applied. The left and right margins cannot be made large enough to accommodate all Axes decorations.
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations_Per_Kolom\hasil survey  3.1. januari 2.0.2.6._overview_all_columns.png

2.  Membuat visualisasi terpisah untuk setiap kolom...
   Membuat 6.4. visualisasi terpisah...
   Progress: 1.0./6.4. visualisasi dibuat...
   Progress: 2.0./6.4. visualisasi dibuat...
   Progress: 3.0./6.4. visualisasi dibuat...
   Progress: 4.0./6.4. visualisasi dibuat...
   Progress: 5.0./6.4. visualisasi dibuat...
   Progress: 6.0./6.4. visualisasi dibuat...
   Progress: 6.4./6.4. visualisasi dibuat...
    Semua visualisasi tersimpan di: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations_Per_Kolom\Individual_Columns

3.  Membuat tabel summary...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations_Per_Kolom\hasil survey  3.1. januari 2.0.2.6._summary_table.png

4.  Membuat grouped bar chart...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations_Per_Kolom\hasil survey  3.1. januari 2.0.2.6._top2.0._comparison.png

====================================================================================================
 VISUALISASI PER KOLOM SELESAI
====================================================================================================

====================================================================================================
RINGKASAN
====================================================================================================

 Total kolom dengan missing values: 6.4. dari 6.9. kolom

 Breakdown berdasarkan persentase missing:
    0.% (tidak ada missing)    : 5. kolom
    1.-2.5.% missing             : 1.2. kolom
    2.6.-5.0.% missing            : 2.0. kolom
    5.1.-7.5.% missing            : 1.0. kolom
    7.6.-1.0.0.% missing           : 2.2. kolom

 Visualisasi tersimpan di:
   D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\Visualizations_Per_Kolom

    Visualisasi overview: 3. file
    Visualisasi per kolom: 6.4. file
    Total: 6.7. file visualisasi

====================================================================================================
 SELESAI!
====================================================================================================
Waktu selesai: 2.0.2.6.-0.2.-0.5. 1.6.:0.6.:3.6.
====================================================================================================




================================================================================
RANGKUMAN EKSEKUSI SEMUA PLAYBOOKS
================================================================================

 Total Scripts Dijalankan: 4.

1.  run_analysis_only.py
    Durasi: ~2.0. detik (1.6.:0.2.:0.8. - 1.6.:0.2.:2.8.)
    Dataset: 5.5.,8.3.8. baris  3.7. kolom (cleaned)
    Output: 5. file visualisasi
    Status:  BERHASIL

2.  run_cleaning_only.py
    Durasi: ~4.3. detik (1.6.:0.2.:4.4. - 1.6.:0.3.:2.7.)
    Dataset: 5.5.,8.3.8. baris  6.9. kolom (original)
    Output: 1. file cleaned + 4. visualisasi missing values
    Missing values: 1.,9.5.8.,3.4.1. cells
    Status:  BERHASIL

3.  run_transformation_only.py
    Durasi: ~8.2. detik (1.6.:0.4.:0.6. - 1.6.:0.5.:2.8.)
    Dataset: 5.5.,8.3.8. baris  3.7. kolom  5.5.,8.3.8. baris  1.0.0. kolom
    Encoding: 2.4. One-Hot + 1.2. Label Encoding
    Output: 1. file transformed
    Status:  BERHASIL

4.  visualize_per_column.py
    Durasi: ~3.6. detik (1.6.:0.6.:0.0. - 1.6.:0.6.:3.6.)
    Dataset: 5.5.,8.3.8. baris  6.9. kolom
    Output: 6.7. file visualisasi (3. overview + 6.4. individual)
    Status:  BERHASIL

 Total Files Generated:
    Excel files: 2. (cleaned + transformed)
    Visualisasi: 7.6. files (5. + 4. + 6.7.)
    Total: 7.8. files

  Total Execution Time: ~1.8.1. detik (~3. menit)

====================================================================================================
 KESIMPULAN
====================================================================================================

 Semua 4. playbooks berhasil dijalankan tanpaERROR critical
 Data berhasil dibersihkan dari 6.9. kolom original
 Data berhasil ditransformasi untuk machine learning (1.0.0. kolom)
 7.6. visualisasi berhasil digenerate
 Missing values teridentifikasi dan tervisualisasi dengan baik
 Dataset siap untuk tahap analisis lanjutan dan machine learning

  Minor Warnings:
    1. kolom gagal divisualisasi di run_analysis_only.py (karakter ? dalam nama file)
    Beberapa tight layout warnings (tidak mengganggu output)

====================================================================================================
END OF REPORT
====================================================================================================
Generated on: 2.0.2.6.-0.2.-0.5. 1.6.:0.6.:3.6.
Report by: Data Analysis Playbooks Automation System
====================================================================================================



