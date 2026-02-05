"""
Main Pipeline Script
====================
Script utama untuk menjalankan seluruh pipeline analisis data

Tahapan:
1. Load Data dari Excel
2. Clean Data
3. Transform Data untuk ML
4. Analyze & Visualize Data
5. Export hasil

"""

import os
import sys
from datetime import datetime

# Tambahkan current directory ke Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import module-module kita
from data_loader import DataLoader
from data_cleaner import DataCleaner
from data_transformer import DataTransformer
from data_analyzer import DataAnalyzer


def main():
    """Fungsi utama untuk menjalankan pipeline"""
    
    print("\n" + "=" * 100)
    print("DATA ANALYSIS PIPELINE - CAPSTONE PROJECT MAGANG MAKERINDO")
    print("=" * 100)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 100)
    
    # ========================================
    # KONFIGURASI PATH
    # ========================================
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_FOLDER = os.path.join(BASE_DIR, "../../Data")
    PROCESSED_FOLDER = os.path.join(BASE_DIR, "../../Data/Processed")
    VISUALIZATION_FOLDER = os.path.join(BASE_DIR, "../../Data/Visualizations")
    
    # Buat folder output jika belum ada
    os.makedirs(PROCESSED_FOLDER, exist_ok=True)
    os.makedirs(VISUALIZATION_FOLDER, exist_ok=True)
    
    try:
        # ========================================
        # TAHAP 1: LOAD DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 1: MEMUAT DATA")
        print("🔹" * 50)
        
        loader = DataLoader(DATA_FOLDER)
        datasets = loader.load_excel_files()
        loader.get_dataset_info()
        
        if not datasets:
            print("\n❌ Error: Tidak ada dataset yang berhasil dimuat!")
            return
        
        # ========================================
        # TAHAP 2: CLEAN DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 2: MEMBERSIHKAN DATA")
        print("🔹" * 50)
        
        cleaner = DataCleaner()
        cleaned_datasets = {}
        
        for name, df in datasets.items():
            cleaned_datasets[name] = cleaner.clean_dataset(df, name)
        
        # ========================================
        # TAHAP 3: TRANSFORM DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 3: TRANSFORMASI DATA UNTUK MACHINE LEARNING")
        print("🔹" * 50)
        
        transformer = DataTransformer()
        transformed_datasets = {}
        
        for name, df in cleaned_datasets.items():
            transformed_datasets[name] = transformer.transform_dataset(df, name)
        
        # ========================================
        # TAHAP 4: ANALYZE & VISUALIZE
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 4: ANALISIS & VISUALISASI DATA")
        print("🔹" * 50)
        
        analyzer = DataAnalyzer(output_folder=VISUALIZATION_FOLDER)
        
        for name, df in cleaned_datasets.items():
            print(f"\n📊 Menganalisis dataset: {name}")
            analysis_result = analyzer.analyze_dataset(df, name)
            analyzer.create_visualizations(df, name)
        
        # ========================================
        # TAHAP 5: EXPORT HASIL
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 5: EXPORT HASIL")
        print("🔹" * 50)
        
        print("\n💾 Menyimpan dataset yang telah diproses...")
        
        for name in datasets.keys():
            # Export cleaned dataset
            cleaned_path = os.path.join(PROCESSED_FOLDER, f"{name}_cleaned.xlsx")
            cleaned_datasets[name].to_excel(cleaned_path, index=False)
            print(f"   ✓ Cleaned: {cleaned_path}")
            
            # Export transformed dataset
            transformed_path = os.path.join(PROCESSED_FOLDER, f"{name}_transformed.xlsx")
            transformed_datasets[name].to_excel(transformed_path, index=False)
            print(f"   ✓ Transformed: {transformed_path}")
        
        # ========================================
        # RINGKASAN AKHIR
        # ========================================
        print("\n\n")
        print("=" * 100)
        print("RINGKASAN PIPELINE")
        print("=" * 100)
        
        for name in datasets.keys():
            print(f"\n📊 Dataset: {name}")
            print(f"   • Original    : {datasets[name].shape[0]:,} rows × {datasets[name].shape[1]} cols")
            print(f"   • Cleaned     : {cleaned_datasets[name].shape[0]:,} rows × {cleaned_datasets[name].shape[1]} cols")
            print(f"   • Transformed : {transformed_datasets[name].shape[0]:,} rows × {transformed_datasets[name].shape[1]} cols")
            
            cleaning_report = cleaner.get_cleaning_report(name)
            print(f"   • Rows removed: {cleaning_report['rows_removed']:,}")
            print(f"   • Cols removed: {cleaning_report['cols_removed']}")
            
            transform_report = transformer.get_transformation_report(name)
            print(f"   • Cols added  : {transform_report['columns_added']}")
        
        print("\n📁 File Output:")
        print(f"   • Cleaned datasets    : {PROCESSED_FOLDER}")
        print(f"   • Transformed datasets: {PROCESSED_FOLDER}")
        print(f"   • Visualizations      : {VISUALIZATION_FOLDER}")
        
        print("\n" + "=" * 100)
        print("✅ PIPELINE SELESAI!")
        print("=" * 100)
        print(f"Waktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        # ========================================
        # REKOMENDASI SELANJUTNYA
        # ========================================
        print("\n\n")
        print("💡 REKOMENDASI LANGKAH SELANJUTNYA:")
        print("=" * 100)
        print("\n1️⃣  TENTUKAN TUJUAN ANALISIS")
        print("   Diskusi dengan instruktur tentang:")
        print("   • Apa tujuan utama dari survey ini?")
        print("   • Insight apa yang ingin didapatkan?")
        print("   • Target variable untuk prediksi (jika ada)?")
        print("   • Output yang diharapkan (Dashboard, Model ML, Laporan)?")
        
        print("\n2️⃣  PILIH PENDEKATAN MACHINE LEARNING")
        print("   Berdasarkan tujuan, pilih salah satu:")
        print("   • Supervised Learning (Prediksi) - jika ada target variable")
        print("   • Unsupervised Learning (Clustering/Segmentasi)")
        print("   • Descriptive Analytics (Statistical Insight)")
        print("   • Association Rule Mining (Pattern Discovery)")
        
        print("\n3️⃣  GUNAKAN DATA YANG SESUAI")
        print("   • Untuk EDA & Insight      : gunakan CLEANED dataset")
        print("   • Untuk Machine Learning   : gunakan TRANSFORMED dataset")
        print("   • Semua data sudah tersimpan di folder 'Data/Processed'")
        
        print("\n4️⃣  BUILD MODEL (setelah tujuan jelas)")
        print("   • Import transformed dataset")
        print("   • Split train/test data")
        print("   • Train model yang sesuai")
        print("   • Evaluate & tune model")
        print("   • Generate insights dari model")
        
        print("\n" + "=" * 100)
        
    except Exception as e:
        print(f"\n\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
