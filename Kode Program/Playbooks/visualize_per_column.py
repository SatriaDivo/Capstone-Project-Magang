"""
Playbook: Visualisasi Detail Missing Values Per Kolom
======================================================
Script untuk membuat visualisasi detail missing values untuk setiap kolom

Output:
- Bar chart untuk setiap kolom menunjukkan Missing vs Terisi
- Summary chart semua kolom

"""

import os
import sys
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Tambahkan path ke folder Scripts
SCRIPT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Scripts")
sys.path.insert(0, SCRIPT_DIR)


def visualize_missing_per_column(df: pd.DataFrame, dataset_name: str, output_folder: str):
    """
    Membuat visualisasi missing values untuk setiap kolom
    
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
    
    print("\n" + "=" * 100)
    print("MEMBUAT VISUALISASI MISSING VALUES PER KOLOM")
    print("=" * 100)
    
    # Analisis missing values per kolom
    missing_analysis = []
    for col in df.columns:
        total = len(df)
        missing = df[col].isnull().sum()
        filled = total - missing
        missing_pct = (missing / total) * 100
        
        missing_analysis.append({
            'Kolom': col,
            'Total': total,
            'Terisi': filled,
            'Missing': missing,
            'Pct_Missing': missing_pct
        })
    
    # Sort by missing percentage
    missing_df = pd.DataFrame(missing_analysis)
    missing_df = missing_df.sort_values('Pct_Missing', ascending=False)
    
    # 1. VISUALISASI SEMUA KOLOM DALAM SATU CHART
    print("\n1️⃣  Membuat overview chart semua kolom...")
    
    fig, ax = plt.subplots(figsize=(16, max(12, len(df.columns) * 0.3)))
    
    y_pos = np.arange(len(missing_df))
    
    # Bar untuk data terisi (hijau)
    bars1 = ax.barh(y_pos, missing_df['Terisi'], 
                     color='#2ecc71', label='Data Terisi', alpha=0.8)
    
    # Bar untuk data missing (merah) - stacked
    bars2 = ax.barh(y_pos, missing_df['Missing'], 
                     left=missing_df['Terisi'],
                     color='#e74c3c', label='Data Missing', alpha=0.8)
    
    # Tambahkan labels
    ax.set_yticks(y_pos)
    ax.set_yticklabels(missing_df['Kolom'], fontsize=8)
    ax.set_xlabel('Jumlah Data', fontsize=12, fontweight='bold')
    ax.set_title(f'Overview Missing Values Semua Kolom\n{dataset_name}\n({len(df):,} total baris)', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='lower right', fontsize=10)
    ax.grid(axis='x', alpha=0.3)
    
    # Tambahkan persentase di ujung bar
    for idx, (i, row) in enumerate(missing_df.iterrows()):
        if row['Pct_Missing'] > 0:
            ax.text(row['Total'], idx, f"  {row['Pct_Missing']:.1f}%", 
                   va='center', fontsize=7, color='red', fontweight='bold')
    
    plt.tight_layout()
    output_path = os.path.join(output_folder, f'{dataset_name}_overview_all_columns.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"   ✓ Disimpan: {output_path}")
    plt.close()
    
    # 2. VISUALISASI TERPISAH UNTUK SETIAP KOLOM
    print("\n2️⃣  Membuat visualisasi terpisah untuk setiap kolom...")
    
    cols_with_missing = missing_df[missing_df['Pct_Missing'] > 0]
    
    # Buat subfolder untuk visualisasi per kolom
    individual_folder = os.path.join(output_folder, "Individual_Columns")
    os.makedirs(individual_folder, exist_ok=True)
    
    if len(cols_with_missing) > 0:
        print(f"   Membuat {len(cols_with_missing)} visualisasi terpisah...")
        
        for idx, (_, row) in enumerate(cols_with_missing.iterrows(), 1):
            # Buat figure terpisah untuk setiap kolom
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
            
            col_name = row['Kolom']
            
            # LEFT: Pie Chart
            sizes = [row['Terisi'], row['Missing']]
            colors = ['#2ecc71', '#e74c3c']
            labels = [f"Data Terisi\n{row['Terisi']:,} baris", 
                     f"Data Missing\n{row['Missing']:,} baris"]
            
            wedges, texts, autotexts = ax1.pie(sizes, labels=labels, colors=colors,
                                               autopct=lambda pct: f'{pct:.1f}%' if pct > 0 else '',
                                               startangle=90,
                                               textprops={'fontsize': 11, 'fontweight': 'bold'})
            
            # Highlight jika missing > 50%
            if row['Pct_Missing'] > 50:
                wedges[1].set_edgecolor('darkred')
                wedges[1].set_linewidth(4)
            
            ax1.set_title('Proporsi Data', fontsize=12, fontweight='bold', pad=10)
            
            # RIGHT: Bar Chart
            categories = ['Terisi', 'Missing']
            values = [row['Terisi'], row['Missing']]
            bars = ax2.bar(categories, values, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
            
            ax2.set_ylabel('Jumlah Baris', fontsize=11, fontweight='bold')
            ax2.set_title('Perbandingan Jumlah', fontsize=12, fontweight='bold', pad=10)
            ax2.grid(axis='y', alpha=0.3)
            
            # Tambahkan nilai di atas bars
            for bar, val in zip(bars, values):
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(val):,}\n({val/row["Total"]*100:.1f}%)',
                        ha='center', va='bottom', fontsize=10, fontweight='bold')
            
            # Set y-axis limit untuk tampilan lebih baik
            ax2.set_ylim(0, row['Total'] * 1.15)
            
            # Suptitle dengan nama kolom lengkap
            display_name = col_name if len(col_name) <= 80 else col_name[:77] + '...'
            fig.suptitle(f'Kolom: {display_name}\nTotal Data: {row["Total"]:,} baris', 
                        fontsize=13, fontweight='bold', y=0.98)
            
            plt.tight_layout(rect=[0, 0, 1, 0.95])
            
            # Nama file yang aman (remove special characters)
            safe_filename = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in col_name)
            safe_filename = safe_filename[:100]  # Limit length
            
            output_path = os.path.join(individual_folder, f'kolom_{idx:03d}_{safe_filename}.png')
            plt.savefig(output_path, dpi=120, bbox_inches='tight')
            plt.close()
            
            # Progress indicator
            if idx % 10 == 0 or idx == len(cols_with_missing):
                print(f"   Progress: {idx}/{len(cols_with_missing)} visualisasi dibuat...")
        
        print(f"   ✓ Semua visualisasi tersimpan di: {individual_folder}")
    
    # 3. TABEL SUMMARY
    print("\n3️⃣  Membuat tabel summary...")
    
    # Ambil top 30 kolom dengan missing terbanyak
    top_missing = missing_df[missing_df['Pct_Missing'] > 0].head(30)
    
    if len(top_missing) > 0:
        fig, ax = plt.subplots(figsize=(16, max(10, len(top_missing) * 0.4)))
        ax.axis('tight')
        ax.axis('off')
        
        # Prepare data untuk tabel
        table_data = []
        for idx, (_, row) in enumerate(top_missing.iterrows(), 1):
            col_name = row['Kolom']
            if len(col_name) > 50:
                col_name = col_name[:47] + '...'
            
            table_data.append([
                idx,
                col_name,
                f"{row['Terisi']:,}",
                f"{row['Missing']:,}",
                f"{row['Pct_Missing']:.2f}%"
            ])
        
        # Buat tabel
        table = ax.table(cellText=table_data,
                        colLabels=['No', 'Nama Kolom', 'Data Terisi', 'Data Missing', '% Missing'],
                        cellLoc='left',
                        loc='center',
                        colWidths=[0.05, 0.55, 0.13, 0.13, 0.14])
        
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1, 2)
        
        # Style header
        for i in range(5):
            cell = table[(0, i)]
            cell.set_facecolor('#3498db')
            cell.set_text_props(weight='bold', color='white', fontsize=10)
        
        # Color rows based on missing percentage
        for i, (_, row) in enumerate(top_missing.iterrows(), 1):
            pct = row['Pct_Missing']
            if pct > 75:
                color = '#ffcccc'  # Light red
            elif pct > 50:
                color = '#ffe6cc'  # Light orange
            elif pct > 25:
                color = '#fff4cc'  # Light yellow
            else:
                color = '#e6f7ff'  # Light blue
            
            for j in range(5):
                table[(i, j)].set_facecolor(color)
        
        plt.title(f'Top 30 Kolom dengan Missing Values Terbanyak\n{dataset_name}\nTotal: {len(df):,} baris', 
                 fontsize=14, fontweight='bold', pad=20)
        
        output_path = os.path.join(output_folder, f'{dataset_name}_summary_table.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"   ✓ Disimpan: {output_path}")
        plt.close()
    
    # 4. GROUPED BAR CHART (Top 20)
    print("\n4️⃣  Membuat grouped bar chart...")
    
    top_20 = missing_df[missing_df['Pct_Missing'] > 0].head(20)
    
    if len(top_20) > 0:
        fig, ax = plt.subplots(figsize=(16, 10))
        
        x = np.arange(len(top_20))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, top_20['Terisi'], width, 
                      label='Data Terisi', color='#2ecc71', alpha=0.8)
        bars2 = ax.bar(x + width/2, top_20['Missing'], width,
                      label='Data Missing', color='#e74c3c', alpha=0.8)
        
        # Tambahkan label
        ax.set_xlabel('Kolom', fontsize=12, fontweight='bold')
        ax.set_ylabel('Jumlah Data', fontsize=12, fontweight='bold')
        ax.set_title(f'Top 20 Kolom: Perbandingan Data Terisi vs Missing\n{dataset_name}', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        
        # Truncate labels
        labels = [col[:30] + '...' if len(col) > 30 else col for col in top_20['Kolom']]
        ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8)
        ax.legend(fontsize=11)
        ax.grid(axis='y', alpha=0.3)
        
        # Tambahkan nilai di atas bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                if height > 0:
                    ax.text(bar.get_x() + bar.get_width()/2., height,
                           f'{int(height):,}',
                           ha='center', va='bottom', fontsize=7, rotation=90)
        
        plt.tight_layout()
        output_path = os.path.join(output_folder, f'{dataset_name}_top20_comparison.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"   ✓ Disimpan: {output_path}")
        plt.close()
    
    print("\n" + "=" * 100)
    print("✅ VISUALISASI PER KOLOM SELESAI")
    print("=" * 100)
    
    return missing_df


def main():
    """Fungsi utama"""
    
    print("\n" + "=" * 100)
    print("PLAYBOOK: VISUALISASI DETAIL MISSING VALUES PER KOLOM")
    print("=" * 100)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 100)
    
    # Konfigurasi path
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    INPUT_FILE = os.path.join(BASE_DIR, "Output", "hasil survey  31 januari 2026_cleaned.xlsx")
    VIZ_FOLDER = os.path.join(BASE_DIR, "Output", "Visualizations_Per_Kolom")
    
    try:
        # Load data
        print("\n📂 Membaca data cleaned...")
        
        if not os.path.exists(INPUT_FILE):
            print(f"\n❌ Error: File tidak ditemukan: {INPUT_FILE}")
            print("   Jalankan cleaning terlebih dahulu: python run_cleaning_only.py")
            return 1
        
        df = pd.read_excel(INPUT_FILE)
        dataset_name = "hasil survey  31 januari 2026"
        
        print(f"   ✓ Berhasil dimuat: {df.shape[0]:,} baris × {df.shape[1]} kolom")
        
        # Buat visualisasi
        missing_df = visualize_missing_per_column(df, dataset_name, VIZ_FOLDER)
        
        # Summary
        print("\n" + "=" * 100)
        print("RINGKASAN")
        print("=" * 100)
        
        total_missing_cols = len(missing_df[missing_df['Pct_Missing'] > 0])
        print(f"\n📊 Total kolom dengan missing values: {total_missing_cols} dari {len(df.columns)} kolom")
        
        # Breakdown by category
        print(f"\n📈 Breakdown berdasarkan persentase missing:")
        print(f"   • 0% (tidak ada missing)    : {len(missing_df[missing_df['Pct_Missing'] == 0])} kolom")
        print(f"   • 1-25% missing             : {len(missing_df[(missing_df['Pct_Missing'] > 0) & (missing_df['Pct_Missing'] <= 25)])} kolom")
        print(f"   • 26-50% missing            : {len(missing_df[(missing_df['Pct_Missing'] > 25) & (missing_df['Pct_Missing'] <= 50)])} kolom")
        print(f"   • 51-75% missing            : {len(missing_df[(missing_df['Pct_Missing'] > 50) & (missing_df['Pct_Missing'] <= 75)])} kolom")
        print(f"   • 76-100% missing           : {len(missing_df[missing_df['Pct_Missing'] > 75])} kolom")
        
        print(f"\n📁 Visualisasi tersimpan di:")
        print(f"   {VIZ_FOLDER}")
        
        # Count all visualization files
        individual_folder = os.path.join(VIZ_FOLDER, "Individual_Columns")
        individual_files = [f for f in os.listdir(individual_folder) if f.endswith('.png')] if os.path.exists(individual_folder) else []
        main_files = [f for f in os.listdir(VIZ_FOLDER) if f.endswith('.png') and os.path.isfile(os.path.join(VIZ_FOLDER, f))]
        
        print(f"\n   📊 Visualisasi overview: {len(main_files)} file")
        print(f"   📁 Visualisasi per kolom: {len(individual_files)} file")
        print(f"   📈 Total: {len(main_files) + len(individual_files)} file visualisasi")
        
        print("\n" + "=" * 100)
        print("✅ SELESAI!")
        print("=" * 100)
        print(f"Waktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        return 0
        
    except Exception as e:
        print(f"\n\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
