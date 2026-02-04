"""
HANDLING MISSING VALUES - STRATEGI & EKSEKUSI
==============================================

Script ini mengimplementasikan strategi handling missing values berdasarkan:
1. Analisis missing values dari tahap cleaning
2. Struktur conditional survey
3. Kebutuhan analisis lanjutan

Strategi:
---------
A. HAPUS KOLOM (>90% missing) - 25 kolom
   Kolom dengan missing >90% tidak informatif dan berpotensi bias
   
B. PERTAHANKAN KOLOM CONDITIONAL (75-90% missing) - 12 kolom
   Missing karena conditional logic survey (tidak perlu diisi)
   
C. IMPUTATION SELECTIVE (50-75% missing) - 22 kolom
   Isi missing jika diperlukan untuk analisis tertentu
   
D. PERTAHANKAN KOLOM LENGKAP (<50% missing) - 10 kolom
   Data relatif lengkap, siap untuk analisis

Output:
-------
- Dataset dengan strategi 1: Hapus kolom >90% missing
- Dataset dengan strategi 2: Hapus kolom >75% missing  
- Dataset dengan strategi 3: Full imputation
- Laporan lengkap

"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

# Path
INPUT_PATH = Path(r"D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx")
OUTPUT_FOLDER = Path(__file__).parent / "Output" / "Processed_Datasets"
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Threshold
THRESHOLD_HAPUS_TINGGI = 90  # Hapus jika >90% missing
THRESHOLD_HAPUS_SEDANG = 75  # Hapus jika >75% missing
THRESHOLD_IMPUTATION = 50    # Imputation jika 50-75% missing


def load_data():
    """Load cleaned dataset"""
    print("=" * 100)
    print("HANDLING MISSING VALUES - STRATEGI & EKSEKUSI")
    print("=" * 100)
    print(f"\n⏳ Memuat data dari: {INPUT_PATH.name}")
    
    df = pd.read_excel(INPUT_PATH)
    print(f"✅ Data dimuat: {df.shape[0]:,} baris × {df.shape[1]} kolom")
    
    return df


def analyze_missing_structure(df):
    """Analisis struktur missing values"""
    print("\n" + "=" * 100)
    print("📊 ANALISIS STRUKTUR MISSING VALUES")
    print("=" * 100)
    
    missing_info = []
    
    for col in df.columns:
        total = len(df)
        missing = df[col].isna().sum()
        filled = total - missing
        pct_missing = (missing / total) * 100
        
        missing_info.append({
            'Kolom': col,
            'Total': total,
            'Missing': missing,
            'Terisi': filled,
            'Pct_Missing': pct_missing
        })
    
    missing_df = pd.DataFrame(missing_info).sort_values('Pct_Missing', ascending=False)
    
    # Kategorisasi
    kategori_90plus = missing_df[missing_df['Pct_Missing'] > 90]
    kategori_75_90 = missing_df[(missing_df['Pct_Missing'] > 75) & (missing_df['Pct_Missing'] <= 90)]
    kategori_50_75 = missing_df[(missing_df['Pct_Missing'] > 50) & (missing_df['Pct_Missing'] <= 75)]
    kategori_25_50 = missing_df[(missing_df['Pct_Missing'] > 25) & (missing_df['Pct_Missing'] <= 50)]
    kategori_0_25 = missing_df[(missing_df['Pct_Missing'] > 0) & (missing_df['Pct_Missing'] <= 25)]
    kategori_0 = missing_df[missing_df['Pct_Missing'] == 0]
    
    print(f"\nKategori Missing Values:")
    print(f"  >90% missing:    {len(kategori_90plus):2d} kolom  → HAPUS")
    print(f"  75-90% missing:  {len(kategori_75_90):2d} kolom  → CONDITIONAL (pertahankan)")
    print(f"  50-75% missing:  {len(kategori_50_75):2d} kolom  → IMPUTATION SELECTIVE")
    print(f"  25-50% missing:  {len(kategori_25_50):2d} kolom  → PERTAHANKAN")
    print(f"  0-25% missing:   {len(kategori_0_25):2d} kolom  → PERTAHANKAN")
    print(f"  0% missing:      {len(kategori_0):2d} kolom  → PERTAHANKAN")
    
    return missing_df, {
        '90plus': kategori_90plus,
        '75_90': kategori_75_90,
        '50_75': kategori_50_75,
        '25_50': kategori_25_50,
        '0_25': kategori_0_25,
        '0': kategori_0
    }


def strategy_1_remove_high_missing(df, missing_df):
    """Strategi 1: Hapus kolom dengan >90% missing"""
    print("\n" + "=" * 100)
    print("📋 STRATEGI 1: HAPUS KOLOM >90% MISSING")
    print("=" * 100)
    
    # Identifikasi kolom yang akan dihapus
    cols_to_remove = missing_df[missing_df['Pct_Missing'] > THRESHOLD_HAPUS_TINGGI]['Kolom'].tolist()
    
    print(f"\nKolom yang akan dihapus: {len(cols_to_remove)}")
    for i, col in enumerate(cols_to_remove, 1):
        pct = missing_df[missing_df['Kolom'] == col]['Pct_Missing'].values[0]
        print(f"  {i:2d}. {col[:80]} ({pct:.2f}% missing)")
    
    # Hapus kolom
    df_strategy1 = df.drop(columns=cols_to_remove)
    
    print(f"\n✅ Dataset setelah penghapusan:")
    print(f"   Sebelum: {df.shape[0]:,} baris × {df.shape[1]} kolom")
    print(f"   Sesudah: {df_strategy1.shape[0]:,} baris × {df_strategy1.shape[1]} kolom")
    print(f"   Kolom dihapus: {len(cols_to_remove)}")
    
    # Save
    output_path = OUTPUT_FOLDER / "dataset_strategy1_remove_90pct.xlsx"
    df_strategy1.to_excel(output_path, index=False)
    print(f"\n💾 Tersimpan: {output_path.name}")
    
    return df_strategy1, cols_to_remove


def strategy_2_remove_medium_missing(df, missing_df):
    """Strategi 2: Hapus kolom dengan >75% missing"""
    print("\n" + "=" * 100)
    print("📋 STRATEGI 2: HAPUS KOLOM >75% MISSING")
    print("=" * 100)
    
    # Identifikasi kolom yang akan dihapus
    cols_to_remove = missing_df[missing_df['Pct_Missing'] > THRESHOLD_HAPUS_SEDANG]['Kolom'].tolist()
    
    print(f"\nKolom yang akan dihapus: {len(cols_to_remove)}")
    print("(Termasuk kategori >90% dan 75-90%)")
    
    # Hapus kolom
    df_strategy2 = df.drop(columns=cols_to_remove)
    
    print(f"\n✅ Dataset setelah penghapusan:")
    print(f"   Sebelum: {df.shape[0]:,} baris × {df.shape[1]} kolom")
    print(f"   Sesudah: {df_strategy2.shape[0]:,} baris × {df_strategy2.shape[1]} kolom")
    print(f"   Kolom dihapus: {len(cols_to_remove)}")
    
    # Save
    output_path = OUTPUT_FOLDER / "dataset_strategy2_remove_75pct.xlsx"
    df_strategy2.to_excel(output_path, index=False)
    print(f"\n💾 Tersimpan: {output_path.name}")
    
    return df_strategy2, cols_to_remove


def strategy_3_full_imputation(df, missing_df):
    """Strategi 3: Imputation untuk semua kolom dengan missing <90%"""
    print("\n" + "=" * 100)
    print("📋 STRATEGI 3: FULL IMPUTATION (<90% MISSING)")
    print("=" * 100)
    
    # Hapus dulu kolom >90% missing
    cols_to_remove = missing_df[missing_df['Pct_Missing'] > 90]['Kolom'].tolist()
    df_strategy3 = df.drop(columns=cols_to_remove).copy()
    
    print(f"\n1️⃣  Tahap 1: Hapus kolom >90% missing")
    print(f"   Kolom dihapus: {len(cols_to_remove)}")
    print(f"   Dataset: {df_strategy3.shape[0]:,} × {df_strategy3.shape[1]}")
    
    # Imputation
    print(f"\n2️⃣  Tahap 2: Imputation untuk kolom dengan missing")
    
    imputed_cols = []
    for col in df_strategy3.columns:
        if df_strategy3[col].isna().sum() > 0:
            # Tentukan metode imputation berdasarkan tipe data
            if df_strategy3[col].dtype in ['int64', 'float64']:
                # Numerik: isi dengan median
                median_val = df_strategy3[col].median()
                df_strategy3[col].fillna(median_val, inplace=True)
                imputed_cols.append((col, 'median', median_val))
            else:
                # Kategorikal: isi dengan mode atau 'Unknown'
                if df_strategy3[col].mode().shape[0] > 0:
                    mode_val = df_strategy3[col].mode()[0]
                    df_strategy3[col].fillna(mode_val, inplace=True)
                    imputed_cols.append((col, 'mode', mode_val))
                else:
                    df_strategy3[col].fillna('Unknown', inplace=True)
                    imputed_cols.append((col, 'unknown', 'Unknown'))
    
    print(f"   Kolom yang di-impute: {len(imputed_cols)}")
    
    # Verifikasi
    missing_after = df_strategy3.isna().sum().sum()
    print(f"\n✅ Hasil imputation:")
    print(f"   Missing values setelah imputation: {missing_after}")
    print(f"   Dataset: {df_strategy3.shape[0]:,} × {df_strategy3.shape[1]}")
    
    # Save
    output_path = OUTPUT_FOLDER / "dataset_strategy3_full_imputation.xlsx"
    df_strategy3.to_excel(output_path, index=False)
    print(f"\n💾 Tersimpan: {output_path.name}")
    
    return df_strategy3, imputed_cols


def generate_comparison_report(df_original, df_s1, df_s2, df_s3, missing_df):
    """Generate comparison report untuk semua strategi"""
    print("\n" + "=" * 100)
    print("📝 MEMBUAT LAPORAN PERBANDINGAN")
    print("=" * 100)
    
    report_path = OUTPUT_FOLDER.parent / f"LAPORAN_HANDLING_MISSING_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write("LAPORAN HANDLING MISSING VALUES - PERBANDINGAN STRATEGI\n")
        f.write("=" * 100 + "\n")
        f.write(f"Waktu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Dataset Input: {INPUT_PATH.name}\n")
        f.write("=" * 100 + "\n\n")
        
        # Original dataset
        f.write("📊 DATASET ORIGINAL (SETELAH CLEANING)\n")
        f.write("-" * 100 + "\n")
        f.write(f"Dimensi: {df_original.shape[0]:,} baris × {df_original.shape[1]} kolom\n")
        f.write(f"Total missing: {df_original.isna().sum().sum():,} cells\n")
        f.write(f"Kolom dengan missing: {(missing_df['Pct_Missing'] > 0).sum()} dari {len(df_original.columns)}\n")
        f.write("\n")
        
        # Strategy 1
        f.write("=" * 100 + "\n")
        f.write("STRATEGI 1: HAPUS KOLOM >90% MISSING\n")
        f.write("=" * 100 + "\n")
        f.write(f"Dimensi: {df_s1.shape[0]:,} baris × {df_s1.shape[1]} kolom\n")
        f.write(f"Kolom dihapus: {df_original.shape[1] - df_s1.shape[1]}\n")
        f.write(f"Total missing: {df_s1.isna().sum().sum():,} cells\n")
        f.write("\nKelebihan:\n")
        f.write("  + Dataset lebih bersih (hapus kolom tidak informatif)\n")
        f.write("  + Mengurangi dimensi tanpa kehilangan banyak informasi\n")
        f.write("  + Cocok untuk analisis umum\n")
        f.write("\nKekurangan:\n")
        f.write("  - Masih ada missing values di kolom lain\n")
        f.write("  - Perlu handling tambahan untuk kolom conditional\n")
        f.write("\nRekomendasi Penggunaan:\n")
        f.write("  → Analisis demografi\n")
        f.write("  → Exploratory Data Analysis (EDA)\n")
        f.write("  → Visualisasi\n")
        f.write("\n")
        
        # Strategy 2
        f.write("=" * 100 + "\n")
        f.write("STRATEGI 2: HAPUS KOLOM >75% MISSING\n")
        f.write("=" * 100 + "\n")
        f.write(f"Dimensi: {df_s2.shape[0]:,} baris × {df_s2.shape[1]} kolom\n")
        f.write(f"Kolom dihapus: {df_original.shape[1] - df_s2.shape[1]}\n")
        f.write(f"Total missing: {df_s2.isna().sum().sum():,} cells\n")
        f.write("\nKelebihan:\n")
        f.write("  + Dataset sangat bersih\n")
        f.write("  + Fokus pada kolom dengan data lengkap\n")
        f.write("  + Ideal untuk machine learning\n")
        f.write("\nKekurangan:\n")
        f.write("  - Kehilangan banyak kolom potensial\n")
        f.write("  - Hilangnya informasi dari pertanyaan conditional\n")
        f.write("\nRekomendasi Penggunaan:\n")
        f.write("  → Machine Learning modeling\n")
        f.write("  → Analisis prediktif\n")
        f.write("  → Clustering\n")
        f.write("\n")
        
        # Strategy 3
        f.write("=" * 100 + "\n")
        f.write("STRATEGI 3: FULL IMPUTATION\n")
        f.write("=" * 100 + "\n")
        f.write(f"Dimensi: {df_s3.shape[0]:,} baris × {df_s3.shape[1]} kolom\n")
        f.write(f"Kolom dihapus: {df_original.shape[1] - df_s3.shape[1]} (hanya >90%)\n")
        f.write(f"Total missing: {df_s3.isna().sum().sum():,} cells (idealnya 0)\n")
        f.write("\nKelebihan:\n")
        f.write("  + Tidak ada missing values\n")
        f.write("  + Siap untuk ML tanpa preprocessing tambahan\n")
        f.write("  + Mempertahankan lebih banyak kolom\n")
        f.write("\nKekurangan:\n")
        f.write("  - Data ter-impute mungkin tidak mencerminkan realita\n")
        f.write("  - Bias dari metode imputation (median/mode)\n")
        f.write("  - Menghilangkan informasi 'missing pattern'\n")
        f.write("\nRekomendasi Penggunaan:\n")
        f.write("  → Supervised learning (klasifikasi/regresi)\n")
        f.write("  → Analisis yang membutuhkan dataset lengkap\n")
        f.write("  → Baseline model\n")
        f.write("\n")
        
        # Comparison table
        f.write("=" * 100 + "\n")
        f.write("PERBANDINGAN RINGKAS\n")
        f.write("=" * 100 + "\n")
        f.write(f"{'Metrik':<30} {'Original':<15} {'Strategy 1':<15} {'Strategy 2':<15} {'Strategy 3':<15}\n")
        f.write("-" * 100 + "\n")
        f.write(f"{'Jumlah Baris':<30} {df_original.shape[0]:>14,} {df_s1.shape[0]:>14,} {df_s2.shape[0]:>14,} {df_s3.shape[0]:>14,}\n")
        f.write(f"{'Jumlah Kolom':<30} {df_original.shape[1]:>14} {df_s1.shape[1]:>14} {df_s2.shape[1]:>14} {df_s3.shape[1]:>14}\n")
        f.write(f"{'Total Missing':<30} {df_original.isna().sum().sum():>14,} {df_s1.isna().sum().sum():>14,} {df_s2.isna().sum().sum():>14,} {df_s3.isna().sum().sum():>14,}\n")
        f.write(f"{'Kolom Dihapus':<30} {0:>14} {df_original.shape[1] - df_s1.shape[1]:>14} {df_original.shape[1] - df_s2.shape[1]:>14} {df_original.shape[1] - df_s3.shape[1]:>14}\n")
        f.write("\n")
        
        # Recommendation
        f.write("=" * 100 + "\n")
        f.write("💡 REKOMENDASI\n")
        f.write("=" * 100 + "\n\n")
        f.write("Untuk CAPSTONE PROJECT ini, disarankan:\n\n")
        f.write("1. STRATEGI 1 untuk EXPLORATORY DATA ANALYSIS (EDA)\n")
        f.write("   → Gunakan dataset_strategy1_remove_90pct.xlsx\n")
        f.write("   → Fokus pada kolom yang informatif\n")
        f.write("   → Analisis pattern, trend, insight\n\n")
        
        f.write("2. STRATEGI 2 untuk MACHINE LEARNING MODELING\n")
        f.write("   → Gunakan dataset_strategy2_remove_75pct.xlsx\n")
        f.write("   → Data bersih dengan kolom berkualitas\n")
        f.write("   → Ideal untuk klasifikasi/clustering\n\n")
        
        f.write("3. STRATEGI 3 sebagai BASELINE\n")
        f.write("   → Gunakan dataset_strategy3_full_imputation.xlsx\n")
        f.write("   → Perbandingan performa model\n")
        f.write("   → Evaluasi impact imputation\n\n")
        
        f.write("=" * 100 + "\n")
        f.write(f"Output folder: {OUTPUT_FOLDER}\n")
        f.write("=" * 100 + "\n")
    
    print(f"✅ Laporan tersimpan: {report_path.name}")
    return report_path


def main():
    """Main execution"""
    start_time = datetime.now()
    
    # Load
    df = load_data()
    
    # Analyze
    missing_df, categories = analyze_missing_structure(df)
    
    # Execute strategies
    df_s1, removed_s1 = strategy_1_remove_high_missing(df, missing_df)
    df_s2, removed_s2 = strategy_2_remove_medium_missing(df, missing_df)
    df_s3, imputed_s3 = strategy_3_full_imputation(df, missing_df)
    
    # Generate comparison report
    report_path = generate_comparison_report(df, df_s1, df_s2, df_s3, missing_df)
    
    # Summary
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print("\n" + "=" * 100)
    print("✅ HANDLING MISSING VALUES SELESAI")
    print("=" * 100)
    print(f"\n⏱️  Waktu eksekusi: {duration:.2f} detik")
    print(f"\n📁 Output folder: {OUTPUT_FOLDER}")
    print(f"\n📊 Dataset yang dihasilkan:")
    print(f"   1. dataset_strategy1_remove_90pct.xlsx ({df_s1.shape[1]} kolom)")
    print(f"   2. dataset_strategy2_remove_75pct.xlsx ({df_s2.shape[1]} kolom)")
    print(f"   3. dataset_strategy3_full_imputation.xlsx ({df_s3.shape[1]} kolom)")
    print(f"\n📝 Laporan: {report_path.name}")
    print("\n" + "=" * 100)


if __name__ == "__main__":
    main()
