"""
Data Cleaner Module - Keep Missing Values Version
==================================================
Module untuk membersihkan data TANPA mengisi missing values
Hanya hapus duplikat dan kolom yang tidak berguna

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from typing import Dict, Tuple
import os


class DataCleanerKeepMissing:
    """Class untuk menangani pembersihan data tanpa mengisi missing values"""
    
    def __init__(self):
        """Initialize DataCleaner"""
        self.cleaning_report = {}
        self.missing_analysis = {}
    
    def clean_dataset(self, df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
        """
        Membersihkan dataset TANPA mengisi missing values
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame yang akan dibersihkan
        dataset_name : str
            Nama dataset untuk tracking
            
        Returns:
        --------
        pd.DataFrame
            DataFrame yang sudah dibersihkan (missing values tetap kosong)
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
        print("\n2️⃣  Menghapus kolom yang 100% kosong...")
        empty_cols = df_clean.columns[df_clean.isnull().all()].tolist()
        if empty_cols:
            df_clean = df_clean.drop(columns=empty_cols)
            print(f"   ✓ Dihapus: {len(empty_cols)} kolom kosong")
            print(f"   Kolom: {', '.join(empty_cols)}")
        else:
            print(f"   ✓ Tidak ada kolom yang 100% kosong")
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
        
        # 4. Analisis missing values (TIDAK DIISI - hanya dicatat)
        print("\n4️⃣  Menganalisis missing values (TIDAK DIISI)...")
        missing_info = self._analyze_missing_values(df_clean, dataset_name)
        self.missing_analysis[dataset_name] = missing_info
        
        total_missing = df_clean.isnull().sum().sum()
        print(f"   ℹ️  Total missing values: {total_missing:,} cells")
        print(f"   ℹ️  Missing values akan tetap kosong (tidak diisi)")
        
        report['steps'].append({
            'step': 'Analyze Missing Values',
            'total_missing': total_missing,
            'action': 'kept_as_missing'
        })
        
        # 5. Deteksi outlier pada kolom numerik
        print("\n5️⃣  Mendeteksi outlier (Z-score > 3)...")
        numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
        total_outliers = 0
        
        for col in numeric_cols:
            if df_clean[col].notna().sum() > 0:  # Only if there are non-null values
                z_scores = np.abs(stats.zscore(df_clean[col].dropna()))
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
        print(f"Missing values: {total_missing:,} cells (tetap kosong)")
        print("=" * 80)
        
        return df_clean
    
    def _analyze_missing_values(self, df: pd.DataFrame, dataset_name: str) -> Dict:
        """Analisis detail missing values per kolom"""
        
        missing_data = []
        
        for col in df.columns:
            missing_count = df[col].isnull().sum()
            if missing_count > 0:
                missing_pct = (missing_count / len(df)) * 100
                missing_data.append({
                    'Kolom': col,
                    'Jumlah_Missing': missing_count,
                    'Persentase_Missing': round(missing_pct, 2),
                    'Jumlah_Terisi': len(df) - missing_count,
                    'Total_Baris': len(df)
                })
        
        # Sort by missing count descending
        missing_data.sort(key=lambda x: x['Jumlah_Missing'], reverse=True)
        
        # Tampilkan top 10 kolom dengan missing terbanyak
        if missing_data:
            print(f"\n   📊 Top 10 Kolom dengan Missing Values Terbanyak:")
            for i, item in enumerate(missing_data[:10], 1):
                print(f"   {i}. {item['Kolom']}")
                print(f"      • Missing: {item['Jumlah_Missing']:,} baris ({item['Persentase_Missing']}%)")
                print(f"      • Terisi: {item['Jumlah_Terisi']:,} baris")
        
        return missing_data
    
    def visualize_missing_values(self, df: pd.DataFrame, dataset_name: str, output_folder: str) -> None:
        """
        Membuat visualisasi missing values
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame untuk divisualisasi
        dataset_name : str
            Nama dataset
        output_folder : str
            Folder untuk menyimpan visualisasi
        """
        os.makedirs(output_folder, exist_ok=True)
        
        print("\n" + "=" * 80)
        print(f"MEMBUAT VISUALISASI MISSING VALUES: {dataset_name}")
        print("=" * 80)
        
        # 1. Bar chart missing values per kolom
        print("\n1️⃣  Bar Chart: Missing Values per Kolom...")
        
        missing_counts = df.isnull().sum()
        missing_counts = missing_counts[missing_counts > 0].sort_values(ascending=False)
        
        if len(missing_counts) > 0:
            # Top 20 kolom dengan missing terbanyak
            top_missing = missing_counts.head(20)
            
            plt.figure(figsize=(14, 8))
            bars = plt.barh(range(len(top_missing)), top_missing.values, color='coral', edgecolor='black')
            plt.yticks(range(len(top_missing)), top_missing.index, fontsize=9)
            plt.xlabel('Jumlah Missing Values', fontsize=12, fontweight='bold')
            plt.ylabel('Nama Kolom', fontsize=12, fontweight='bold')
            plt.title(f'Top 20 Kolom dengan Missing Values Terbanyak\n{dataset_name}', 
                     fontsize=14, fontweight='bold', pad=20)
            plt.grid(axis='x', alpha=0.3)
            
            # Add value labels on bars
            for i, (idx, val) in enumerate(top_missing.items()):
                pct = (val / len(df)) * 100
                plt.text(val, i, f' {val:,} ({pct:.1f}%)', 
                        va='center', fontsize=8)
            
            plt.tight_layout()
            output_path = os.path.join(output_folder, f'{dataset_name}_missing_values_barplot.png')
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            print(f"   ✓ Disimpan: {output_path}")
            plt.close()
        
        # 2. Heatmap missing values (sample data)
        print("\n2️⃣  Heatmap: Pattern Missing Values...")
        
        # Ambil sample untuk heatmap (max 1000 rows, kolom yang ada missing)
        cols_with_missing = df.columns[df.isnull().any()].tolist()
        
        if len(cols_with_missing) > 0:
            sample_size = min(1000, len(df))
            df_sample = df[cols_with_missing].sample(n=sample_size, random_state=42)
            
            # Limit to max 30 columns for readability
            if len(cols_with_missing) > 30:
                cols_with_missing = cols_with_missing[:30]
                df_sample = df_sample[cols_with_missing]
            
            plt.figure(figsize=(16, 10))
            sns.heatmap(df_sample.isnull(), cmap='YlOrRd', cbar=True, 
                       yticklabels=False, cbar_kws={'label': 'Missing (1 = Yes, 0 = No)'})
            plt.title(f'Heatmap Missing Values Pattern (Sample {sample_size} baris)\n{dataset_name}', 
                     fontsize=14, fontweight='bold', pad=20)
            plt.xlabel('Nama Kolom', fontsize=12, fontweight='bold')
            plt.ylabel(f'Baris (sample {sample_size} dari {len(df):,})', fontsize=12, fontweight='bold')
            plt.xticks(rotation=45, ha='right', fontsize=8)
            plt.tight_layout()
            
            output_path = os.path.join(output_folder, f'{dataset_name}_missing_heatmap.png')
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            print(f"   ✓ Disimpan: {output_path}")
            plt.close()
        
        # 3. Pie chart: Overall missing vs filled
        print("\n3️⃣  Pie Chart: Proporsi Missing vs Terisi...")
        
        total_cells = df.shape[0] * df.shape[1]
        total_missing = df.isnull().sum().sum()
        total_filled = total_cells - total_missing
        
        plt.figure(figsize=(10, 8))
        colors = ['#ff6b6b', '#4ecdc4']
        explode = (0.05, 0)
        
        plt.pie([total_missing, total_filled], 
               labels=[f'Missing\n{total_missing:,} cells', f'Terisi\n{total_filled:,} cells'],
               autopct='%1.1f%%',
               startangle=90,
               colors=colors,
               explode=explode,
               textprops={'fontsize': 12, 'fontweight': 'bold'})
        
        plt.title(f'Proporsi Data Missing vs Terisi\n{dataset_name}\nTotal: {total_cells:,} cells', 
                 fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        
        output_path = os.path.join(output_folder, f'{dataset_name}_missing_proportion_pie.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"   ✓ Disimpan: {output_path}")
        plt.close()
        
        # 4. Matrix visualization
        print("\n4️⃣  Matrix: Missing Values Distribution...")
        
        missing_matrix = df.isnull().sum().sort_values(ascending=False)
        missing_matrix = missing_matrix[missing_matrix > 0]
        
        if len(missing_matrix) > 0:
            # Group by percentage ranges
            ranges = {
                '0-10%': 0,
                '10-25%': 0,
                '25-50%': 0,
                '50-75%': 0,
                '75-100%': 0
            }
            
            for count in missing_matrix.values:
                pct = (count / len(df)) * 100
                if pct <= 10:
                    ranges['0-10%'] += 1
                elif pct <= 25:
                    ranges['10-25%'] += 1
                elif pct <= 50:
                    ranges['25-50%'] += 1
                elif pct <= 75:
                    ranges['50-75%'] += 1
                else:
                    ranges['75-100%'] += 1
            
            plt.figure(figsize=(10, 7))
            bars = plt.bar(ranges.keys(), ranges.values(), color='steelblue', edgecolor='black', linewidth=1.5)
            plt.xlabel('Persentase Missing', fontsize=12, fontweight='bold')
            plt.ylabel('Jumlah Kolom', fontsize=12, fontweight='bold')
            plt.title(f'Distribusi Kolom Berdasarkan Persentase Missing\n{dataset_name}', 
                     fontsize=14, fontweight='bold', pad=20)
            plt.grid(axis='y', alpha=0.3)
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}',
                        ha='center', va='bottom', fontsize=11, fontweight='bold')
            
            plt.tight_layout()
            output_path = os.path.join(output_folder, f'{dataset_name}_missing_distribution.png')
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            print(f"   ✓ Disimpan: {output_path}")
            plt.close()
        
        print("\n" + "=" * 80)
        print("✅ VISUALISASI SELESAI")
        print("=" * 80)
    
    def get_cleaning_report(self, dataset_name: str = None) -> Dict:
        """Get cleaning report"""
        if dataset_name:
            return self.cleaning_report.get(dataset_name, {})
        return self.cleaning_report
    
    def get_missing_analysis(self, dataset_name: str = None) -> Dict:
        """Get missing values analysis"""
        if dataset_name:
            return self.missing_analysis.get(dataset_name, [])
        return self.missing_analysis
