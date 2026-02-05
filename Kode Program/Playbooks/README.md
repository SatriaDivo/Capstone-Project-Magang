# 📚 Playbooks - Data Analysis Workflows

Folder ini berisi playbook terpisah untuk menjalankan setiap tahap data preparation sebelum EDA.

Urutan pipeline yang disarankan:
1) Playbooks (cleaning, analysis ringan, transformasi)
2) EDA (analisis mendalam dan insight bisnis)

## 📂 Struktur Folder

```
Playbooks/
│
├── run_cleaning_only.py         # Playbook: Cleaning data saja
├── run_transformation_only.py   # Playbook: Transformasi data saja
├── run_analysis_only.py         # Playbook: Analisis & visualisasi saja
├── visualize_per_column.py      # Visualisasi detail missing values
├── Output/                      # Output playbook (report, dataset, visualisasi)
│   ├── *.md                     # Log/output hasil eksekusi
│   ├── *.xlsx                   # Output dataset cleaned
│   ├── Visualizations/          # Visualisasi missing values
│   └── Visualizations_Per_Kolom/# Visualisasi per kolom
└── README.md                    # Dokumentasi ini
```

## 🎯 Playbook yang Tersedia

### 1️⃣ **Cleaning Only** - `run_cleaning_only.py`

**Fungsi:** Membersihkan data mentah dan menghasilkan file `_cleaned.xlsx`

**Input:** 
- File Excel dari folder `Data/`

**Output:**
- `Data/Processed/[nama_file]_cleaned.xlsx`

**Cara menjalankan:**
```bash
cd "Kode Program/Playbooks"
python run_cleaning_only.py
```

**Proses yang dilakukan:**
- ✅ Hapus duplikat
- ✅ Hapus kolom kosong
- ✅ Hapus kolom dengan nilai konstan
- ✅ Handle missing values (>50% dihapus, ≤50% diisi)
- ✅ Deteksi outlier (Z-score > 3)
- ✅ Export ke Excel

**Waktu eksekusi:** ~1-2 menit

---

### 2️⃣ **Transformation Only** - `run_transformation_only.py`

**Fungsi:** Transformasi data cleaned menjadi format siap Machine Learning

**Input:**
- File `_cleaned.xlsx` dari folder `Data/Processed/`

**Output:**
- `Data/Processed/[nama_file]_transformed.xlsx`

**Cara menjalankan:**
```bash
cd "Kode Program/Playbooks"
python run_transformation_only.py
```

**Proses yang dilakukan:**
- ✅ One-Hot Encoding (untuk kategori ≤10 unique values)
- ✅ Label Encoding (untuk kategori >10 unique values)
- ✅ RobustScaler (scaling kolom numerik)
- ✅ Feature Engineering (tambah fitur baru)
- ✅ Export ke Excel (semua kolom numerik)

**Waktu eksekusi:** ~30-60 detik

**⚠️ Catatan:** Harus menjalankan `run_cleaning_only.py` terlebih dahulu!

---

### 3️⃣ **Analysis Only** - `run_analysis_only.py`

**Fungsi:** Analisis data dan generate visualisasi

**Input:**
- File `_cleaned.xlsx` dari folder `Data/Processed/`

**Output:**
- Laporan analisis (printed di terminal)
- File visualisasi PNG di `Data/Visualizations/`

**Cara menjalankan:**
```bash
cd "Kode Program/Playbooks"
python run_analysis_only.py
```

**Proses yang dilakukan:**
- ✅ Analisis informasi dasar
- ✅ Statistik deskriptif
- ✅ Analisis missing values
- ✅ Analisis korelasi
- ✅ Analisis distribusi
- ✅ Generate histogram
- ✅ Generate bar charts
- ✅ Generate correlation heatmap

**Waktu eksekusi:** ~1-2 menit

**⚠️ Catatan:** Harus menjalankan `run_cleaning_only.py` terlebih dahulu!

---

## 🚀 Workflow Umum

### **Workflow Standar (Bertahap)**

```bash
# Step 1: Cleaning
cd "Kode Program/Playbooks"
python run_cleaning_only.py

# Step 2: Analisis (opsional, untuk eksplorasi)
python run_analysis_only.py

# Step 3: Transformasi (jika perlu ML)
python run_transformation_only.py
```

### **Workflow Full Pipeline**

Jika ingin semua tahap sekaligus, gunakan main.py di folder Scripts:

```bash
cd "Kode Program/Scripts"
python main.py
```

---

## 📊 Perbandingan Playbook vs Main Pipeline

| Aspek | Playbook (Playbooks/) | Main Pipeline (Scripts/) |
|-------|----------------------|--------------------------|
| **Fleksibilitas** | Tinggi - run per tahap | Rendah - semua sekaligus |
| **Kontrol** | Detail per tahap | Otomatis end-to-end |
| **Debugging** | Mudah isolasi masalah | Sulit pinpoint error |
| **Waktu** | Bisa skip tahap | Semua tahap dijalankan |
| **Use Case** | Development & testing | Production & automation |

---

## 💡 Tips Penggunaan

### **1. Untuk Eksplorasi Data**
```bash
# Hanya cleaning + analisis
python run_cleaning_only.py
python run_analysis_only.py
# Review hasil, diskusi dengan instruktur
```

### **2. Untuk Machine Learning**
```bash
# Cleaning + transformasi
python run_cleaning_only.py
python run_transformation_only.py
# Lanjut build model ML
```

### **3. Untuk Re-run Tahap Tertentu**
```bash
# Misal: Sudah ada cleaned.xlsx, tapi mau update visualisasi saja
python run_analysis_only.py

# Atau: Sudah ada cleaned.xlsx, mau coba parameter transformasi beda
python run_transformation_only.py
```

---

## 📁 File Output

Semua playbook menyimpan hasil ke:

- **Cleaned Dataset:** `Data/Processed/[nama]_cleaned.xlsx`
- **Transformed Dataset:** `Data/Processed/[nama]_transformed.xlsx`
- **Visualizations:** `Data/Visualizations/[nama]_*.png`

## 🔗 Keterkaitan Dengan EDA

Setelah selesai menjalankan playbook, lanjutkan EDA di folder `Kode Program/EDA`.
Output utama yang dibutuhkan EDA:
- File cleaned: `Data/Processed/[nama]_cleaned.xlsx`
- Visualisasi awal (opsional) di `Data/Visualizations/`

---

## 🔧 Troubleshooting

### **Error: No module named 'data_loader'**
**Solusi:** Pastikan folder `Scripts/` ada dan berisi semua module

### **Error: File _cleaned.xlsx not found**
**Solusi:** Jalankan `run_cleaning_only.py` terlebih dahulu

### **Error: Folder not found**
**Solusi:** Script akan otomatis create folder yang diperlukan

---

## 📞 Catatan

- Semua playbook **independent** - bisa dijalankan terpisah
- Import dari folder `Scripts/` - pastikan folder tersebut ada
- Error handling sudah disertakan di setiap playbook
- Logging detail untuk tracking progress

---

**Author:** Senior Data Scientist  
**Date:** 2026-02-03  
**Project:** Capstone Project Magang Makerindo
