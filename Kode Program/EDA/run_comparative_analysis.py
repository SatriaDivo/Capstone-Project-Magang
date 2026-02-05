"""
COMPARATIVE ANALYSIS - YEAR-OVER-YEAR & SEGMENT COMPARISON
===========================================================

Melakukan perbandingan mendalam:
1. Perbandingan 2025 vs 2026 (Year-over-Year)
2. Pemudik vs Non-Pemudik Profiling
3. Regional Comparison (Jakarta vs Other Cities)
4. Growth Rate & Trend Analysis

Output:
- Comparison charts (side-by-side, growth rate)
- Segment profiling tables
- Regional behavior differences
- Trend analysis report

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings('ignore')

# Konfigurasi
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

# Path
DATA_PATH = Path(r"D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx")
OUTPUT_FOLDER = Path(__file__).parent / "Output"
VIZ_FOLDER = OUTPUT_FOLDER / "Visualizations" / "Comparative"
VIZ_FOLDER.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load cleaned dataset"""
    print("=" * 100)
    print("COMPARATIVE ANALYSIS - YEAR-OVER-YEAR & SEGMENTS")
    print("=" * 100)
    print(f"\nMemuat data dari: {DATA_PATH.name}")
    
    df = pd.read_excel(DATA_PATH)
    print(f"Data dimuat: {len(df):,} responden, {len(df.columns)} kolom")
    return df


def compare_2025_vs_2026(df):
    """Perbandingan perilaku perjalanan 2025 vs 2026"""
    print("\n" + "=" * 100)
    print("YEAR-OVER-YEAR COMPARISON: 2025 vs 2026")
    print("=" * 100)
    
    col_2025 = 'Pada masa liburan Lebaran 2025 yang lalu, apakah Anda melakukan perjalanan ke luar kota?'
    col_2026 = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    
    results = []
    
    if col_2025 in df.columns and col_2026 in df.columns:
        # Hitung proporsi
        total = len(df)
        
        # 2025
        travel_2025 = (df[col_2025].str.contains('Ya', na=False)).sum()
        prop_2025 = (travel_2025 / total) * 100
        
        # 2026
        travel_2026 = (df[col_2026].str.strip() == 'a. Ya').sum()
        prop_2026 = (travel_2026 / total) * 100
        
        # Growth
        growth_pct = prop_2026 - prop_2025
        growth_rate = ((travel_2026 - travel_2025) / travel_2025) * 100 if travel_2025 > 0 else 0
        
        print("\nRINGKASAN PERBANDINGAN:")
        print("-" * 100)
        print(f"2025 (Actual)      : {travel_2025:,} responden ({prop_2025:.2f}%)")
        print(f"2026 (Planned)     : {travel_2026:,} responden ({prop_2026:.2f}%)")
        print(f"Perubahan Absolut  : {travel_2026 - travel_2025:,} responden")
        print(f"Perubahan Proporsi : {growth_pct:+.2f} percentage points")
        print(f"Growth Rate        : {growth_rate:+.2f}%")
        
        if growth_pct > 0:
            print(f"\nINSIGHT: Terjadi peningkatan {growth_pct:.2f}% dalam rencana perjalanan.")
            print(f"         Ini mengindikasikan pemulihan ekonomi dan mobilitas pasca pandemi.")
        elif growth_pct < 0:
            print(f"\nINSIGHT: Terjadi penurunan {abs(growth_pct):.2f}% dalam rencana perjalanan.")
        else:
            print(f"\nINSIGHT: Tidak ada perubahan signifikan dalam perilaku perjalanan.")
        
        results.append({
            'Year': '2025',
            'Travelers': travel_2025,
            'Percentage': f"{prop_2025:.2f}%"
        })
        
        results.append({
            'Year': '2026',
            'Travelers': travel_2026,
            'Percentage': f"{prop_2026:.2f}%"
        })
        
        # Visualization
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Chart 1: Side-by-side comparison
        years = ['2025\n(Actual)', '2026\n(Planned)']
        values = [prop_2025, prop_2026]
        colors = ['#3498db', '#e74c3c']
        
        bars = ax1.bar(years, values, color=colors, alpha=0.8, edgecolor='black')
        ax1.set_ylabel('Persentase Pemudik (%)', fontsize=12, fontweight='bold')
        ax1.set_title('Perbandingan Proporsi Pemudik 2025 vs 2026', 
                     fontsize=14, fontweight='bold')
        ax1.set_ylim(0, 100)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        # Add growth annotation
        ax1.annotate(f'Growth: {growth_pct:+.1f}pp\n({growth_rate:+.1f}%)',
                    xy=(0.5, max(values)),
                    xytext=(0.5, max(values) + 5),
                    ha='center',
                    fontsize=11,
                    bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))
        
        # Chart 2: Growth visualization
        categories = ['Tidak Mudik', 'Mudik']
        data_2025 = [total - travel_2025, travel_2025]
        data_2026 = [total - travel_2026, travel_2026]
        
        x = np.arange(len(categories))
        width = 0.35
        
        bars1 = ax2.bar(x - width/2, data_2025, width, label='2025', color='#3498db', alpha=0.8)
        bars2 = ax2.bar(x + width/2, data_2026, width, label='2026', color='#e74c3c', alpha=0.8)
        
        ax2.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
        ax2.set_title('Distribusi Pemudik vs Non-Pemudik (2025 vs 2026)', 
                     fontsize=14, fontweight='bold')
        ax2.set_xticks(x)
        ax2.set_xticklabels(categories)
        ax2.legend()
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height):,}',
                        ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(VIZ_FOLDER / '01_yoy_comparison_2025_2026.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"\nVisualisasi saved: 01_yoy_comparison_2025_2026.png")
    
    return pd.DataFrame(results)


def compare_pemudik_vs_nonpemudik(df):
    """Profiling Pemudik vs Non-Pemudik"""
    print("\n" + "=" * 100)
    print("SEGMENT COMPARISON: PEMUDIK vs NON-PEMUDIK")
    print("=" * 100)
    
    col_travel = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    col_gender = 'Jenis kelamin:'
    col_edu = 'Pendidikan terakhir Anda?'
    col_income = 'Berapa penghasilan per bulan saat ini?'
    
    # Split data
    df_pemudik = df[df[col_travel].str.strip() == 'a. Ya'].copy()
    df_nonpemudik = df[df[col_travel].str.strip() == 'b. Tidak'].copy()
    
    print(f"\nSample Size:")
    print(f"  Pemudik     : {len(df_pemudik):,} ({len(df_pemudik)/len(df)*100:.1f}%)")
    print(f"  Non-Pemudik : {len(df_nonpemudik):,} ({len(df_nonpemudik)/len(df)*100:.1f}%)")
    
    comparisons = []
    
    # Gender comparison
    if col_gender in df.columns:
        print("\n1. PERBANDINGAN JENIS KELAMIN:")
        print("-" * 100)
        
        gender_pemudik = df_pemudik[col_gender].value_counts(normalize=True) * 100
        gender_nonpemudik = df_nonpemudik[col_gender].value_counts(normalize=True) * 100
        
        for gender in gender_pemudik.index:
            pct_pemudik = gender_pemudik.get(gender, 0)
            pct_nonpemudik = gender_nonpemudik.get(gender, 0)
            diff = pct_pemudik - pct_nonpemudik
            
            print(f"  {gender}:")
            print(f"    Pemudik: {pct_pemudik:.1f}% | Non-Pemudik: {pct_nonpemudik:.1f}% | Diff: {diff:+.1f}pp")
            
            comparisons.append({
                'Category': 'Jenis Kelamin',
                'Value': gender,
                'Pemudik_%': pct_pemudik,
                'Non-Pemudik_%': pct_nonpemudik,
                'Difference_pp': diff
            })
    
    # Education comparison
    if col_edu in df.columns:
        print("\n2. PERBANDINGAN PENDIDIKAN (Top 3):")
        print("-" * 100)
        
        edu_pemudik = df_pemudik[col_edu].value_counts(normalize=True).head(3) * 100
        edu_nonpemudik = df_nonpemudik[col_edu].value_counts(normalize=True).head(3) * 100
        
        for edu in edu_pemudik.index:
            pct_pemudik = edu_pemudik.get(edu, 0)
            pct_nonpemudik = edu_nonpemudik.get(edu, 0)
            diff = pct_pemudik - pct_nonpemudik
            
            print(f"  {edu}:")
            print(f"    Pemudik: {pct_pemudik:.1f}% | Non-Pemudik: {pct_nonpemudik:.1f}% | Diff: {diff:+.1f}pp")
            
            comparisons.append({
                'Category': 'Pendidikan',
                'Value': edu[:30] + '...' if len(edu) > 30 else edu,
                'Pemudik_%': pct_pemudik,
                'Non-Pemudik_%': pct_nonpemudik,
                'Difference_pp': diff
            })
    
    # Income comparison
    if col_income in df.columns:
        print("\n3. PERBANDINGAN PENGHASILAN (Top 3):")
        print("-" * 100)
        
        income_pemudik = df_pemudik[col_income].value_counts(normalize=True).head(3) * 100
        income_nonpemudik = df_nonpemudik[col_income].value_counts(normalize=True).head(3) * 100
        
        for income in income_pemudik.index:
            pct_pemudik = income_pemudik.get(income, 0)
            pct_nonpemudik = income_nonpemudik.get(income, 0)
            diff = pct_pemudik - pct_nonpemudik
            
            print(f"  {income}:")
            print(f"    Pemudik: {pct_pemudik:.1f}% | Non-Pemudik: {pct_nonpemudik:.1f}% | Diff: {diff:+.1f}pp")
            
            comparisons.append({
                'Category': 'Penghasilan',
                'Value': income[:30] + '...' if len(income) > 30 else income,
                'Pemudik_%': pct_pemudik,
                'Non-Pemudik_%': pct_nonpemudik,
                'Difference_pp': diff
            })
    
    # Visualization: Gender comparison
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    if col_gender in df.columns:
        # Pemudik
        gender_pemudik.plot(kind='bar', ax=axes[0], color='#e74c3c', alpha=0.8)
        axes[0].set_title('Pemudik - Jenis Kelamin', fontsize=12, fontweight='bold')
        axes[0].set_ylabel('Persentase (%)', fontsize=10)
        axes[0].set_xlabel('')
        axes[0].tick_params(axis='x', rotation=45)
        
        # Non-Pemudik
        gender_nonpemudik.plot(kind='bar', ax=axes[1], color='#3498db', alpha=0.8)
        axes[1].set_title('Non-Pemudik - Jenis Kelamin', fontsize=12, fontweight='bold')
        axes[1].set_ylabel('Persentase (%)', fontsize=10)
        axes[1].set_xlabel('')
        axes[1].tick_params(axis='x', rotation=45)
    
    plt.suptitle('Profiling: Pemudik vs Non-Pemudik', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '02_pemudik_vs_nonpemudik.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"\nVisualisasi saved: 02_pemudik_vs_nonpemudik.png")
    
    return pd.DataFrame(comparisons)


def regional_comparison(df):
    """Perbandingan regional (Jakarta vs Other)"""
    print("\n" + "=" * 100)
    print("REGIONAL COMPARISON: JAKARTA vs OTHER CITIES")
    print("=" * 100)
    
    col_domicile = 'Daerah tempat tinggal/domisili Anda saat ini?'
    col_travel = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    
    if col_domicile in df.columns and col_travel in df.columns:
        # Klasifikasi Jakarta vs Non-Jakarta
        df['is_jakarta'] = df[col_domicile].str.contains('DKI Jakarta', na=False)
        
        jakarta_df = df[df['is_jakarta'] == True].copy()
        other_df = df[df['is_jakarta'] == False].copy()
        
        print(f"\nSample Size:")
        print(f"  Jakarta  : {len(jakarta_df):,} ({len(jakarta_df)/len(df)*100:.1f}%)")
        print(f"  Non-Jakarta : {len(other_df):,} ({len(other_df)/len(df)*100:.1f}%)")
        
        # Proporsi mudik
        jakarta_mudik = (jakarta_df[col_travel].str.strip() == 'a. Ya').sum()
        jakarta_mudik_pct = (jakarta_mudik / len(jakarta_df)) * 100
        
        other_mudik = (other_df[col_travel].str.strip() == 'a. Ya').sum()
        other_mudik_pct = (other_mudik / len(other_df)) * 100
        
        print(f"\nProporsi Mudik:")
        print(f"  Jakarta     : {jakarta_mudik:,} / {len(jakarta_df):,} ({jakarta_mudik_pct:.1f}%)")
        print(f"  Non-Jakarta : {other_mudik:,} / {len(other_df):,} ({other_mudik_pct:.1f}%)")
        print(f"  Difference  : {jakarta_mudik_pct - other_mudik_pct:+.1f} percentage points")
        
        if jakarta_mudik_pct > other_mudik_pct:
            print(f"\nINSIGHT: Penduduk Jakarta {jakarta_mudik_pct - other_mudik_pct:.1f}pp lebih tinggi mudik.")
            print(f"         Ini wajar karena Jakarta adalah kota perantauan utama.")
        else:
            print(f"\nINSIGHT: Penduduk non-Jakarta {other_mudik_pct - jakarta_mudik_pct:.1f}pp lebih tinggi mudik.")
        
        # Visualization
        fig, ax = plt.subplots(figsize=(10, 6))
        
        categories = ['Jakarta', 'Non-Jakarta']
        mudik_pct = [jakarta_mudik_pct, other_mudik_pct]
        colors = ['#e74c3c', '#3498db']
        
        bars = ax.bar(categories, mudik_pct, color=colors, alpha=0.8, edgecolor='black')
        ax.set_ylabel('Persentase Mudik (%)', fontsize=12, fontweight='bold')
        ax.set_title('Perbandingan Proporsi Mudik: Jakarta vs Non-Jakarta', 
                    fontsize=14, fontweight='bold')
        ax.set_ylim(0, 100)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}%',
                   ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(VIZ_FOLDER / '03_regional_jakarta_vs_other.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"\nVisualisasi saved: 03_regional_jakarta_vs_other.png")
        
        return {
            'Jakarta': jakarta_mudik_pct,
            'Non-Jakarta': other_mudik_pct,
            'Difference': jakarta_mudik_pct - other_mudik_pct
        }
    
    return None





def main():
    """Main execution"""
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Load data
    df = load_data()
    
    # Year-over-Year Comparison
    yoy_results = compare_2025_vs_2026(df)
    
    # Pemudik vs Non-Pemudik
    segment_results = compare_pemudik_vs_nonpemudik(df)
    
    # Regional Comparison
    regional_results = regional_comparison(df)
    
    print("\n" + "=" * 100)
    print("ANALISIS SELESAI")
    print("=" * 100)
    print(f"\nOutput:")
    print(f"   - Visualisasi: {len(list(VIZ_FOLDER.glob('*.png')))} file PNG")
    print("=" * 100 + "\n")


if __name__ == "__main__":
    main()
