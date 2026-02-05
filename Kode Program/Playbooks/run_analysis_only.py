"""
Playbook: Analisis & Visualisasi Data
======================================
Script khusus untuk melakukan analisis dan visualisasi data

Input: File _cleaned.xlsx dari folder Data/Processed
Output: 
- Laporan analisis (printed)
- File visualisasi di folder Data/Visualizations

Tahapan:
1. Load Data Cleaned dari Excel
2. Analisis Data (statistik, distribusi, korelasi)
3. Generate Visualisasi
4. Tampilkan Insights

"""

import os
import sys
from datetime import datetime
import pandas as pd

# Tambahkan path ke folder Scripts
SCRIPT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Scripts")
sys.path.insert(0, SCRIPT_DIR)

# Import module yang diperlukan
from data_analyzer import DataAnalyzer


def main():
    """Fungsi utama untuk analisis dan visualisasi"""
    
    print("\n" + "=" * 100)
    print("PLAYBOOK: ANALISIS & VISUALISASI DATA")
    print("=" * 100)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 100)
    
    # ========================================
    # KONFIGURASI PATH
    # ========================================
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    INPUT_FOLDER = os.path.join(BASE_DIR, "../../Data/Processed")
    VIZ_FOLDER = os.path.join(BASE_DIR, "../../Data/Visualizations")
    
    # Pastikan folder ada
    if not os.path.exists(INPUT_FOLDER):
        print(f"\n❌ Error: Folder tidak ditemukan: {INPUT_FOLDER}")
        print("   Jalankan cleaning terlebih dahulu: python run_cleaning_only.py")
        return 1
    
    os.makedirs(VIZ_FOLDER, exist_ok=True)
    
    try:
        # ========================================
        # TAHAP 1: LOAD DATA CLEANED
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 1: MEMUAT DATA CLEANED DARI EXCEL")
        print("🔹" * 50)
        
        # Cari file _cleaned.xlsx
        cleaned_files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith('_cleaned.xlsx')]
        
        if not cleaned_files:
            print(f"\n❌ Error: Tidak ada file _cleaned.xlsx di folder: {INPUT_FOLDER}")
            print("   Jalankan cleaning terlebih dahulu: python run_cleaning_only.py")
            return 1
        
        print(f"\n✅ Ditemukan {len(cleaned_files)} file cleaned:")
        
        cleaned_datasets = {}
        for file in cleaned_files:
            file_path = os.path.join(INPUT_FOLDER, file)
            dataset_name = file.replace('_cleaned.xlsx', '')
            
            print(f"\n📂 Membaca: {file}")
            df = pd.read_excel(file_path)
            cleaned_datasets[dataset_name] = df
            
            print(f"   ✓ Berhasil dimuat: {df.shape[0]:,} baris × {df.shape[1]} kolom")
            print(f"   ✓ Ukuran memori: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        
        # ========================================
        # TAHAP 2: ANALISIS DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 2: ANALISIS DATA")
        print("🔹" * 50)
        
        analyzer = DataAnalyzer(output_folder=VIZ_FOLDER)
        analysis_results = {}
        
        for name, df in cleaned_datasets.items():
            print(f"\n📊 Menganalisis dataset: {name}")
            analysis_results[name] = analyzer.analyze_dataset(df, name)
        
        # ========================================
        # TAHAP 3: GENERATE VISUALISASI
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 3: GENERATE VISUALISASI")
        print("🔹" * 50)
        
        for name, df in cleaned_datasets.items():
            print(f"\n📈 Membuat visualisasi untuk: {name}")
            analyzer.create_visualizations(df, name)
        
        # ========================================
        # RINGKASAN AKHIR
        # ========================================
        print("\n\n")
        print("=" * 100)
        print("RINGKASAN ANALISIS")
        print("=" * 100)
        
        for name, result in analysis_results.items():
            print(f"\n📊 Dataset: {name}")
            print(f"\n   Informasi Dasar:")
            print(f"   • Dimensi       : {result['basic_info']['rows']:,} baris × {result['basic_info']['columns']} kolom")
            print(f"   • Ukuran memori : {result['basic_info']['memory_usage_mb']:.2f} MB")
            print(f"   • Duplikat      : {result['basic_info']['duplicates']:,} baris")
            print(f"   • Kolom numerik : {result['basic_info']['numeric_columns']}")
            print(f"   • Kolom kategorikal: {result['basic_info']['categorical_columns']}")
            
            if not result['missing_values'].empty:
                print(f"\n   Missing Values:")
                for idx, row in result['missing_values'].head(5).iterrows():
                    print(f"   • {row['Column']}: {row['Missing_Count']:,} ({row['Missing_Percentage']}%)")
            else:
                print(f"\n   ✅ Tidak ada missing values")
        
        print("\n" + "=" * 100)
        print("✅ ANALISIS & VISUALISASI SELESAI!")
        print("=" * 100)
        print(f"Waktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        print(f"\n📁 Visualisasi tersimpan di:")
        print(f"   {VIZ_FOLDER}")
        
        # List visualizations created
        viz_files = [f for f in os.listdir(VIZ_FOLDER) if f.endswith('.png')]
        print(f"\n   Total {len(viz_files)} file visualisasi:")
        for viz_file in viz_files[:10]:  # Show first 10
            print(f"   • {viz_file}")
        if len(viz_files) > 10:
            print(f"   ... dan {len(viz_files) - 10} file lainnya")
        
        print("\n" + "=" * 100)
        print("💡 LANGKAH SELANJUTNYA:")
        print("=" * 100)
        print("\n1️⃣  REVIEW VISUALISASI")
        print("   • Buka file PNG di folder Data/Visualizations")
        print("   • Identifikasi pattern menarik")
        print("   • Catat insight yang ditemukan")
        
        print("\n2️⃣  DISKUSI DENGAN INSTRUKTUR")
        print("   • Presentasikan hasil analisis")
        print("   • Diskusikan insight yang ditemukan")
        print("   • Tentukan fokus analisis lanjutan")
        
        print("\n3️⃣  ANALISIS LANJUTAN (Opsional)")
        print("   • Transformasi untuk ML: python run_transformation_only.py")
        print("   • Build model ML jika sudah ada tujuan yang jelas")
        
        print("\n" + "=" * 100)
        
        return 0
        
    except Exception as e:
        print(f"\n\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
