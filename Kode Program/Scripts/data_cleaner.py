"""
Data Cleaner Module
===================
Module untuk membersihkan data dari duplikat, missing values, dan anomali

"""

import pandas as pd
import numpy as np
from scipy import stats
from typing import Dict, Tuple


class DataCleaner:
    """Class untuk menangani pembersihan data"""
    
    def __init__(self):
        """Initialize DataCleaner"""
        self.cleaning_report = {}
    
    def clean_dataset(self, df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
        """
        Membersihkan dataset dari berbagai masalah kualitas data
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame yang akan dibersihkan
        dataset_name : str
            Nama dataset untuk tracking
            
        Returns:
        --------
        pd.DataFrame
            DataFrame yang sudah dibersihkan
        """
        print("\n" + "=" * 80)
        print(f"MEMBERSIHKAN DATASET: {dataset_name}")
        print("=" * 80)
        
        df_clean = df.copy()
        report = {
            'original_rows': len(df),
            'original_cols': len(df.columns),
            'steps': []
        }
        
        # 1. Hapus duplikat
        print("\n1️⃣  Menghapus duplikat...")
        duplicates_before = df_clean.duplicated().sum()
        df_clean = df_clean.drop_duplicates()
        duplicates_removed = duplicates_before
        print(f"   ✓ Dihapus: {duplicates_removed:,} baris duplikat")
        report['steps'].append({
            'step': 'Remove Duplicates',
            'removed': duplicates_removed,
            'remaining_rows': len(df_clean)
        })
        
        # 2. Hapus kolom yang seluruhnya kosong
        print("\n2️⃣  Menghapus kolom kosong...")
        empty_cols = df_clean.columns[df_clean.isnull().all()].tolist()
        if empty_cols:
            df_clean = df_clean.drop(columns=empty_cols)
            print(f"   ✓ Dihapus: {len(empty_cols)} kolom kosong")
            print(f"   Kolom: {', '.join(empty_cols)}")
        else:
            print(f"   ✓ Tidak ada kolom kosong")
        report['steps'].append({
            'step': 'Remove Empty Columns',
            'removed': len(empty_cols),
            'columns': empty_cols
        })
        
        # 3. Hapus kolom dengan nilai konstan (tidak bervariasi)
        print("\n3️⃣  Menghapus kolom dengan nilai konstan...")
        constant_cols = [col for col in df_clean.columns if df_clean[col].nunique() <= 1]
        if constant_cols:
            df_clean = df_clean.drop(columns=constant_cols)
            print(f"   ✓ Dihapus: {len(constant_cols)} kolom konstan")
            print(f"   Kolom: {', '.join(constant_cols[:10])}" + 
                  (f", ... (+{len(constant_cols)-10} lainnya)" if len(constant_cols) > 10 else ""))
        else:
            print(f"   ✓ Tidak ada kolom konstan")
        report['steps'].append({
            'step': 'Remove Constant Columns',
            'removed': len(constant_cols),
            'columns': constant_cols
        })
        
        # 4. Handle missing values
        print("\n4️⃣  Menangani missing values...")
        missing_before = df_clean.isnull().sum().sum()
        
        for col in df_clean.columns:
            missing_pct = df_clean[col].isnull().sum() / len(df_clean) * 100
            
            # Jika > 50% missing, hapus kolom
            if missing_pct > 50:
                df_clean = df_clean.drop(columns=[col])
                print(f"   • Kolom '{col}' dihapus ({missing_pct:.1f}% missing)")
            
            # Jika <= 50% missing, isi dengan modus (untuk categorical)
            elif missing_pct > 0:
                if df_clean[col].dtype == 'object':
                    mode_value = df_clean[col].mode()[0] if not df_clean[col].mode().empty else 'Unknown'
                    df_clean[col].fillna(mode_value, inplace=True)
                    print(f"   • Kolom '{col}' diisi dengan modus ({missing_pct:.1f}% missing)")
                else:
                    median_value = df_clean[col].median()
                    df_clean[col].fillna(median_value, inplace=True)
                    print(f"   • Kolom '{col}' diisi dengan median ({missing_pct:.1f}% missing)")
        
        missing_after = df_clean.isnull().sum().sum()
        print(f"   ✓ Missing values: {missing_before:,} → {missing_after:,}")
        report['steps'].append({
            'step': 'Handle Missing Values',
            'before': missing_before,
            'after': missing_after
        })
        
        # 5. Deteksi outlier pada kolom numerik
        print("\n5️⃣  Mendeteksi outlier (Z-score > 3)...")
        numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
        total_outliers = 0
        
        for col in numeric_cols:
            z_scores = np.abs(stats.zscore(df_clean[col]))
            outliers = (z_scores > 3).sum()
            if outliers > 0:
                total_outliers += outliers
                print(f"   • '{col}': {outliers:,} outliers terdeteksi")
        
        if total_outliers == 0:
            print(f"   ✓ Tidak ada outlier signifikan terdeteksi")
        else:
            print(f"   ℹ️  Total {total_outliers:,} outliers terdeteksi (tidak dihapus, hanya dicatat)")
        
        report['steps'].append({
            'step': 'Detect Outliers',
            'total_outliers': total_outliers
        })
        
        # Summary
        report['final_rows'] = len(df_clean)
        report['final_cols'] = len(df_clean.columns)
        report['rows_removed'] = report['original_rows'] - report['final_rows']
        report['cols_removed'] = report['original_cols'] - report['final_cols']
        
        self.cleaning_report[dataset_name] = report
        
        print("\n" + "=" * 80)
        print("RINGKASAN PEMBERSIHAN")
        print("=" * 80)
        print(f"Baris: {report['original_rows']:,} → {report['final_rows']:,} (-{report['rows_removed']:,})")
        print(f"Kolom: {report['original_cols']} → {report['final_cols']} (-{report['cols_removed']})")
        print("=" * 80)
        
        return df_clean
    
    def get_cleaning_report(self, dataset_name: str = None) -> Dict:
        """
        Mendapatkan laporan pembersihan data
        
        Parameters:
        -----------
        dataset_name : str, optional
            Nama dataset spesifik. Jika None, return semua laporan
            
        Returns:
        --------
        Dict
            Laporan pembersihan
        """
        if dataset_name:
            return self.cleaning_report.get(dataset_name, {})
        return self.cleaning_report


if __name__ == "__main__":
    # Contoh penggunaan
    from data_loader import DataLoader
    
    loader = DataLoader("../../Data")
    datasets = loader.load_excel_files()
    
    cleaner = DataCleaner()
    cleaned_datasets = {}
    
    for name, df in datasets.items():
        cleaned_datasets[name] = cleaner.clean_dataset(df, name)
