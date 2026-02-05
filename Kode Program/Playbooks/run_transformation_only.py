"""
Playbook: Data Transformation Only
===================================
Script khusus untuk transformasi data dan menghasilkan file _transformed.xlsx

Input: File _cleaned.xlsx dari folder Data/Processed
Output: File _transformed.xlsx (siap untuk Machine Learning)

Tahapan:
1. Load Data Cleaned dari Excel
2. Transform Data (encoding, scaling, feature engineering)
3. Export hasil transformed ke file Excel

"""

import os
import sys
from datetime import datetime
import pandas as pd

# Tambahkan path ke folder Scripts
SCRIPT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Scripts")
sys.path.insert(0, SCRIPT_DIR)

# Import module yang diperlukan
from data_transformer import DataTransformer


def main():
    """Fungsi utama untuk transformasi data"""
    
    print("\n" + "=" * 100)
    print("PLAYBOOK: DATA TRANSFORMATION ONLY")
    print("=" * 100)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 100)
    
    # ========================================
    # KONFIGURASI PATH
    # ========================================
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    INPUT_FOLDER = os.path.join(BASE_DIR, "../../Data/Processed")
    OUTPUT_FOLDER = os.path.join(BASE_DIR, "../../Data/Processed")
    
    # Pastikan folder ada
    if not os.path.exists(INPUT_FOLDER):
        print(f"\n❌ Error: Folder tidak ditemukan: {INPUT_FOLDER}")
        print("   Jalankan cleaning terlebih dahulu: python run_cleaning_only.py")
        return 1
    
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
        # TAHAP 2: TRANSFORM DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 2: TRANSFORMASI DATA UNTUK MACHINE LEARNING")
        print("🔹" * 50)
        
        transformer = DataTransformer()
        transformed_datasets = {}
        
        for name, df in cleaned_datasets.items():
            print(f"\n🔄 Mentransformasi dataset: {name}")
            transformed_datasets[name] = transformer.transform_dataset(df, name)
            
            # Tampilkan laporan transformasi
            report = transformer.get_transformation_report(name)
            print(f"\n📋 Laporan Transformasi:")
            print(f"   • Shape awal      : {report['original_shape']}")
            print(f"   • Shape akhir     : {report['final_shape']}")
            print(f"   • Kolom ditambah  : {report['columns_added']}")
            print(f"   • Total transformasi: {len(report['transformations'])}")
        
        # ========================================
        # TAHAP 3: EXPORT HASIL
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 3: EXPORT HASIL KE EXCEL")
        print("🔹" * 50)
        
        print("\n💾 Menyimpan dataset yang telah ditransformasi...")
        
        saved_files = []
        for name, df in transformed_datasets.items():
            output_path = os.path.join(OUTPUT_FOLDER, f"{name}_transformed.xlsx")
            
            print(f"\n   📄 Menyimpan: {name}_transformed.xlsx")
            print(f"   • Baris: {df.shape[0]:,}")
            print(f"   • Kolom: {df.shape[1]}")
            print(f"   • Ukuran: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            print(f"   • Semua numerik: {(df.select_dtypes(include=['number']).shape[1] == df.shape[1])}")
            
            df.to_excel(output_path, index=False)
            saved_files.append(output_path)
            
            print(f"   ✅ Tersimpan di: {output_path}")
        
        # ========================================
        # RINGKASAN AKHIR
        # ========================================
        print("\n\n")
        print("=" * 100)
        print("RINGKASAN TRANSFORMASI")
        print("=" * 100)
        
        for name in cleaned_datasets.keys():
            print(f"\n📊 Dataset: {name}")
            print(f"   Cleaned     : {cleaned_datasets[name].shape[0]:,} baris × {cleaned_datasets[name].shape[1]} kolom")
            print(f"   Transformed : {transformed_datasets[name].shape[0]:,} baris × {transformed_datasets[name].shape[1]} kolom")
            
            report = transformer.get_transformation_report(name)
            print(f"\n   Detail transformasi:")
            
            one_hot_count = sum(1 for t in report['transformations'] if isinstance(t, dict) and t.get('method') == 'One-Hot Encoding')
            label_enc_count = sum(1 for t in report['transformations'] if isinstance(t, dict) and t.get('method') == 'Label Encoding')
            
            print(f"   ✓ One-Hot Encoding  : {one_hot_count} kolom")
            print(f"   ✓ Label Encoding    : {label_enc_count} kolom")
            print(f"   ✓ Scaling applied   : Ya (RobustScaler)")
            print(f"   ✓ Feature Engineering: Ya")
            print(f"   ✓ Kolom ditambah    : {report['columns_added']}")
        
        print("\n" + "=" * 100)
        print("✅ TRANSFORMASI SELESAI!")
        print("=" * 100)
        print(f"Waktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        print("\n📁 File Output:")
        for file_path in saved_files:
            print(f"   ✅ {file_path}")
        
        print("\n" + "=" * 100)
        print("💡 LANGKAH SELANJUTNYA:")
        print("=" * 100)
        print("\n1️⃣  DATA SIAP UNTUK MACHINE LEARNING")
        print("   • Semua kolom sudah numerik")
        print("   • Data sudah di-scale")
        print("   • Siap untuk model ML")
        
        print("\n2️⃣  PILIH TEKNIK MACHINE LEARNING")
        print("   • Supervised Learning (jika ada target variable)")
        print("     - Classification (target kategorikal)")
        print("     - Regression (target numerik)")
        print("   • Unsupervised Learning")
        print("     - Clustering (K-Means, DBSCAN, dll)")
        print("     - Dimensionality Reduction (PCA, t-SNE)")
        
        print("\n3️⃣  BUILD & TRAIN MODEL")
        print("   • Load transformed dataset")
        print("   • Split train/test data")
        print("   • Train model")
        print("   • Evaluate performance")
        
        print("\n4️⃣  GENERATE INSIGHTS")
        print("   • Interpretasi hasil model")
        print("   • Visualisasi pattern/cluster")
        print("   • Buat rekomendasi berdasarkan temuan")
        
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
