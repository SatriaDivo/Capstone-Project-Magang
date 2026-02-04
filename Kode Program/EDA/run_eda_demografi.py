"""
EXPLORATORY DATA ANALYSIS - DEMOGRAFI RESPONDEN
================================================

Menganalisis 5 kolom dengan kelengkapan data terbaik (<10% missing):
1. Jenis kelamin
2. Pendidikan terakhir  
3. Penghasilan per bulan
4. Berencana melakukan perjalanan Lebaran 2026
5. Melakukan perjalanan Lebaran 2025 lalu

Output:
- Statistik deskriptif
- Visualisasi distribusi
- Crosstab analysis
- Laporan text lengkap

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
from datetime import datetime

warnings.filterwarnings('ignore')

# Konfigurasi
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Path
DATA_PATH = Path(r"D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx")
OUTPUT_FOLDER = Path(__file__).parent / "Output"
VIZ_FOLDER = OUTPUT_FOLDER / "Visualizations" / "Demografi"
VIZ_FOLDER.mkdir(parents=True, exist_ok=True)

# Kolom target (5 kolom dengan data paling lengkap)
KOLOM_DEMOGRAFI = [
    'Jenis kelamin:',
    'Pendidikan terakhir Anda?',
    'Berapa penghasilan per bulan saat ini?',
    'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?',
    'Pada masa liburan Lebaran 2025 yang lalu, apakah Anda melakukan perjalanan ke luar kota?'
]


def load_data():
    """Load cleaned dataset"""
    print("=" * 100)
    print("EXPLORATORY DATA ANALYSIS - DEMOGRAFI RESPONDEN")
    print("=" * 100)
    print(f"\n⏳ Memuat data dari: {DATA_PATH.name}")
    
    df = pd.read_excel(DATA_PATH)
    print(f"✅ Data dimuat: {df.shape[0]:,} baris × {df.shape[1]} kolom")
    
    return df


def analyze_column_completeness(df):
    """Analisis kelengkapan data untuk kolom demografi"""
    print("\n" + "=" * 100)
    print("📊 ANALISIS KELENGKAPAN DATA")
    print("=" * 100)
    
    summary = []
    for col in KOLOM_DEMOGRAFI:
        if col in df.columns:
            total = len(df)
            missing = df[col].isna().sum()
            filled = total - missing
            pct_filled = (filled / total) * 100
            
            summary.append({
                'Kolom': col,
                'Total': total,
                'Terisi': filled,
                'Missing': missing,
                'Pct_Terisi': pct_filled
            })
            
            print(f"\n{col}")
            print(f"  Terisi: {filled:,} ({pct_filled:.2f}%)")
            print(f"  Missing: {missing:,} ({100-pct_filled:.2f}%)")
    
    return pd.DataFrame(summary)


def analyze_jenis_kelamin(df):
    """Analisis distribusi jenis kelamin"""
    col = 'Jenis kelamin:'
    print("\n" + "-" * 100)
    print(f"1️⃣  JENIS KELAMIN")
    print("-" * 100)
    
    # Hitung frekuensi
    freq = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    
    print("\nDistribusi:")
    for val, count in freq.items():
        print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Pie chart
    colors = ['#3498db', '#e74c3c']
    wedges, texts, autotexts = ax1.pie(freq.values, labels=freq.index, 
                                        autopct='%1.1f%%', colors=colors,
                                        startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'})
    ax1.set_title('Distribusi Jenis Kelamin', fontsize=14, fontweight='bold', pad=20)
    
    # Bar chart
    bars = ax2.bar(freq.index, freq.values, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    ax2.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax2.set_xlabel('Jenis Kelamin', fontsize=12, fontweight='bold')
    ax2.set_title('Jumlah Responden per Jenis Kelamin', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='y', alpha=0.3)
    
    # Annotate bars
    for bar, val in zip(bars, freq.values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '01_jenis_kelamin.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_pendidikan(df):
    """Analisis distribusi pendidikan"""
    col = 'Pendidikan terakhir Anda?'
    print("\n" + "-" * 100)
    print(f"2️⃣  PENDIDIKAN TERAKHIR")
    print("-" * 100)
    
    # Hitung frekuensi
    freq = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    
    print("\nDistribusi:")
    for val, count in freq.items():
        print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, ax = plt.subplots(figsize=(14, 7))
    
    bars = ax.barh(freq.index, freq.values, color=sns.color_palette("viridis", len(freq)), 
                   alpha=0.8, edgecolor='black', linewidth=1.5)
    ax.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax.set_ylabel('Tingkat Pendidikan', fontsize=12, fontweight='bold')
    ax.set_title('Distribusi Pendidikan Terakhir Responden', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    
    # Annotate bars
    for bar, val, pct_val in zip(bars, freq.values, pct.values):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,} ({pct_val:.1f}%)', 
                ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '02_pendidikan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_penghasilan(df):
    """Analisis distribusi penghasilan"""
    col = 'Berapa penghasilan per bulan saat ini?'
    print("\n" + "-" * 100)
    print(f"3️⃣  PENGHASILAN PER BULAN")
    print("-" * 100)
    
    # Hitung frekuensi
    freq = df[col].value_counts().sort_index()
    pct = df[col].value_counts(normalize=True).sort_index() * 100
    
    print("\nDistribusi:")
    for val, count in freq.items():
        print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Bar chart vertikal
    bars = ax1.bar(range(len(freq)), freq.values, 
                   color=sns.color_palette("rocket", len(freq)), 
                   alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xticks(range(len(freq)))
    ax1.set_xticklabels(freq.index, rotation=45, ha='right')
    ax1.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax1.set_title('Distribusi Penghasilan Responden', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='y', alpha=0.3)
    
    # Annotate bars
    for bar, val in zip(bars, freq.values):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Pie chart
    colors = sns.color_palette("rocket", len(freq))
    wedges, texts, autotexts = ax2.pie(freq.values, labels=freq.index, 
                                        autopct='%1.1f%%', colors=colors,
                                        startangle=90, textprops={'fontsize': 9})
    ax2.set_title('Proporsi Penghasilan Responden', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '03_penghasilan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_rencana_perjalanan_2026(df):
    """Analisis rencana perjalanan Lebaran 2026"""
    col = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    print("\n" + "-" * 100)
    print(f"4️⃣  RENCANA PERJALANAN LEBARAN 2026")
    print("-" * 100)
    
    # Hitung frekuensi
    freq = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    
    print("\nDistribusi:")
    for val, count in freq.items():
        print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Pie chart
    colors = ['#27ae60', '#e74c3c', '#95a5a6']
    labels_clean = [str(x)[:30] for x in freq.index]
    wedges, texts, autotexts = ax1.pie(freq.values, labels=labels_clean, 
                                        autopct='%1.1f%%', colors=colors,
                                        startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
    ax1.set_title('Rencana Perjalanan Lebaran 2026', fontsize=14, fontweight='bold', pad=20)
    
    # Bar chart horizontal
    bars = ax2.barh(labels_clean, freq.values, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    ax2.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax2.set_title('Jumlah Responden per Kategori', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='x', alpha=0.3)
    
    # Annotate bars
    for bar, val, pct_val in zip(bars, freq.values, pct.values):
        width = bar.get_width()
        ax2.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,} ({pct_val:.1f}%)', 
                ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '04_rencana_perjalanan_2026.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_perjalanan_2025(df):
    """Analisis perjalanan Lebaran 2025 lalu"""
    col = 'Pada masa liburan Lebaran 2025 yang lalu, apakah Anda melakukan perjalanan ke luar kota?'
    print("\n" + "-" * 100)
    print(f"5️⃣  PERJALANAN LEBARAN 2025 LALU")
    print("-" * 100)
    
    # Hitung frekuensi
    freq = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    
    print("\nDistribusi:")
    for val, count in freq.items():
        print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['#3498db', '#e74c3c']
    bars = ax.bar(freq.index, freq.values, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    ax.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax.set_xlabel('Kategori', fontsize=12, fontweight='bold')
    ax.set_title('Perjalanan Lebaran 2025 Lalu', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    
    # Annotate bars
    for bar, val, pct_val in zip(bars, freq.values, pct.values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}\n({pct_val:.1f}%)', 
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '05_perjalanan_2025.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def crosstab_analysis(df):
    """Analisis crosstab antar variabel demografi"""
    print("\n" + "=" * 100)
    print("📊 ANALISIS CROSSTAB")
    print("=" * 100)
    
    col_jk = 'Jenis kelamin:'
    col_rencana = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    
    # Crosstab: Jenis Kelamin vs Rencana Perjalanan 2026
    print("\n1️⃣  JENIS KELAMIN × RENCANA PERJALANAN 2026")
    print("-" * 100)
    
    ct = pd.crosstab(df[col_jk], df[col_rencana], margins=True, margins_name='Total')
    print("\nFrekuensi:")
    print(ct)
    
    ct_pct = pd.crosstab(df[col_jk], df[col_rencana], normalize='index') * 100
    print("\nPersentase (per Jenis Kelamin):")
    print(ct_pct.round(2))
    
    # Visualisasi stacked bar
    fig, ax = plt.subplots(figsize=(12, 6))
    ct_pct.plot(kind='bar', stacked=False, ax=ax, 
                color=['#27ae60', '#e74c3c', '#95a5a6'],
                alpha=0.8, edgecolor='black', linewidth=1.5)
    ax.set_ylabel('Persentase (%)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Jenis Kelamin', fontsize=12, fontweight='bold')
    ax.set_title('Rencana Perjalanan 2026 Berdasarkan Jenis Kelamin', fontsize=14, fontweight='bold', pad=20)
    ax.legend(title='Rencana Perjalanan', bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=0)
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '06_crosstab_jk_rencana.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    # Crosstab: Pendidikan vs Rencana Perjalanan
    col_pend = 'Pendidikan terakhir Anda?'
    print("\n2️⃣  PENDIDIKAN × RENCANA PERJALANAN 2026")
    print("-" * 100)
    
    ct2 = pd.crosstab(df[col_pend], df[col_rencana], margins=True, margins_name='Total')
    print("\nFrekuensi:")
    print(ct2)
    
    ct2_pct = pd.crosstab(df[col_pend], df[col_rencana], normalize='index') * 100
    print("\nPersentase (per Pendidikan):")
    print(ct2_pct.round(2))
    
    # Visualisasi heatmap
    fig, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(ct2_pct, annot=True, fmt='.1f', cmap='YlOrRd', 
                cbar_kws={'label': 'Persentase (%)'},
                linewidths=1, linecolor='white', ax=ax)
    ax.set_title('Heatmap: Pendidikan × Rencana Perjalanan 2026', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Rencana Perjalanan', fontsize=12, fontweight='bold')
    ax.set_ylabel('Pendidikan Terakhir', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '07_crosstab_pendidikan_rencana.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    # Crosstab: Penghasilan vs Rencana Perjalanan
    col_pgh = 'Berapa penghasilan per bulan saat ini?'
    print("\n3️⃣  PENGHASILAN × RENCANA PERJALANAN 2026")
    print("-" * 100)
    
    ct3 = pd.crosstab(df[col_pgh], df[col_rencana], margins=True, margins_name='Total')
    print("\nFrekuensi:")
    print(ct3)
    
    ct3_pct = pd.crosstab(df[col_pgh], df[col_rencana], normalize='index') * 100
    print("\nPersentase (per Penghasilan):")
    print(ct3_pct.round(2))
    
    # Visualisasi grouped bar
    fig, ax = plt.subplots(figsize=(14, 7))
    ct3_pct.plot(kind='bar', ax=ax, 
                 color=['#27ae60', '#e74c3c', '#95a5a6'],
                 alpha=0.8, edgecolor='black', linewidth=1.5)
    ax.set_ylabel('Persentase (%)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Penghasilan per Bulan', fontsize=12, fontweight='bold')
    ax.set_title('Rencana Perjalanan 2026 Berdasarkan Penghasilan', fontsize=14, fontweight='bold', pad=20)
    ax.legend(title='Rencana Perjalanan', bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '08_crosstab_penghasilan_rencana.png', dpi=150, bbox_inches='tight')
    plt.close()


def generate_summary_report(df, completeness_df, stats_dict):
    """Generate comprehensive text report"""
    print("\n" + "=" * 100)
    print("📝 MEMBUAT LAPORAN")
    print("=" * 100)
    
    report_path = OUTPUT_FOLDER / f"LAPORAN_EDA_DEMOGRAFI_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write("LAPORAN EXPLORATORY DATA ANALYSIS - DEMOGRAFI RESPONDEN\n")
        f.write("=" * 100 + "\n")
        f.write(f"Waktu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Dataset: {DATA_PATH.name}\n")
        f.write(f"Total Responden: {len(df):,}\n")
        f.write("=" * 100 + "\n\n")
        
        # Kelengkapan Data
        f.write("📊 KELENGKAPAN DATA\n")
        f.write("=" * 100 + "\n\n")
        for _, row in completeness_df.iterrows():
            f.write(f"{row['Kolom']}\n")
            f.write(f"  Terisi: {row['Terisi']:,} ({row['Pct_Terisi']:.2f}%)\n")
            f.write(f"  Missing: {row['Missing']:,} ({100-row['Pct_Terisi']:.2f}%)\n\n")
        
        # Statistik per variabel
        f.write("\n" + "=" * 100 + "\n")
        f.write("📈 STATISTIK DESKRIPTIF\n")
        f.write("=" * 100 + "\n\n")
        
        for key, (freq, pct) in stats_dict.items():
            f.write(f"{key}\n")
            f.write("-" * 100 + "\n")
            for val, count in freq.items():
                f.write(f"  {val}: {count:,} ({pct[val]:.2f}%)\n")
            f.write("\n")
        
        # Insights
        f.write("\n" + "=" * 100 + "\n")
        f.write("💡 KEY INSIGHTS\n")
        f.write("=" * 100 + "\n\n")
        
        # Insight 1: Gender distribution
        jk_freq = stats_dict['JENIS KELAMIN'][0]
        f.write(f"1. JENIS KELAMIN\n")
        if len(jk_freq) >= 2:
            majority = jk_freq.idxmax()
            pct_majority = (jk_freq.max() / jk_freq.sum()) * 100
            f.write(f"   - Mayoritas responden adalah {majority} ({pct_majority:.1f}%)\n")
        f.write("\n")
        
        # Insight 2: Rencana perjalanan
        rencana_freq = stats_dict['RENCANA PERJALANAN 2026'][0]
        f.write(f"2. RENCANA PERJALANAN LEBARAN 2026\n")
        for val, count in rencana_freq.items():
            pct_val = (count / rencana_freq.sum()) * 100
            f.write(f"   - {val}: {count:,} ({pct_val:.1f}%)\n")
        f.write("\n")
        
        # Insight 3: Pendidikan dominan
        pend_freq = stats_dict['PENDIDIKAN'][0]
        top3_pend = pend_freq.nlargest(3)
        f.write(f"3. PENDIDIKAN TERAKHIR (Top 3)\n")
        for val, count in top3_pend.items():
            pct_val = (count / pend_freq.sum()) * 100
            f.write(f"   - {val}: {count:,} ({pct_val:.1f}%)\n")
        f.write("\n")
        
        f.write("\n" + "=" * 100 + "\n")
        f.write("📁 VISUALISASI\n")
        f.write("=" * 100 + "\n\n")
        f.write(f"Semua visualisasi tersimpan di: {VIZ_FOLDER}\n")
        f.write(f"Total: 8 file PNG\n\n")
        
        f.write("=" * 100 + "\n")
        f.write("LAPORAN SELESAI\n")
        f.write("=" * 100 + "\n")
    
    print(f"\n✅ Laporan tersimpan: {report_path.name}")
    return report_path


def main():
    """Main execution"""
    start_time = datetime.now()
    
    # Load data
    df = load_data()
    
    # Analyze completeness
    completeness_df = analyze_column_completeness(df)
    
    # Analyze each variable
    print("\n" + "=" * 100)
    print("📊 ANALISIS PER VARIABEL")
    print("=" * 100)
    
    stats_dict = {}
    
    stats_dict['JENIS KELAMIN'] = analyze_jenis_kelamin(df)
    stats_dict['PENDIDIKAN'] = analyze_pendidikan(df)
    stats_dict['PENGHASILAN'] = analyze_penghasilan(df)
    stats_dict['RENCANA PERJALANAN 2026'] = analyze_rencana_perjalanan_2026(df)
    stats_dict['PERJALANAN 2025'] = analyze_perjalanan_2025(df)
    
    # Crosstab analysis
    crosstab_analysis(df)
    
    # Generate report
    report_path = generate_summary_report(df, completeness_df, stats_dict)
    
    # Summary
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print("\n" + "=" * 100)
    print("✅ ANALISIS SELESAI")
    print("=" * 100)
    print(f"\n⏱️  Waktu eksekusi: {duration:.2f} detik")
    print(f"\n📁 Output folder: {OUTPUT_FOLDER}")
    print(f"   - Laporan: {report_path.name}")
    print(f"   - Visualisasi: {VIZ_FOLDER.relative_to(OUTPUT_FOLDER)}")
    print(f"   - Total visualisasi: 8 file PNG")
    print("\n" + "=" * 100)


if __name__ == "__main__":
    main()
