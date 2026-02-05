"""
STATISTICAL ANALYSIS - RIGOR & HYPOTHESIS TESTING
==================================================

Melakukan statistical testing untuk validasi insight dari EDA:
1. Chi-Square Test - Hubungan antar variabel kategorik
2. Confidence Intervals - Margin of error untuk proporsi
3. Correlation Analysis - Hubungan variabel numerik
4. ANOVA - Perbedaan mean antar grup

Output:
- Statistical test results dengan p-values
- Correlation heatmap
- Confidence intervals untuk key metrics
- Statistical summary report

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from scipy import stats
from scipy.stats import chi2_contingency, pearsonr, f_oneway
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
VIZ_FOLDER = OUTPUT_FOLDER / "Visualizations" / "Statistical"
VIZ_FOLDER.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load cleaned dataset"""
    print("=" * 100)
    print("STATISTICAL ANALYSIS - HYPOTHESIS TESTING")
    print("=" * 100)
    print(f"\nMemuat data dari: {DATA_PATH.name}")
    
    df = pd.read_excel(DATA_PATH)
    print(f"Data dimuat: {len(df):,} responden, {len(df.columns)} kolom")
    return df


def chi_square_test(df):
    """Chi-Square Test untuk hubungan kategorik"""
    print("\n" + "=" * 100)
    print("CHI-SQUARE TESTS - CATEGORICAL RELATIONSHIPS")
    print("=" * 100)
    
    results = []
    
    # Test 1: Jenis Kelamin vs Rencana Perjalanan
    col_gender = 'Jenis kelamin:'
    col_travel = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    
    if col_gender in df.columns and col_travel in df.columns:
        print("\n1. Jenis Kelamin vs Rencana Perjalanan 2026")
        print("-" * 100)
        
        crosstab = pd.crosstab(df[col_gender], df[col_travel])
        chi2, p_value, dof, expected = chi2_contingency(crosstab)
        
        print(f"   Chi-Square Statistic: {chi2:.4f}")
        print(f"   P-value: {p_value:.6f}")
        print(f"   Degrees of Freedom: {dof}")
        
        if p_value < 0.001:
            significance = "HIGHLY SIGNIFICANT (p < 0.001)"
        elif p_value < 0.01:
            significance = "VERY SIGNIFICANT (p < 0.01)"
        elif p_value < 0.05:
            significance = "SIGNIFICANT (p < 0.05)"
        else:
            significance = "NOT SIGNIFICANT (p >= 0.05)"
        
        print(f"   Result: {significance}")
        print(f"\n   Interpretation:")
        if p_value < 0.05:
            print(f"   Ada hubungan yang signifikan antara jenis kelamin dan rencana perjalanan.")
        else:
            print(f"   Tidak ada hubungan yang signifikan antara jenis kelamin dan rencana perjalanan.")
        
        results.append({
            'Test': 'Jenis Kelamin × Rencana Perjalanan',
            'Chi2': chi2,
            'P-value': p_value,
            'Significant': 'Yes' if p_value < 0.05 else 'No'
        })
        
        # Crosstab visualization
        plt.figure(figsize=(10, 6))
        crosstab_pct = crosstab.div(crosstab.sum(axis=1), axis=0) * 100
        crosstab_pct.plot(kind='bar', stacked=False)
        plt.title(f'Jenis Kelamin vs Rencana Perjalanan\n(Chi² = {chi2:.2f}, p = {p_value:.4f})', 
                  fontsize=14, fontweight='bold')
        plt.xlabel('Jenis Kelamin', fontsize=12)
        plt.ylabel('Persentase (%)', fontsize=12)
        plt.legend(title='Rencana Perjalanan', bbox_to_anchor=(1.05, 1))
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(VIZ_FOLDER / '01_chi_square_gender_travel.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    # Test 2: Pendidikan vs Rencana Perjalanan
    col_edu = 'Pendidikan terakhir Anda?'
    
    if col_edu in df.columns and col_travel in df.columns:
        print("\n2. Pendidikan vs Rencana Perjalanan 2026")
        print("-" * 100)
        
        crosstab = pd.crosstab(df[col_edu], df[col_travel])
        chi2, p_value, dof, expected = chi2_contingency(crosstab)
        
        print(f"   Chi-Square Statistic: {chi2:.4f}")
        print(f"   P-value: {p_value:.6f}")
        print(f"   Degrees of Freedom: {dof}")
        
        if p_value < 0.001:
            significance = "HIGHLY SIGNIFICANT (p < 0.001)"
        elif p_value < 0.01:
            significance = "VERY SIGNIFICANT (p < 0.01)"
        elif p_value < 0.05:
            significance = "SIGNIFICANT (p < 0.05)"
        else:
            significance = "NOT SIGNIFICANT (p >= 0.05)"
        
        print(f"   Result: {significance}")
        
        results.append({
            'Test': 'Pendidikan × Rencana Perjalanan',
            'Chi2': chi2,
            'P-value': p_value,
            'Significant': 'Yes' if p_value < 0.05 else 'No'
        })
    
    return pd.DataFrame(results)


def confidence_intervals(df):
    """Confidence Intervals untuk key metrics"""
    print("\n" + "=" * 100)
    print("CONFIDENCE INTERVALS - PROPORTION ESTIMATES")
    print("=" * 100)
    
    col_travel = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    
    results = []
    
    if col_travel in df.columns:
        # Proporsi pemudik
        total = df[col_travel].notna().sum()
        pemudik = (df[col_travel].str.strip() == 'a. Ya').sum()
        proportion = pemudik / total
        
        # 95% Confidence Interval
        z_score = 1.96  # 95% CI
        se = np.sqrt((proportion * (1 - proportion)) / total)
        ci_lower = proportion - z_score * se
        ci_upper = proportion + z_score * se
        margin_error = z_score * se
        
        print(f"\n1. Proporsi Responden yang Berencana Mudik 2026")
        print("-" * 100)
        print(f"   Sample size: {total:,}")
        print(f"   Pemudik: {pemudik:,} ({proportion*100:.2f}%)")
        print(f"   95% Confidence Interval: [{ci_lower*100:.2f}%, {ci_upper*100:.2f}%]")
        print(f"   Margin of Error: ±{margin_error*100:.2f}%")
        print(f"\n   Interpretation:")
        print(f"   Kita 95% yakin bahwa proporsi sebenarnya pemudik di populasi")
        print(f"   berada di antara {ci_lower*100:.2f}% dan {ci_upper*100:.2f}%")
        
        results.append({
            'Metric': 'Proporsi Pemudik 2026',
            'Estimate': f"{proportion*100:.2f}%",
            'CI_Lower': f"{ci_lower*100:.2f}%",
            'CI_Upper': f"{ci_upper*100:.2f}%",
            'Margin_Error': f"±{margin_error*100:.2f}%"
        })
    
    # Proporsi moda transportasi (untuk pemudik)
    col_transport = 'Berdasarkan pertimbangan tersebut, transportasi utama apa yang akan Anda gunakan untuk perjalanan ke luar kota pada masa Lebaran?'
    
    if col_transport in df.columns:
        df_pemudik = df[df[col_travel].str.strip() == 'a. Ya'].copy()
        total_pemudik = len(df_pemudik)
        
        # Mobil pribadi
        mobil = (df_pemudik[col_transport].str.contains('Mobil pribadi', na=False)).sum()
        prop_mobil = mobil / total_pemudik
        se_mobil = np.sqrt((prop_mobil * (1 - prop_mobil)) / total_pemudik)
        ci_lower_mobil = prop_mobil - 1.96 * se_mobil
        ci_upper_mobil = prop_mobil + 1.96 * se_mobil
        
        print(f"\n2. Proporsi Pemudik Menggunakan Mobil Pribadi")
        print("-" * 100)
        print(f"   Sample size (pemudik): {total_pemudik:,}")
        print(f"   Mobil pribadi: {mobil:,} ({prop_mobil*100:.2f}%)")
        print(f"   95% Confidence Interval: [{ci_lower_mobil*100:.2f}%, {ci_upper_mobil*100:.2f}%]")
        print(f"   Margin of Error: ±{(1.96 * se_mobil)*100:.2f}%")
        
        results.append({
            'Metric': 'Pemudik Mobil Pribadi',
            'Estimate': f"{prop_mobil*100:.2f}%",
            'CI_Lower': f"{ci_lower_mobil*100:.2f}%",
            'CI_Upper': f"{ci_upper_mobil*100:.2f}%",
            'Margin_Error': f"±{(1.96 * se_mobil)*100:.2f}%"
        })
    
    return pd.DataFrame(results)


def correlation_analysis(df):
    """Correlation analysis untuk variabel numerik"""
    print("\n" + "=" * 100)
    print("CORRELATION ANALYSIS - NUMERICAL RELATIONSHIPS")
    print("=" * 100)
    
    # Convert categorical to numeric where possible
    # Penghasilan mapping
    income_map = {
        'a.\tTidak punya penghasilan ': 0,
        'b.\t≤ 2,5 juta': 1.25,
        'c.\t> 2,5 juta s.d. 5 juta': 3.75,
        'd.\t> 5 juta s.d. 10 juta': 7.5,
        'e.\t> 10 juta s.d. 20 juta': 15,
        'f.\t> 20 juta s.d. 30 juta': 25,
        'g.\t> 30 juta': 35,
        'h.\tTidak ingin menjawab': np.nan
    }
    
    col_income = 'Berapa penghasilan per bulan saat ini?'
    if col_income in df.columns:
        df['income_numeric'] = df[col_income].map(income_map)
    
    # Jumlah pemudik (numeric)
    col_jumlah = 'Berapa jumlah orang yang melakukan perjalanan ke luar kota termasuk Anda?'
    if col_jumlah in df.columns:
        # Extract numeric dari kategori
        df['jumlah_numeric'] = df[col_jumlah].str.extract(r'(\d+)').astype(float)
    
    # Select numeric columns for correlation
    numeric_cols = ['income_numeric', 'jumlah_numeric']
    numeric_cols = [col for col in numeric_cols if col in df.columns]
    
    if len(numeric_cols) >= 2:
        corr_data = df[numeric_cols].dropna()
        
        if len(corr_data) > 0:
            # Correlation matrix
            corr_matrix = corr_data.corr()
            
            print(f"\nCorrelation Matrix:")
            print(corr_matrix)
            
            # Heatmap
            plt.figure(figsize=(10, 8))
            sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='coolwarm', 
                       center=0, square=True, linewidths=1,
                       cbar_kws={"shrink": 0.8})
            plt.title('Correlation Heatmap - Numerical Variables', 
                     fontsize=14, fontweight='bold', pad=20)
            plt.tight_layout()
            plt.savefig(VIZ_FOLDER / '02_correlation_heatmap.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            print(f"\nHeatmap saved to: {VIZ_FOLDER / '02_correlation_heatmap.png'}")
    
    return corr_matrix if len(numeric_cols) >= 2 else None





def main():
    """Main execution"""
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Load data
    df = load_data()
    
    # Chi-Square Tests
    chi_results = chi_square_test(df)
    
    # Confidence Intervals
    ci_results = confidence_intervals(df)
    
    # Correlation Analysis
    corr_matrix = correlation_analysis(df)
    
    print("\n" + "=" * 100)
    print("ANALISIS SELESAI")
    print("=" * 100)
    print(f"\nOutput:")
    print(f"   - Visualisasi: {len(list(VIZ_FOLDER.glob('*.png')))} file PNG")
    print("=" * 100 + "\n")


if __name__ == "__main__":
    main()
