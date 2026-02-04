"""
EXPLORATORY DATA ANALYSIS - PERILAKU PERJALANAN
===============================================

Menganalisis subset responden yang BERENCANA melakukan perjalanan Lebaran 2026
untuk memahami:
1. Pilihan transportasi utama
2. Rute asal-tujuan
3. Waktu keberangkatan & kepulangan  
4. Biaya perjalanan
5. Durasi dan jumlah pemudik

Output:
- Profil pemudik 2026
- Analisis moda transportasi
- Pola waktu perjalanan
- Estimasi biaya
- Visualisasi lengkap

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
VIZ_FOLDER = OUTPUT_FOLDER / "Visualizations" / "Perjalanan"
VIZ_FOLDER.mkdir(parents=True, exist_ok=True)

# Kolom yang relevan untuk analisis perjalanan
KOLOM_FILTER = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
FILTER_VALUE = 'Ya'

KOLOM_ANALISIS = {
    'transportasi': 'Berdasarkan pertimbangan tersebut, transportasi utama apa yang akan Anda gunakan untuk perjalanan ke luar kota pada masa Lebaran?',
    'asal': 'Daerah tempat tinggal/domisili Anda saat ini?',
    'tujuan': 'Daerah tujuan perjalanan Anda?',
    'waktu_berangkat': 'Bila Anda melakukan perjalanan ke luar kota, kapan Anda merencanakan pergi?',
    'jam_berangkat': 'Bila Anda melakukan perjalanan, pukul berapa akan berangkat?',
    'waktu_pulang': 'Bila Anda memilih melakukan perjalanan pada masa lebaran, kapan Anda merencanakan pulang/kembali? ',
    'jam_pulang': 'Pada pukul berapa Anda akan pulang/kembali?',
    'durasi': 'Berapa lama biasanya Anda berada di kota/kab lokasi tujuan pada saat Lebaran 2026?',
    'jumlah_pemudik': 'Berapa jumlah orang yang melakukan perjalanan ke luar kota termasuk Anda?',
    'biaya_transport': 'Perkiraan biaya transportasi pulang dan pergi (Biaya BBM dan tol) :',
    'biaya_total': 'Perkiraan total dana yang akan dihabiskan untuk liburan lebaran di luar kota? (di luar biaya transportasi)',
    'pertimbangan': 'Apa pertimbangan utama Anda dalam memilih transportasi utama yang akan digunakan untuk perjalanan lebaran?',
    'alasan': 'Alasan melakukan perjalanan ke luar kota pada masa Lebaran Tahun 2026? '
}


def load_and_filter_data():
    """Load data dan filter hanya yang berencana perjalanan"""
    print("=" * 100)
    print("EXPLORATORY DATA ANALYSIS - PERILAKU PERJALANAN")
    print("=" * 100)
    print(f"\n⏳ Memuat data dari: {DATA_PATH.name}")
    
    df = pd.read_excel(DATA_PATH)
    total_responden = len(df)
    print(f"✅ Data dimuat: {total_responden:,} responden")
    
    # Filter hanya yang berencana perjalanan
    print(f"\n🔍 Memfilter responden yang berencana perjalanan...")
    
    # Debugging: cek unique values
    print(f"\n   Unique values kolom rencana perjalanan:")
    unique_vals = df[KOLOM_FILTER].value_counts()
    for val, count in unique_vals.items():
        print(f"   - '{val}': {count:,}")
    
    # Filter dengan case insensitive dan strip whitespace
    df_pemudik = df[df[KOLOM_FILTER].str.strip() == 'a. Ya'].copy()
    jumlah_pemudik = len(df_pemudik)
    pct_pemudik = (jumlah_pemudik / total_responden) * 100
    
    print(f"\n✅ Responden pemudik: {jumlah_pemudik:,} ({pct_pemudik:.2f}%)")
    print(f"   Responden non-pemudik: {total_responden - jumlah_pemudik:,} ({100-pct_pemudik:.2f}%)")
    
    return df, df_pemudik


def analyze_transportasi(df_pemudik):
    """Analisis pilihan transportasi utama"""
    col = KOLOM_ANALISIS['transportasi']
    print("\n" + "=" * 100)
    print("🚗 ANALISIS MODA TRANSPORTASI")
    print("=" * 100)
    
    # Hitung frekuensi
    freq = df_pemudik[col].value_counts()
    pct = df_pemudik[col].value_counts(normalize=True) * 100
    
    print("\nDistribusi Transportasi Utama:")
    for val, count in freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Pie chart
    colors = sns.color_palette("Set2", len(freq))
    wedges, texts, autotexts = ax1.pie(freq.values, labels=freq.index, 
                                        autopct='%1.1f%%', colors=colors,
                                        startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
    ax1.set_title('Proporsi Moda Transportasi Utama', fontsize=14, fontweight='bold', pad=20)
    
    # Bar chart horizontal
    bars = ax2.barh(freq.index, freq.values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax2.set_title('Jumlah Pemudik per Moda Transportasi', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='x', alpha=0.3)
    
    # Annotate bars
    for bar, val, pct_val in zip(bars, freq.values, pct.values):
        width = bar.get_width()
        ax2.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,} ({pct_val:.1f}%)', 
                ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '01_moda_transportasi.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_rute(df_pemudik):
    """Analisis rute asal-tujuan"""
    col_asal = KOLOM_ANALISIS['asal']
    col_tujuan = KOLOM_ANALISIS['tujuan']
    
    print("\n" + "=" * 100)
    print("🗺️  ANALISIS RUTE PERJALANAN")
    print("=" * 100)
    
    # Top 10 asal
    asal_freq = df_pemudik[col_asal].value_counts().head(10)
    print("\nTop 10 Daerah Asal:")
    for i, (val, count) in enumerate(asal_freq.items(), 1):
        pct = (count / len(df_pemudik)) * 100
        print(f"  {i}. {val}: {count:,} ({pct:.2f}%)")
    
    # Top 10 tujuan
    tujuan_freq = df_pemudik[col_tujuan].value_counts().head(10)
    print("\nTop 10 Daerah Tujuan:")
    for i, (val, count) in enumerate(tujuan_freq.items(), 1):
        pct = (count / len(df_pemudik)) * 100
        print(f"  {i}. {val}: {count:,} ({pct:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 12))
    
    # Top 10 asal
    bars1 = ax1.barh(asal_freq.index, asal_freq.values, 
                     color=sns.color_palette("viridis", 10), 
                     alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xlabel('Jumlah Pemudik', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Daerah Asal', fontsize=12, fontweight='bold')
    ax1.set_title('Top 10 Daerah Asal Pemudik', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars1, asal_freq.values):
        width = bar.get_width()
        ax1.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    # Top 10 tujuan
    bars2 = ax2.barh(tujuan_freq.index, tujuan_freq.values, 
                     color=sns.color_palette("rocket", 10), 
                     alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xlabel('Jumlah Pemudik', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Daerah Tujuan', fontsize=12, fontweight='bold')
    ax2.set_title('Top 10 Daerah Tujuan Pemudik', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars2, tujuan_freq.values):
        width = bar.get_width()
        ax2.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '02_rute_asal_tujuan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return asal_freq, tujuan_freq


def analyze_waktu_perjalanan(df_pemudik):
    """Analisis pola waktu keberangkatan & kepulangan"""
    col_berangkat = KOLOM_ANALISIS['waktu_berangkat']
    col_pulang = KOLOM_ANALISIS['waktu_pulang']
    
    print("\n" + "=" * 100)
    print("📅 ANALISIS WAKTU PERJALANAN")
    print("=" * 100)
    
    # Waktu berangkat
    berangkat_freq = df_pemudik[col_berangkat].value_counts()
    print("\nDistribusi Waktu Keberangkatan:")
    for val, count in berangkat_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Waktu pulang
    pulang_freq = df_pemudik[col_pulang].value_counts()
    print("\nDistribusi Waktu Kepulangan:")
    for val, count in pulang_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Keberangkatan
    colors1 = sns.color_palette("Blues_r", len(berangkat_freq))
    bars1 = ax1.bar(range(len(berangkat_freq)), berangkat_freq.values, 
                    color=colors1, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xticks(range(len(berangkat_freq)))
    ax1.set_xticklabels(berangkat_freq.index, rotation=45, ha='right')
    ax1.set_ylabel('Jumlah Pemudik', fontsize=12, fontweight='bold')
    ax1.set_title('Distribusi Waktu Keberangkatan', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars1, berangkat_freq.values):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Kepulangan
    colors2 = sns.color_palette("Oranges_r", len(pulang_freq))
    bars2 = ax2.bar(range(len(pulang_freq)), pulang_freq.values, 
                    color=colors2, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xticks(range(len(pulang_freq)))
    ax2.set_xticklabels(pulang_freq.index, rotation=45, ha='right')
    ax2.set_ylabel('Jumlah Pemudik', fontsize=12, fontweight='bold')
    ax2.set_title('Distribusi Waktu Kepulangan', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars2, pulang_freq.values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '03_waktu_perjalanan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return berangkat_freq, pulang_freq


def analyze_durasi_jumlah(df_pemudik):
    """Analisis durasi menginap & jumlah pemudik"""
    col_durasi = KOLOM_ANALISIS['durasi']
    col_jumlah = KOLOM_ANALISIS['jumlah_pemudik']
    
    print("\n" + "=" * 100)
    print("⏱️  ANALISIS DURASI & JUMLAH PEMUDIK")
    print("=" * 100)
    
    # Durasi
    durasi_freq = df_pemudik[col_durasi].value_counts()
    print("\nDistribusi Durasi Menginap:")
    for val, count in durasi_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Jumlah pemudik per grup
    jumlah_freq = df_pemudik[col_jumlah].value_counts().sort_index()
    print("\nDistribusi Jumlah Pemudik per Grup:")
    for val, count in jumlah_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val} orang: {count:,} grup ({pct:.2f}%)")
    
    # Statistik jumlah pemudik
    if col_jumlah in df_pemudik.columns:
        jumlah_clean = pd.to_numeric(df_pemudik[col_jumlah], errors='coerce').dropna()
        if len(jumlah_clean) > 0:
            print(f"\nStatistik Jumlah Pemudik per Grup:")
            print(f"  Mean: {jumlah_clean.mean():.2f} orang")
            print(f"  Median: {jumlah_clean.median():.0f} orang")
            print(f"  Mode: {jumlah_clean.mode().values[0]:.0f} orang")
            print(f"  Min: {jumlah_clean.min():.0f} orang")
            print(f"  Max: {jumlah_clean.max():.0f} orang")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Durasi
    colors1 = sns.color_palette("Set3", len(durasi_freq))
    bars1 = ax1.barh(durasi_freq.index, durasi_freq.values, 
                     color=colors1, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax1.set_title('Distribusi Durasi Menginap', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars1, durasi_freq.values):
        width = bar.get_width()
        ax1.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    # Jumlah pemudik
    colors2 = sns.color_palette("coolwarm", len(jumlah_freq))
    bars2 = ax2.bar(range(len(jumlah_freq)), jumlah_freq.values, 
                    color=colors2, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xticks(range(len(jumlah_freq)))
    ax2.set_xticklabels(jumlah_freq.index, rotation=0)
    ax2.set_xlabel('Jumlah Orang per Grup', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Jumlah Grup', fontsize=12, fontweight='bold')
    ax2.set_title('Distribusi Jumlah Pemudik per Grup', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars2, jumlah_freq.values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '04_durasi_jumlah.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return durasi_freq, jumlah_freq


def analyze_biaya(df_pemudik):
    """Analisis estimasi biaya transportasi & total"""
    col_transport = KOLOM_ANALISIS['biaya_transport']
    col_total = KOLOM_ANALISIS['biaya_total']
    
    print("\n" + "=" * 100)
    print("💰 ANALISIS BIAYA PERJALANAN")
    print("=" * 100)
    
    # Biaya transportasi
    transport_freq = df_pemudik[col_transport].value_counts()
    print("\nDistribusi Biaya Transportasi:")
    for val, count in transport_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Biaya total
    total_freq = df_pemudik[col_total].value_counts()
    print("\nDistribusi Biaya Total (di luar transportasi):")
    for val, count in total_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 12))
    
    # Biaya transportasi
    colors1 = sns.color_palette("Greens_r", len(transport_freq))
    bars1 = ax1.bar(range(len(transport_freq)), transport_freq.values, 
                    color=colors1, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xticks(range(len(transport_freq)))
    ax1.set_xticklabels(transport_freq.index, rotation=45, ha='right')
    ax1.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax1.set_title('Distribusi Biaya Transportasi (BBM + Tol)', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars1, transport_freq.values):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Biaya total
    colors2 = sns.color_palette("YlOrBr_r", len(total_freq))
    bars2 = ax2.bar(range(len(total_freq)), total_freq.values, 
                    color=colors2, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xticks(range(len(total_freq)))
    ax2.set_xticklabels(total_freq.index, rotation=45, ha='right')
    ax2.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax2.set_title('Distribusi Biaya Total Liburan (di luar transportasi)', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars2, total_freq.values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '05_biaya_perjalanan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return transport_freq, total_freq


def analyze_alasan_pertimbangan(df_pemudik):
    """Analisis alasan & pertimbangan pemudik"""
    col_alasan = KOLOM_ANALISIS['alasan']
    col_pertimbangan = KOLOM_ANALISIS['pertimbangan']
    
    print("\n" + "=" * 100)
    print("💭 ANALISIS ALASAN & PERTIMBANGAN")
    print("=" * 100)
    
    # Alasan
    alasan_freq = df_pemudik[col_alasan].value_counts()
    print("\nAlasan Melakukan Perjalanan:")
    for val, count in alasan_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Pertimbangan
    pertimbangan_freq = df_pemudik[col_pertimbangan].value_counts()
    print("\nPertimbangan Memilih Transportasi:")
    for val, count in pertimbangan_freq.items():
        if pd.notna(val):
            pct = (count / len(df_pemudik)) * 100
            print(f"  {val}: {count:,} ({pct:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 12))
    
    # Alasan
    colors1 = sns.color_palette("Pastel1", len(alasan_freq))
    bars1 = ax1.barh(alasan_freq.index, alasan_freq.values, 
                     color=colors1, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax1.set_title('Alasan Melakukan Perjalanan Lebaran', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars1, alasan_freq.values):
        width = bar.get_width()
        ax1.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    # Pertimbangan
    colors2 = sns.color_palette("Set2", len(pertimbangan_freq))
    bars2 = ax2.barh(pertimbangan_freq.index, pertimbangan_freq.values, 
                     color=colors2, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax2.set_title('Pertimbangan Memilih Transportasi Utama', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars2, pertimbangan_freq.values):
        width = bar.get_width()
        ax2.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '06_alasan_pertimbangan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return alasan_freq, pertimbangan_freq


def generate_report(df_pemudik, stats):
    """Generate comprehensive report"""
    print("\n" + "=" * 100)
    print("📝 MEMBUAT LAPORAN")
    print("=" * 100)
    
    report_path = OUTPUT_FOLDER / f"LAPORAN_EDA_PERJALANAN_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write("LAPORAN EXPLORATORY DATA ANALYSIS - PERILAKU PERJALANAN\n")
        f.write("=" * 100 + "\n")
        f.write(f"Waktu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Pemudik: {len(df_pemudik):,}\n")
        f.write("=" * 100 + "\n\n")
        
        # Moda transportasi
        f.write("🚗 MODA TRANSPORTASI\n")
        f.write("-" * 100 + "\n")
        for val, count in stats['transportasi'][0].items():
            pct = stats['transportasi'][1][val]
            f.write(f"  {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\n")
        
        # Rute populer
        f.write("🗺️  RUTE POPULER\n")
        f.write("-" * 100 + "\n")
        f.write("Top 5 Asal:\n")
        for i, (val, count) in enumerate(stats['asal'].head(5).items(), 1):
            pct = (count / len(df_pemudik)) * 100
            f.write(f"  {i}. {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\nTop 5 Tujuan:\n")
        for i, (val, count) in enumerate(stats['tujuan'].head(5).items(), 1):
            pct = (count / len(df_pemudik)) * 100
            f.write(f"  {i}. {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\n")
        
        # Insights
        f.write("💡 KEY INSIGHTS\n")
        f.write("=" * 100 + "\n")
        
        # Transportasi dominan
        trans_top = stats['transportasi'][0].idxmax()
        trans_pct = stats['transportasi'][1].max()
        f.write(f"1. Moda transportasi dominan: {trans_top} ({trans_pct:.1f}%)\n\n")
        
        # Waktu peak
        berangkat_top = stats['berangkat'].idxmax()
        pulang_top = stats['pulang'].idxmax()
        f.write(f"2. Waktu keberangkatan tersibuk: {berangkat_top}\n")
        f.write(f"   Waktu kepulangan tersibuk: {pulang_top}\n\n")
        
        f.write("\n" + "=" * 100 + "\n")
        f.write(f"Visualisasi tersimpan di: {VIZ_FOLDER}\n")
        f.write("=" * 100 + "\n")
    
    print(f"✅ Laporan tersimpan: {report_path.name}")
    return report_path


def main():
    """Main execution"""
    start_time = datetime.now()
    
    # Load and filter
    df, df_pemudik = load_and_filter_data()
    
    if len(df_pemudik) == 0:
        print("\n⚠️  Tidak ada data pemudik untuk dianalisis!")
        return
    
    # Analyze
    stats = {}
    stats['transportasi'] = analyze_transportasi(df_pemudik)
    stats['asal'], stats['tujuan'] = analyze_rute(df_pemudik)
    stats['berangkat'], stats['pulang'] = analyze_waktu_perjalanan(df_pemudik)
    stats['durasi'], stats['jumlah'] = analyze_durasi_jumlah(df_pemudik)
    stats['biaya_transport'], stats['biaya_total'] = analyze_biaya(df_pemudik)
    stats['alasan'], stats['pertimbangan'] = analyze_alasan_pertimbangan(df_pemudik)
    
    # Report
    report_path = generate_report(df_pemudik, stats)
    
    # Summary
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print("\n" + "=" * 100)
    print("✅ ANALISIS SELESAI")
    print("=" * 100)
    print(f"\n⏱️  Waktu eksekusi: {duration:.2f} detik")
    print(f"\n📁 Output:")
    print(f"   - Laporan: {report_path.name}")
    print(f"   - Visualisasi: 6 file PNG di {VIZ_FOLDER.relative_to(OUTPUT_FOLDER)}")
    print("\n" + "=" * 100)


if __name__ == "__main__":
    main()
