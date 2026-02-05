# Capstone Project: Analisis Data Perjalanan Mudik Lebaran 2026

> **Magang Makerindo** | **Periode:** Januari - Februari 2026

---

## TENTANG PROJECT

Project ini adalah analisis komprehensif terhadap pola perilaku masyarakat Indonesia dalam merencanakan perjalanan mudik Lebaran 2026. Menggunakan data survei dari **55,838 responden** dengan **69 variabel**, analisis mencakup aspek demografis, preferensi transportasi, pola perjalanan, dan preferensi kebijakan pemerintah.

**Tujuan Analisis:**
- Memahami profil dan perilaku pemudik Indonesia
- Mengidentifikasi pola perjalanan dan preferensi moda transportasi
- Memberikan insight untuk perencanaan infrastruktur dan kebijakan
- Melakukan segmentasi pemudik untuk strategi yang lebih targeted

---

## HASIL UTAMA

### Tingkat Partisipasi Mudik
- **63.84%** responden (35,486 orang) berencana mudik Lebaran 2026
- **Peningkatan 24.75%** dibanding tahun 2025 (dari 50.94% → 63.84%)
- Margin of error: **±0.40%** (95% confidence interval: 63.44% - 64.24%)

### Moda Transportasi Terpopuler
1. **Mobil Pribadi** - 19.82% (7,032 pemudik)
2. **Kereta Api Antar Kota** - 15.39% (5,462 pemudik)
3. **Bus** - 14.88% (5,279 pemudik)
4. **Sepeda Motor** - 12.41% (4,402 pemudik)
5. **Pesawat** - 11.15% (3,957 pemudik)

### Koridor Mudik Tersibuk
- **Asal:** Jabodetabek (Jakarta Timur, Bekasi, Bogor, Jakarta Selatan, Jakarta Barat)
- **Tujuan:** Jawa Tengah & DIY (Kebumen, Yogyakarta, Banyumas, Bandung)

### Waktu Puncak Arus Mudik
- **Keberangkatan:** H-3 (Rabu 18 Maret 2026) - 13.51% pemudik
- **Kepulangan:** H+5 (Jumat 27 Maret 2026) - 16.81% pemudik

---

## SEGMENTASI PEMUDIK

Analisis K-Means Clustering mengidentifikasi **4 segmen utama** pemudik:

| Segment | Size | Karakteristik Utama |
|---------|------|---------------------|
| **Budget Travelers** | 26.7% | Sensitif harga, penghasilan ≤ Rp 2.5 juta, pilih moda ekonomis |
| **Middle-Class Family** | 6.3% | Penghasilan Rp 2.5-10 juta, fokus kenyamanan & keluarga |
| **Premium Travelers** | 9.7% | Penghasilan > Rp 10 juta, prioritas kecepatan & premium service |
| **Flexible Commuters** | 19.5% | Penghasilan menengah, waktu perjalanan fleksibel |

---

## DELIVERABLES

### Dataset Processed
- 6 dataset hasil cleaning & transformasi (cleaned, transformed, 3 strategi missing values)
- Dataset siap untuk analisis statistik dan machine learning

### Analisis EDA
- 7 dimensi analisis lengkap (Demografi, Perjalanan, Kebijakan, Statistical, Comparative, Segmentation, Missing Values)
- 25 visualisasi data (grafik PNG)
- 8 laporan hasil analisis (format Markdown)

### Segmentasi & Insight
- 4 segmen pemudik hasil K-Means Clustering
- Analisis statistik rigor (Chi-Square, Confidence Intervals, Correlation)
- Insight bisnis untuk pemerintah dan operator transportasi

### Dokumentasi
- Laporan komprehensif (Markdown + Word Document dengan gambar)
- README lengkap untuk setiap tahap (Playbooks, Scripts, EDA)

---

## INSIGHT BISNIS

### Untuk Pemerintah
- Potensi revenue **Rp 6.87 Miliar** dari premium services
- Kebutuhan subsidi **Rp 4.74 Miliar** untuk Budget Travelers
- **Net surplus: Rp 2.13 Miliar** untuk pembangunan infrastruktur
- WFA Policy didukung **52.81%** responden

### Untuk Operator Transportasi
- Peluang **dynamic pricing** untuk spread demand
- **Family packages** untuk segment Middle-Class (6.3%)
- **VIP services** untuk segment Premium (9.7%)
- Fokus **capacity planning** pada koridor Jabodetabek-Jateng

---

## KUALITAS DATA

| Metrik | Value |
|--------|-------|
| **Sample Size** | 55,838 responden |
| **Margin of Error** | ±0.40% (95% CI) |
| **Kelengkapan Data** | >99.5% untuk variabel utama |
| **Statistical Significance** | p < 0.001 (Chi-Square tests) |
| **Overall Quality Score** | 90/100 (EXCELLENT) |

---

## TOOLS & TEKNOLOGI

**Programming:** Python 3.13  
**Data Processing:** Pandas, NumPy  
**Visualization:** Matplotlib, Seaborn  
**Statistical Analysis:** SciPy  
**Machine Learning:** Scikit-learn (K-Means, PCA)  
**File I/O:** openpyxl, python-docx  

---

## LINK DOKUMEN

**Laporan Detail:** [LAPORAN_EDA_LENGKAP.md](LAPORAN_EDA_LENGKAP.md)  
**Laporan Word (dengan gambar):** [Laporan_EDA_Lengkap_Dengan_Gambar.docx](Laporan_EDA_Lengkap_Dengan_Gambar.docx)  
**Visualisasi:** [Kode Program/EDA/Output/Visualizations/](Kode%20Program/EDA/Output/Visualizations/)  
**Processed Datasets:** [Data/Processed/](Data/Processed/)

---

**Magang Makerindo - Capstone Project Team**  
**Last Updated:** 5 Februari 2026

