# PANDUAN PENGGUNAAN PROCESSED DATASETS

**Tanggal Pembuatan:** 3 Februari 2026 
**Dibuat oleh:** `handle_missing_values.py` 
**Dataset Sumber:** `hasil survey 31 januari 2026_cleaned.xlsx` (55,838 × 69)

---

## GAMBARAN UMUM

Folder ini berisi **3 dataset hasil handling missing values** dengan strategi berbeda. Setiap strategi dirancang untuk kebutuhan analisis yang spesifik.

### Dataset Original:
- **Baris**: 55,838 responden
- **Kolom**: 69 variabel
- **Missing**: 1,958,341 cells (50.8%)
- **Kolom missing**: 64 dari 69 kolom

---

## 1⃣ DATASET STRATEGY 1 - REMOVE >90% MISSING

**File:** `dataset_strategy1_remove_90pct.xlsx`

### SPESIFIKASI
| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 53 kolom |
| Strategi | Hapus kolom yang missing >90% |
| Kolom dihapus | 16 kolom |
| Missing tersisa | 1,112,746 cells |
| % Missing | 37.4% |

### TUJUAN PENGGUNAAN
- Exploratory Data Analysis (EDA)
- Visualisasi data
- Analisis demografi
- Profiling responden

### KELEBIHAN
- Dataset lebih bersih (hapus kolom tidak informatif)
- Mengurangi dimensi tanpa kehilangan banyak informasi
- Cocok untuk analisis umum
- Mempertahankan kolom dengan data signifikan

### KEKURANGAN
- Masih ada missing values di kolom lain (37.4%)
- Perlu handling tambahan untuk analisis mendalam
- Tidak siap langsung untuk ML

### KAPAN DIGUNAKAN
- Fase awal analisis (understanding data)
- Membuat visualisasi distribusi
- Mencari pattern dan trend
- Analisis deskriptif

---

## 2⃣ DATASET STRATEGY 2 - REMOVE >75% MISSING

**File:** `dataset_strategy2_remove_75pct.xlsx`

### SPESIFIKASI
| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 47 kolom |
| Strategi | Hapus kolom yang missing >75% |
| Kolom dihapus | 22 kolom |
| Missing tersisa | 820,683 cells |
| % Missing | 31.3% |

### TUJUAN PENGGUNAAN
- **Machine Learning modeling (RECOMMENDED!)**
- Analisis prediktif
- Clustering & classification
- Feature engineering

### KELEBIHAN
- Dataset sangat bersih
- Fokus pada kolom berkualitas tinggi (>25% lengkap)
- Ideal untuk machine learning
- Lebih sedikit noise dari missing values
- Performa model lebih stabil

### KEKURANGAN
- Kehilangan 22 kolom potensial
- Hilangnya informasi dari pertanyaan conditional
- Masih perlu handling missing 31.3%

### KAPAN DIGUNAKAN
- Training model prediksi (klasifikasi/regresi)
- Clustering pemudik (segmentasi)
- Feature selection
- Cross-validation & model evaluation

---

## 3⃣ DATASET STRATEGY 3 - FULL IMPUTATION

**File:** `dataset_strategy3_full_imputation.xlsx`

### SPESIFIKASI
| Metrik | Value |
|--------|-------|
| Dimensi | 55,838 baris × 53 kolom |
| Strategi | Hapus >90%, lalu IMPUTASI SEMUA missing |
| Kolom dihapus | 16 kolom |
| Missing tersisa | 0 cells (100% LENGKAP!) |
| % Missing | 0% |

### METODE IMPUTATION
- **Kolom Numerik**: Median (robust terhadap outlier)
- **Kolom Kategorik**: Mode (nilai paling sering muncul)

### TUJUAN PENGGUNAAN
- Baseline model untuk perbandingan
- Supervised learning (klasifikasi/regresi)
- Analisis yang wajib dataset lengkap
- Algoritma yang tidak support missing values

### KELEBIHAN
- Tidak ada missing values sama sekali
- Siap untuk ML tanpa preprocessing tambahan
- Mempertahankan 53 kolom (lebih banyak dari Strategy 2)
- Kompatibel dengan semua algoritma ML

### KEKURANGAN
- Data ter-impute mungkin tidak mencerminkan realita
- Bias dari metode imputation (median/mode)
- Menghilangkan informasi 'missing pattern'
- Bisa overfitting jika imputation tidak tepat
- Artificial completeness (data sintetis)

### KAPAN DIGUNAKAN
- Baseline model (untuk benchmark)
- Algoritma yang strict no-missing (e.g., SVM, Neural Network)
- Perbandingan performa dengan Strategy 2
- Evaluasi impact imputation terhadap akurasi

---

## REKOMENDASI PENGGUNAAN

| FASE ANALISIS | DATASET YANG DIPAKAI | ALASAN |
|---------------|---------------------|--------|
| EDA & Visualisasi | Strategy 1 (53 kolom) | Banyak variabel, clean |
| Analisis Demografi | Strategy 1 (53 kolom) | Kolom demografi lengkap |
| **ML Modeling (PRIMARY)** | **Strategy 2 (47 kolom)** | Kualitas data terbaik |
| Clustering/Segmentasi | Strategy 2 (47 kolom) | Noise minimal |
| Baseline/Benchmark | Strategy 3 (0 missing) | Perbandingan performa |
| Deep Learning | Strategy 3 (0 missing) | No-missing requirement |

---

## BEST PRACTICES

### 1. MULAI DENGAN STRATEGY 1 untuk EDA
- Pahami distribusi data
- Identifikasi pattern missing
- Tentukan variabel penting

### 2. GUNAKAN STRATEGY 2 untuk ML MODELING
- Training model utama
- Hyperparameter tuning
- Feature engineering

### 3. BANDINGKAN DENGAN STRATEGY 3
- Apakah imputation meningkatkan akurasi?
- Berapa besar bias yang ditimbulkan?
- Model mana yang lebih robust?

### 4. DOKUMENTASI
- Catat preprocessing steps yang dilakukan
- Simpan transformasi untuk deployment
- Report hasil perbandingan strategi

---

## WORKFLOW YANG DISARANKAN

### FASE 1: EXPLORATORY DATA ANALYSIS
- **Load**: `dataset_strategy1_remove_90pct.xlsx`
- **Analisis**: Distribusi, korelasi, outlier
- **Output**: Visualisasi, insight, hypothesis

### FASE 2: FEATURE ENGINEERING
- **Load**: `dataset_strategy2_remove_75pct.xlsx`
- **Process**: Feature selection, scaling, encoding
- **Output**: Feature set optimal

### FASE 3: MODEL DEVELOPMENT
- **Load**: `dataset_strategy2_remove_75pct.xlsx`
- **Train**: Multiple algorithms (RF, XGBoost, etc.)
- **Validate**: Cross-validation, metrics

### FASE 4: BASELINE COMPARISON
- **Load**: `dataset_strategy3_full_imputation.xlsx`
- **Train**: Same algorithms as Phase 3
- **Compare**: Performance metrics

### FASE 5: MODEL SELECTION
- Pilih model terbaik
- Final evaluation
- Deployment preparation

---

## PERHATIAN PENTING

### 1. JANGAN MIXING DATASETS
- Pilih satu strategi untuk satu analisis
- Konsisten dari training hingga testing
- Dokumentasi dataset version yang dipakai

### 2. SPLIT DATA SETELAH LOAD
- Train/Test split SETELAH memilih strategi
- Jangan impute test set dengan train statistics
- Hindari data leakage

### 3. VALIDASI HASIL
- Cross-check insight dengan data original
- Pastikan imputation tidak mengubah insight
- Report limitation dari strategi yang dipilih

---

## DUKUNGAN

Jika ada pertanyaan atau issue dengan dataset:
1. Cek laporan lengkap: `LAPORAN_HANDLING_MISSING_20260203_214650.txt`
2. Review script: `handle_missing_values.py`
3. Konsultasi dengan pembimbing mengenai strategi terbaik

---

## METADATA

| Info | Value |
|------|-------|
| Generated by | `handle_missing_values.py` |
| Execution time | 2026-02-03 21:46:50 |
| Dataset version | cleaned (from `run_cleaning_only.py`) |
| Total files | 3 XLSX + 1 README |

---

**END OF DOCUMENTATION**
