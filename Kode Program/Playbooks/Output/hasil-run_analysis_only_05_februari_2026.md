python : D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../Scripts\data_analyzer.py:253: 
UserWarning: Tight layout not applied. The bottom and top margins cannot be made large enough to accommodate 
all Axes decorations.
At line:1 char:117
+ ... nv:PYTHONIOENCODING="utf-8"; python run_analysis_only.py 2>&1 | Out-F ...
+                                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (D:\Pribadi\Maga...es decorations.:String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError
 
  plt.tight_layout()
D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../Scripts\data_analyzer.py:253: 
UserWarning: Glyph 9 (	) missing from font(s) Arial.
  plt.tight_layout()
D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../Scripts\data_analyzer.py:256: 
UserWarning: Glyph 9 (	) missing from font(s) Arial.
  plt.savefig(output_path, dpi=100, bbox_inches='tight')

====================================================================================================
PLAYBOOK: ANALISIS & VISUALISASI DATA
====================================================================================================
Waktu mulai: 2026-02-05 16:28:10
====================================================================================================




TAHAP 1: MEMUAT DATA CLEANED DARI EXCEL


 Ditemukan 1 file cleaned:

 Membaca: hasil survey  31 januari 2026_cleaned.xlsx
    Berhasil dimuat: 55,838 baris  37 kolom
    Ukuran memori: 159.96 MB




TAHAP 2: ANALISIS DATA


 Menganalisis dataset: hasil survey  31 januari 2026

================================================================================
ANALISIS DATASET: hasil survey  31 januari 2026
================================================================================

 INFORMASI DASAR
--------------------------------------------------------------------------------
    Dimensi: 55,838 baris  37 kolom
    Ukuran memori: 159.96 MB
    Duplikat: 0 baris
    Kolom numerik: 1
    Kolom kategorikal: 36

 RINGKASAN STATISTIK
--------------------------------------------------------------------------------
       Nomor WhatsApp (WA):
count          5.583800e+04
mean           1.729424e+12
std            3.544838e+14
min           -8.533638e+10
25%            8.139321e+10
50%            8.522589e+10
75%            8.593318e+10
max            8.374729e+16

 ANALISIS MISSING VALUES
--------------------------------------------------------------------------------
    Tidak ada missing values

 ANALISIS KORELASI
--------------------------------------------------------------------------------
   Tidak cukup kolom numerik untuk analisis korelasi

 ANALISIS DISTRIBUSI
--------------------------------------------------------------------------------

   Kolom Numerik: 1
    Nomor WhatsApp (WA):: Skewness=236.152, Kurtosis=55790.845

   Kolom Kategorikal: 36
    Response ID: 55838 kategori unik
     Top 3: 697c5088c8e9a38d6cb0f190 (1), 697c505b25a8827f468439e5 (1), 697c504ec8e9a38d6cb0efb0 (1)
    Submission Date: 10066 kategori unik
     Top 3: 26/01/2026, 16.13 (63), 26/01/2026, 16.12 (61), 26/01/2026, 16.14 (58)
    IP Address: 37932 kategori unik
     Top 3: ::ffff:127.0.0.1 (8427), 103.188.119.66 (146), 202.47.80.21 (141)
    User Agent: 4752 kategori unik
     Top 3: Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 (21041), Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36 (8357), Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/29.0 Chrome/136.0.0.0 Mobile Safari/537.36 (3263)
    Berapa usia Anda saat ini? : 14 kategori unik
     Top 3: d.	25  29 tahun (10848), e.	30  34 tahun (10176), c.	20  24 tahun (9194)




TAHAP 3: GENERATE VISUALISASI


 Membuat visualisasi untuk: hasil survey  31 januari 2026

================================================================================
MEMBUAT VISUALISASI: hasil survey  31 januari 2026
================================================================================

1  Membuat histogram untuk kolom numerik...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  31 januari 2026_distributions.png

2  Membuat bar chart untuk kolom kategorikal...
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  31 januari 2026_Response ID_barplot.png
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  31 januari 2026_Submission Date_barplot.png
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  31 januari 2026_IP Address_barplot.png
    Disimpan: D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations\hasil survey  31 januari 2026_User Agent_barplot.png
     Error pada Berapa usia Anda saat ini? : [Errno 22] Invalid argument: 'D:\\Pribadi\\Magang Makerindo\\Capstone Project\\Kode Program\\Playbooks\\../../Data/Visualizations\\hasil survey  31 januari 2026_Berapa usia Anda saat ini? _barplot.png'

================================================================================



====================================================================================================
RINGKASAN ANALISIS
====================================================================================================

 Dataset: hasil survey  31 januari 2026

   Informasi Dasar:
    Dimensi       : 55,838 baris  37 kolom
    Ukuran memori : 159.96 MB
    Duplikat      : 0 baris
    Kolom numerik : 1
    Kolom kategorikal: 36

    Tidak ada missing values

====================================================================================================
 ANALISIS & VISUALISASI SELESAI!
====================================================================================================
Waktu selesai: 2026-02-05 16:28:28
====================================================================================================

 Visualisasi tersimpan di:
   D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\../../Data/Visualizations

   Total 5 file visualisasi:
    hasil survey  31 januari 2026_distributions.png
    hasil survey  31 januari 2026_IP Address_barplot.png
    hasil survey  31 januari 2026_Response ID_barplot.png
    hasil survey  31 januari 2026_Submission Date_barplot.png
    hasil survey  31 januari 2026_User Agent_barplot.png

====================================================================================================
 LANGKAH SELANJUTNYA:
====================================================================================================

1  REVIEW VISUALISASI
    Buka file PNG di folder Data/Visualizations
    Identifikasi pattern menarik
    Catat insight yang ditemukan

2  DISKUSI DENGAN INSTRUKTUR
    Presentasikan hasil analisis
    Diskusikan insight yang ditemukan
    Tentukan fokus analisis lanjutan

3  ANALISIS LANJUTAN (Opsional)
    Transformasi untuk ML: python run_transformation_only.py
    Build model ML jika sudah ada tujuan yang jelas

====================================================================================================



