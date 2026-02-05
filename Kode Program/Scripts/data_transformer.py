"""
Data Transformer Module
========================
Module untuk transformasi data agar siap digunakan untuk Machine Learning

"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler, RobustScaler
from typing import Dict, List, Tuple


class DataTransformer:
    """Class untuk menangani transformasi data"""
    
    def __init__(self):
        """Initialize DataTransformer"""
        self.label_encoders = {}
        self.scalers = {}
        self.transformation_report = {}
    
    def transform_dataset(self, df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
        """
        Transformasi dataset untuk Machine Learning
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame yang akan ditransformasi
        dataset_name : str
            Nama dataset untuk tracking
            
        Returns:
        --------
        pd.DataFrame
            DataFrame yang sudah ditransformasi (semua numerik)
        """
        print("\n" + "=" * 80)
        print(f"TRANSFORMASI DATASET: {dataset_name}")
        print("=" * 80)
        
        df_transformed = df.copy()
        report = {
            'original_shape': df.shape,
            'transformations': []
        }
        
        # Identifikasi tipe kolom
        numeric_cols = df_transformed.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df_transformed.select_dtypes(include=['object']).columns.tolist()
        
        print(f"\n📊 Analisis Kolom:")
        print(f"   • Numerik: {len(numeric_cols)} kolom")
        print(f"   • Kategorikal: {len(categorical_cols)} kolom")
        
        # 1. Encode kolom kategorikal
        print("\n1️⃣  Encoding kolom kategorikal...")
        
        for col in categorical_cols:
            n_unique = df_transformed[col].nunique()
            
            # Jika hanya 2 nilai unik atau kurang dari 10, gunakan One-Hot Encoding
            if n_unique <= 10:
                print(f"   • '{col}' ({n_unique} kategori) → One-Hot Encoding")
                dummies = pd.get_dummies(df_transformed[col], prefix=col, drop_first=True)
                df_transformed = pd.concat([df_transformed, dummies], axis=1)
                df_transformed.drop(col, axis=1, inplace=True)
                
                report['transformations'].append({
                    'column': col,
                    'method': 'One-Hot Encoding',
                    'original_unique': n_unique,
                    'new_columns': len(dummies.columns)
                })
            
            # Jika banyak kategori, gunakan Label Encoding
            else:
                print(f"   • '{col}' ({n_unique} kategori) → Label Encoding")
                le = LabelEncoder()
                df_transformed[col] = le.fit_transform(df_transformed[col].astype(str))
                self.label_encoders[f"{dataset_name}_{col}"] = le
                
                report['transformations'].append({
                    'column': col,
                    'method': 'Label Encoding',
                    'original_unique': n_unique,
                    'new_columns': 1
                })
        
        # 2. Scaling kolom numerik
        print("\n2️⃣  Scaling kolom numerik...")
        
        current_numeric_cols = df_transformed.select_dtypes(include=[np.number]).columns.tolist()
        
        if current_numeric_cols:
            # Gunakan RobustScaler untuk menangani outlier
            scaler = RobustScaler()
            df_transformed[current_numeric_cols] = scaler.fit_transform(df_transformed[current_numeric_cols])
            self.scalers[dataset_name] = scaler
            
            print(f"   ✓ {len(current_numeric_cols)} kolom numerik di-scale dengan RobustScaler")
            
            report['transformations'].append({
                'method': 'RobustScaler',
                'columns_scaled': len(current_numeric_cols)
            })
        
        # 3. Feature Engineering (opsional - buat interaksi sederhana)
        print("\n3️⃣  Feature Engineering...")
        
        # Contoh: Buat feature count untuk jumlah missing values per row di original data
        missing_count = df.isnull().sum(axis=1)
        df_transformed['missing_count'] = missing_count
        print(f"   ✓ Fitur 'missing_count' ditambahkan")
        
        report['transformations'].append({
            'method': 'Feature Engineering',
            'new_features': ['missing_count']
        })
        
        # Summary
        report['final_shape'] = df_transformed.shape
        report['columns_added'] = df_transformed.shape[1] - df.shape[1]
        
        self.transformation_report[dataset_name] = report
        
        print("\n" + "=" * 80)
        print("RINGKASAN TRANSFORMASI")
        print("=" * 80)
        print(f"Shape: {report['original_shape']} → {report['final_shape']}")
        print(f"Kolom ditambahkan: {report['columns_added']}")
        print(f"Semua data sekarang numerik: {df_transformed.select_dtypes(include=[np.number]).shape[1]} kolom")
        print("=" * 80)
        
        return df_transformed
    
    def get_transformation_report(self, dataset_name: str = None) -> Dict:
        """
        Mendapatkan laporan transformasi
        
        Parameters:
        -----------
        dataset_name : str, optional
            Nama dataset spesifik. Jika None, return semua laporan
            
        Returns:
        --------
        Dict
            Laporan transformasi
        """
        if dataset_name:
            return self.transformation_report.get(dataset_name, {})
        return self.transformation_report
    
    def inverse_transform_predictions(self, dataset_name: str, column: str, encoded_values: np.ndarray) -> np.ndarray:
        """
        Mengubah kembali hasil prediksi ke nilai original
        
        Parameters:
        -----------
        dataset_name : str
            Nama dataset
        column : str
            Nama kolom yang di-encode
        encoded_values : np.ndarray
            Nilai yang sudah di-encode
            
        Returns:
        --------
        np.ndarray
            Nilai original
        """
        encoder_key = f"{dataset_name}_{column}"
        if encoder_key in self.label_encoders:
            return self.label_encoders[encoder_key].inverse_transform(encoded_values)
        else:
            raise ValueError(f"Encoder untuk {encoder_key} tidak ditemukan")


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
    
    transformer = DataTransformer()
    transformed_datasets = {}
    for name, df in cleaned_datasets.items():
        transformed_datasets[name] = transformer.transform_dataset(df, name)
