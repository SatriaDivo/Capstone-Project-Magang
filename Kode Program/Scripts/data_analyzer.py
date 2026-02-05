"""
Data Analyzer Module
====================
Module untuk Exploratory Data Analysis (EDA) dan visualisasi

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List
import os


class DataAnalyzer:
    """Class untuk analisis dan visualisasi data"""
    
    def __init__(self, output_folder: str = "../../Data/Visualizations"):
        """
        Initialize DataAnalyzer
        
        Parameters:
        -----------
        output_folder : str
            Folder untuk menyimpan visualisasi
        """
        self.output_folder = output_folder
        os.makedirs(output_folder, exist_ok=True)
        
        # Set style untuk visualisasi
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)
        plt.rcParams['font.size'] = 10
    
    def analyze_dataset(self, df: pd.DataFrame, dataset_name: str) -> Dict:
        """
        Melakukan analisis komprehensif pada dataset
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame yang akan dianalisis
        dataset_name : str
            Nama dataset
            
        Returns:
        --------
        Dict
            Dictionary berisi hasil analisis
        """
        print("\n" + "=" * 80)
        print(f"ANALISIS DATASET: {dataset_name}")
        print("=" * 80)
        
        analysis_result = {
            'basic_info': self._get_basic_info(df),
            'statistical_summary': self._get_statistical_summary(df),
            'missing_values': self._analyze_missing_values(df),
            'correlations': self._analyze_correlations(df),
            'distributions': self._analyze_distributions(df, dataset_name)
        }
        
        return analysis_result
    
    def _get_basic_info(self, df: pd.DataFrame) -> Dict:
        """Informasi dasar dataset"""
        print("\n📊 INFORMASI DASAR")
        print("-" * 80)
        
        info = {
            'shape': df.shape,
            'rows': df.shape[0],
            'columns': df.shape[1],
            'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024**2,
            'duplicates': df.duplicated().sum(),
            'numeric_columns': len(df.select_dtypes(include=[np.number]).columns),
            'categorical_columns': len(df.select_dtypes(include=['object']).columns)
        }
        
        print(f"   • Dimensi: {info['rows']:,} baris × {info['columns']} kolom")
        print(f"   • Ukuran memori: {info['memory_usage_mb']:.2f} MB")
        print(f"   • Duplikat: {info['duplicates']:,} baris")
        print(f"   • Kolom numerik: {info['numeric_columns']}")
        print(f"   • Kolom kategorikal: {info['categorical_columns']}")
        
        return info
    
    def _get_statistical_summary(self, df: pd.DataFrame) -> pd.DataFrame:
        """Ringkasan statistik"""
        print("\n📈 RINGKASAN STATISTIK")
        print("-" * 80)
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) > 0:
            summary = df[numeric_cols].describe()
            print(summary)
            return summary
        else:
            print("   Tidak ada kolom numerik untuk dianalisis")
            return pd.DataFrame()
    
    def _analyze_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Analisis missing values"""
        print("\n❓ ANALISIS MISSING VALUES")
        print("-" * 80)
        
        missing = pd.DataFrame({
            'Column': df.columns,
            'Missing_Count': df.isnull().sum(),
            'Missing_Percentage': (df.isnull().sum() / len(df) * 100).round(2)
        })
        
        missing = missing[missing['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False)
        
        if len(missing) > 0:
            print(missing.to_string(index=False))
        else:
            print("   ✓ Tidak ada missing values")
        
        return missing
    
    def _analyze_correlations(self, df: pd.DataFrame) -> pd.DataFrame:
        """Analisis korelasi antar variabel numerik"""
        print("\n🔗 ANALISIS KORELASI")
        print("-" * 80)
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            
            # Temukan korelasi kuat (> 0.7 atau < -0.7)
            strong_corr = []
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    if abs(corr_matrix.iloc[i, j]) > 0.7:
                        strong_corr.append({
                            'Variable_1': corr_matrix.columns[i],
                            'Variable_2': corr_matrix.columns[j],
                            'Correlation': round(corr_matrix.iloc[i, j], 3)
                        })
            
            if strong_corr:
                print("   Korelasi kuat terdeteksi (|r| > 0.7):")
                for corr in strong_corr:
                    print(f"   • {corr['Variable_1']} ↔ {corr['Variable_2']}: {corr['Correlation']}")
            else:
                print("   Tidak ada korelasi kuat (|r| > 0.7) terdeteksi")
            
            return corr_matrix
        else:
            print("   Tidak cukup kolom numerik untuk analisis korelasi")
            return pd.DataFrame()
    
    def _analyze_distributions(self, df: pd.DataFrame, dataset_name: str) -> Dict:
        """Analisis distribusi data"""
        print("\n📊 ANALISIS DISTRIBUSI")
        print("-" * 80)
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        categorical_cols = df.select_dtypes(include=['object']).columns
        
        distributions = {
            'numeric': {},
            'categorical': {}
        }
        
        # Analisis numerik
        if len(numeric_cols) > 0:
            print(f"\n   Kolom Numerik: {len(numeric_cols)}")
            for col in numeric_cols[:5]:  # Top 5 untuk contoh
                skewness = df[col].skew()
                kurtosis = df[col].kurtosis()
                distributions['numeric'][col] = {
                    'skewness': round(skewness, 3),
                    'kurtosis': round(kurtosis, 3)
                }
                print(f"   • {col}: Skewness={skewness:.3f}, Kurtosis={kurtosis:.3f}")
        
        # Analisis kategorikal
        if len(categorical_cols) > 0:
            print(f"\n   Kolom Kategorikal: {len(categorical_cols)}")
            for col in categorical_cols[:5]:  # Top 5 untuk contoh
                value_counts = df[col].value_counts()
                distributions['categorical'][col] = value_counts.to_dict()
                print(f"   • {col}: {df[col].nunique()} kategori unik")
                print(f"     Top 3: {', '.join([f'{k} ({v})' for k, v in value_counts.head(3).items()])}")
        
        return distributions
    
    def create_visualizations(self, df: pd.DataFrame, dataset_name: str) -> None:
        """
        Membuat visualisasi untuk dataset
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame untuk divisualisasi
        dataset_name : str
            Nama dataset
        """
        print("\n" + "=" * 80)
        print(f"MEMBUAT VISUALISASI: {dataset_name}")
        print("=" * 80)
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns[:10]  # Max 10 kolom
        categorical_cols = df.select_dtypes(include=['object']).columns[:5]  # Max 5 kolom
        
        # 1. Distribusi kolom numerik
        if len(numeric_cols) > 0:
            print("\n1️⃣  Membuat histogram untuk kolom numerik...")
            n_cols = min(3, len(numeric_cols))
            n_rows = (len(numeric_cols) + n_cols - 1) // n_cols
            
            fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
            axes = axes.flatten() if len(numeric_cols) > 1 else [axes]
            
            for idx, col in enumerate(numeric_cols):
                try:
                    axes[idx].hist(df[col].dropna(), bins=30, edgecolor='black', alpha=0.7)
                    axes[idx].set_title(f'Distribusi {col}')
                    axes[idx].set_xlabel(col)
                    axes[idx].set_ylabel('Frekuensi')
                except Exception as e:
                    print(f"   ⚠️  Error pada {col}: {str(e)}")
            
            # Hapus axes yang tidak terpakai
            for idx in range(len(numeric_cols), len(axes)):
                fig.delaxes(axes[idx])
            
            plt.tight_layout()
            output_path = os.path.join(self.output_folder, f'{dataset_name}_distributions.png')
            plt.savefig(output_path, dpi=100, bbox_inches='tight')
            print(f"   ✓ Disimpan: {output_path}")
            plt.close()
        
        # 2. Bar chart untuk kolom kategorikal
        if len(categorical_cols) > 0:
            print("\n2️⃣  Membuat bar chart untuk kolom kategorikal...")
            
            for col in categorical_cols:
                try:
                    value_counts = df[col].value_counts().head(10)
                    
                    plt.figure(figsize=(12, 6))
                    value_counts.plot(kind='bar', color='steelblue', edgecolor='black')
                    plt.title(f'Top 10 Kategori: {col}')
                    plt.xlabel(col)
                    plt.ylabel('Jumlah')
                    plt.xticks(rotation=45, ha='right')
                    plt.tight_layout()
                    
                    output_path = os.path.join(self.output_folder, f'{dataset_name}_{col}_barplot.png')
                    plt.savefig(output_path, dpi=100, bbox_inches='tight')
                    print(f"   ✓ Disimpan: {output_path}")
                    plt.close()
                except Exception as e:
                    print(f"   ⚠️  Error pada {col}: {str(e)}")
        
        # 3. Correlation heatmap
        if len(df.select_dtypes(include=[np.number]).columns) > 1:
            print("\n3️⃣  Membuat correlation heatmap...")
            try:
                corr_matrix = df.select_dtypes(include=[np.number]).corr()
                
                plt.figure(figsize=(12, 10))
                sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
                           fmt='.2f', square=True, linewidths=1)
                plt.title('Correlation Heatmap')
                plt.tight_layout()
                
                output_path = os.path.join(self.output_folder, f'{dataset_name}_correlation_heatmap.png')
                plt.savefig(output_path, dpi=100, bbox_inches='tight')
                print(f"   ✓ Disimpan: {output_path}")
                plt.close()
            except Exception as e:
                print(f"   ⚠️  Error: {str(e)}")
        
        print("\n" + "=" * 80)


if __name__ == "__main__":
    # Contoh penggunaan
    from data_loader import DataLoader
    from data_cleaner import DataCleaner
    
    loader = DataLoader("../../Data")
    datasets = loader.load_excel_files()
    
    cleaner = DataCleaner()
    cleaned_datasets = {}
    for name, df in datasets.items():
        cleaned_datasets[name] = cleaner.clean_dataset(df, name)
    
    analyzer = DataAnalyzer()
    for name, df in cleaned_datasets.items():
        analysis = analyzer.analyze_dataset(df, name)
        analyzer.create_visualizations(df, name)
