"""
Playbook: Data Cleaning Only
=============================
Script khusus untuk membersihkan data dan menghasilkan file _cleaned.xlsx

Tahapan:
1. Load Data dari Excel
2. Clean Data (hapus duplikat, missing values, kolom kosong, dll)
3. Export hasil cleaned ke file Excel

"""

import os
import sys
from datetime import datetime

# Tambahkan path ke folder Scripts
SCRIPT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Scripts")
sys.path.insert(0, SCRIPT_DIR)

# Import module yang diperlukan
from data_loader import DataLoader
from data_cleaner_keep_missing import DataCleanerKeepMissing


def main():
    """Fungsi utama untuk cleaning data"""
    
    print("\n" + "=" * 100)
    print("PLAYBOOK: DATA CLEANING ONLY")
    print("=" * 100)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 100)
    
    # ========================================
    # KONFIGURASI PATH
    # ========================================
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_FOLDER = os.path.join(BASE_DIR, "../../Data")
    OUTPUT_FOLDER = os.path.join(BASE_DIR, "Output")  # Simpan di folder Playbooks/Output
    VIZ_FOLDER = os.path.join(BASE_DIR, "Output/Visualizations")  # Folder visualisasi
    
    # Buat folder output jika belum ada
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    os.makedirs(VIZ_FOLDER, exist_ok=True)
    
    try:
        # ========================================
        # TAHAP 1: LOAD DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 1: MEMUAT DATA DARI EXCEL")
        print("🔹" * 50)
        
        loader = DataLoader(DATA_FOLDER)
        datasets = loader.load_excel_files()
        
        if not datasets:
            print("\n❌ Error: Tidak ada dataset yang berhasil dimuat!")
            print(f"   Pastikan ada file Excel (.xlsx) di folder: {DATA_FOLDER}")
            return 1
        
        print(f"\n✅ Berhasil memuat {len(datasets)} dataset")
        
        # ========================================
        # TAHAP 2: CLEAN DATA
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 2: MEMBERSIHKAN DATA (MISSING VALUES TETAP KOSONG)")
        print("🔹" * 50)
        
        cleaner = DataCleanerKeepMissing()
        cleaned_datasets = {}
        
        for name, df in datasets.items():
            print(f"\n🧹 Membersihkan dataset: {name}")
            cleaned_datasets[name] = cleaner.clean_dataset(df, name)
            
            # Tampilkan laporan cleaning
            report = cleaner.get_cleaning_report(name)
            print(f"\n📋 Laporan Cleaning:")
            print(f"   • Baris dihapus    : {report['rows_removed']:,}")
            print(f"   • Kolom dihapus    : {report['cols_removed']}")
            print(f"   • Baris akhir      : {report['final_rows']:,}")
            print(f"   • Kolom akhir      : {report['final_cols']}")
        
        # ========================================
        # TAHAP 3: VISUALISASI MISSING VALUES
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 3: VISUALISASI MISSING VALUES")
        print("🔹" * 50)
        
        for name, df in cleaned_datasets.items():
            print(f"\n📊 Membuat visualisasi untuk: {name}")
            cleaner.visualize_missing_values(df, name, VIZ_FOLDER)
        
        # ========================================
        # TAHAP 4: EXPORT HASIL
        # ========================================
        print("\n\n")
        print("🔹" * 50)
        print("TAHAP 4: EXPORT HASIL KE EXCEL")
        print("🔹" * 50)
        
        print("\n💾 Menyimpan dataset yang telah dibersihkan...")
        
        saved_files = []
        for name, df in cleaned_datasets.items():
            output_path = os.path.join(OUTPUT_FOLDER, f"{name}_cleaned.xlsx")
            
            print(f"\n   📄 Menyimpan: {name}_cleaned.xlsx")
            print(f"   • Baris: {df.shape[0]:,}")
            print(f"   • Kolom: {df.shape[1]}")
            print(f"   • Ukuran: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            
            df.to_excel(output_path, index=False)
            saved_files.append(output_path)
            
            print(f"   ✅ Tersimpan di: {output_path}")
        
        # ========================================
        # RINGKASAN AKHIR
        # ========================================
        print("\n\n")
        print("=" * 100)
        print("RINGKASAN CLEANING")
        print("=" * 100)
        
        for name in datasets.keys():
            print(f"\n📊 Dataset: {name}")
            print(f"   Original : {datasets[name].shape[0]:,} baris × {datasets[name].shape[1]} kolom")
            print(f"   Cleaned  : {cleaned_datasets[name].shape[0]:,} baris × {cleaned_datasets[name].shape[1]} kolom")
            
            report = cleaner.get_cleaning_report(name)
            print(f"\n   Perubahan:")
            print(f"   • Baris dihapus : {report['rows_removed']:,}")
            print(f"   • Kolom dihapus : {report['cols_removed']}")
            
            print(f"\n   Detail pembersihan:")
            for step in report['steps']:
                if step['step'] == 'Remove Duplicates':
                    print(f"   ✓ Duplikat dihapus: {step['removed']:,} baris")
                elif step['step'] == 'Remove Empty Columns':
                    print(f"   ✓ Kolom kosong dihapus: {step['removed']}")
                elif step['step'] == 'Remove Constant Columns':
                    print(f"   ✓ Kolom konstan dihapus: {step['removed']}")
                elif step['step'] == 'Analyze Missing Values':
                    print(f"   ✓ Missing values: {step['total_missing']:,} (tetap kosong)")
                elif step['step'] == 'Detect Outliers':
                    print(f"   ✓ Outliers terdeteksi: {step['total_outliers']:,}")
        
        print("\n" + "=" * 100)
        print("✅ CLEANING SELESAI!")
        print("=" * 100)
        print(f"Waktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        print("\n📁 File Output:")
        for file_path in saved_files:
            print(f"   ✅ {file_path}")
        
        print(f"\n📊 Visualisasi Missing Values:")
        viz_files = [f for f in os.listdir(VIZ_FOLDER) if f.endswith('.png')]
        for viz_file in viz_files:
            print(f"   ✅ {os.path.join(VIZ_FOLDER, viz_file)}")
        
        # Tampilkan ringkasan missing values
        print("\n" + "=" * 100)
        print("📊 RINGKASAN MISSING VALUES")
        print("=" * 100)
        
        for name in datasets.keys():
            missing_data = cleaner.get_missing_analysis(name)
            if missing_data:
                print(f"\n📈 Dataset: {name}")
                print(f"   Total kolom dengan missing: {len(missing_data)}")
                print(f"\n   Top 5 Kolom dengan Missing Terbanyak:")
                for i, item in enumerate(missing_data[:5], 1):
                    print(f"   {i}. {item['Kolom']}")
                    print(f"      • Missing: {item['Jumlah_Missing']:,} baris ({item['Persentase_Missing']}%)")
        
        print("\n" + "=" * 100)
        print(f"Waktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        print("\n📁 File Output:")
        for file_path in saved_files:
            print(f"   ✅ {file_path}")
        
        print("\n" + "=" * 100)
        print("💡 LANGKAH SELANJUTNYA:")
        print("=" * 100)
        print("\n1️⃣  BUKA FILE CLEANED")
        print("   • Gunakan Excel atau pandas untuk membuka file")
        print("   • Review data yang sudah dibersihkan")
        print("   • Pastikan semua kolom sesuai kebutuhan")
        
        print("\n2️⃣  LAKUKAN EXPLORATORY DATA ANALYSIS (EDA)")
        print("   • Analisis distribusi data")
        print("   • Cari pattern dan insight")
        print("   • Identifikasi kolom penting")
        
        print("\n3️⃣  TRANSFORMASI DATA (Opsional)")
        print("   • Jika perlu untuk Machine Learning, jalankan:")
        print("   • python run_transformation_only.py")
        
        print("\n4️⃣  DISKUSI DENGAN INSTRUKTUR")
        print("   • Tunjukkan hasil cleaning")
        print("   • Diskusikan tujuan analisis")
        print("   • Tentukan langkah selanjutnya")
        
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
