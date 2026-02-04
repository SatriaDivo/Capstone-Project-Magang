# LAPORAN HANDLING MISSING VALUES - PERBANDINGAN STRATEGI

**Waktu:** 2026-02-03 21:46:50 
**Dataset Input:** hasil survey 31 januari 2026_cleaned.xlsx

---

## DATASET ORIGINAL (SETELAH CLEANING)

| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 69 kolom |
| Total missing | 1,958,341 cells |
| Kolom dengan missing | 64 dari 69 |

---

## 1⃣ STRATEGI 1: HAPUS KOLOM >90% MISSING

### Spesifikasi
| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 53 kolom |
| Kolom dihapus | 16 |
| Total missing | 1,112,746 cells |

### Kelebihan
- Dataset lebih bersih (hapus kolom tidak informatif)
- Mengurangi dimensi tanpa kehilangan banyak informasi
- Cocok untuk analisis umum

### Kekurangan
- Masih ada missing values di kolom lain
- Perlu handling tambahan untuk kolom conditional

### Rekomendasi Penggunaan
- Analisis demografi
- Exploratory Data Analysis (EDA)
- Visualisasi

---

## 2⃣ STRATEGI 2: HAPUS KOLOM >75% MISSING

### Spesifikasi
| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 47 kolom |
| Kolom dihapus | 22 |
| Total missing | 820,683 cells |

### Kelebihan
- Dataset sangat bersih
- Fokus pada kolom dengan data lengkap
- Ideal untuk machine learning

### Kekurangan
- Kehilangan banyak kolom potensial
- Hilangnya informasi dari pertanyaan conditional

### Rekomendasi Penggunaan
- **Machine Learning modeling** 
- Analisis prediktif
- Clustering

---

## 3⃣ STRATEGI 3: FULL IMPUTATION

### Spesifikasi
| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 53 kolom |
| Kolom dihapus | 16 (hanya >90%) |
| Total missing | 0 cells (idealnya 0) |

### Kelebihan
- Tidak ada missing values
- Siap untuk ML tanpa preprocessing tambahan
- Mempertahankan lebih banyak kolom

### Kekurangan
- Data ter-impute mungkin tidak mencerminkan realita
- Bias dari metode imputation (median/mode)
- Menghilangkan informasi 'missing pattern'

### Rekomendasi Penggunaan
- Supervised learning (klasifikasi/regresi)
- Analisis yang membutuhkan dataset lengkap
- Baseline model

---

## PERBANDINGAN RINGKAS

| Metrik | Original | Strategy 1 | Strategy 2 | Strategy 3 |
|--------|----------|------------|------------|------------|
| Jumlah Baris | 55,838 | 55,838 | 55,838 | 55,838 |
| Jumlah Kolom | 69 | 53 | 47 | 53 |
| Total Missing | 1,958,341 | 1,112,746 | 820,683 | 0 |
| Kolom Dihapus | 0 | 16 | 22 | 16 |

---

## REKOMENDASI

### Untuk CAPSTONE PROJECT ini, disarankan:

#### 1. STRATEGI 1 untuk EXPLORATORY DATA ANALYSIS (EDA)
- Gunakan `dataset_strategy1_remove_90pct.xlsx`
- Fokus pada kolom yang informatif
- Analisis pattern, trend, insight

#### 2. STRATEGI 2 untuk MACHINE LEARNING MODELING 
- Gunakan `dataset_strategy2_remove_75pct.xlsx`
- Data bersih dengan kolom berkualitas
- Ideal untuk klasifikasi/clustering

#### 3. STRATEGI 3 sebagai BASELINE
- Gunakan `dataset_strategy3_full_imputation.xlsx`
- Perbandingan performa model
- Evaluasi impact imputation

---

## OUTPUT

**Folder:** `Processed_Datasets` 
**Total:** 3 XLSX files

---

**LAPORAN SELESAI**
