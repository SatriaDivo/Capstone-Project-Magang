"""
Data Loader Module
==================
Module untuk membaca dan memuat data dari file Excel

"""

import pandas as pd
import os
from typing import Dict


class DataLoader:
    """Class untuk menangani pembacaan data dari berbagai sumber"""
    
    def __init__(self, data_folder: str):
        """
        Initialize DataLoader
        
        Parameters:
        -----------
        data_folder : str
            Path ke folder yang berisi file data
        """
        self.data_folder = data_folder
        self.datasets = {}
    
    def load_excel_files(self) -> Dict[str, pd.DataFrame]:
        """
        Membaca semua file Excel (.xlsx) dari folder data
        
        Returns:
        --------
        Dict[str, pd.DataFrame]
            Dictionary dengan nama file sebagai key dan DataFrame sebagai value
        """
        print("=" * 80)
        print("MEMUAT DATA DARI FILE EXCEL")
        print("=" * 80)
        
        if not os.path.exists(self.data_folder):
            raise FileNotFoundError(f"Folder tidak ditemukan: {self.data_folder}")
        
        excel_files = [f for f in os.listdir(self.data_folder) if f.endswith('.xlsx')]
        
        if not excel_files:
            raise FileNotFoundError(f"Tidak ada file Excel (.xlsx) di folder: {self.data_folder}")
        
        print(f"\nDitemukan {len(excel_files)} file Excel:")
        
        for file in excel_files:
            file_path = os.path.join(self.data_folder, file)
            file_name = file.replace('.xlsx', '')
            
            try:
                print(f"\n📂 Membaca: {file}")
                df = pd.read_excel(file_path)
                self.datasets[file_name] = df
                print(f"   ✓ Berhasil dimuat: {df.shape[0]:,} baris × {df.shape[1]} kolom")
                print(f"   ✓ Ukuran memori: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            
            except Exception as e:
                print(f"   ✗ Error membaca {file}: {str(e)}")
        
        print("\n" + "=" * 80)
        print(f"TOTAL: {len(self.datasets)} dataset berhasil dimuat")
        print("=" * 80)
        
        return self.datasets
    
    def get_dataset_info(self) -> None:
        """Menampilkan informasi ringkas tentang semua dataset yang dimuat"""
        if not self.datasets:
            print("Belum ada dataset yang dimuat. Jalankan load_excel_files() terlebih dahulu.")
            return
        
        print("\n" + "=" * 80)
        print("INFORMASI DATASET")
        print("=" * 80)
        
        for name, df in self.datasets.items():
            print(f"\n📊 Dataset: {name}")
            print(f"   • Dimensi: {df.shape[0]:,} baris × {df.shape[1]} kolom")
            print(f"   • Kolom: {', '.join(df.columns[:5].tolist())}" + 
                  (f", ... (+{len(df.columns)-5} lainnya)" if len(df.columns) > 5 else ""))
            print(f"   • Missing values: {df.isnull().sum().sum():,} cells")
            print(f"   • Duplicates: {df.duplicated().sum():,} rows")


if __name__ == "__main__":
    # Contoh penggunaan
    data_path = "../../Data"
    
    loader = DataLoader(data_path)
    datasets = loader.load_excel_files()
    loader.get_dataset_info()
