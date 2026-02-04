"""
EXPLORATORY DATA ANALYSIS - PREFERENSI KEBIJAKAN PEMERINTAH
===========================================================

Menganalisis respon masyarakat terhadap kebijakan pemerintah terkait:
1. Work From Anywhere (WFA) sebelum & sesudah Lebaran
2. Discount tarif tol
3. Rekayasa lalu lintas (contraflow, one way)
4. Cuti bersama Lebaran
5. Rekomendasi kebijakan tambahan

Output:
- Tingkat dukungan terhadap kebijakan
- Dampak kebijakan pada keputusan perjalanan
- Saran dari masyarakat
- Visualisasi preferensi

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
from datetime import datetime
from collections import Counter
import re

warnings.filterwarnings('ignore')

# Konfigurasi
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Path
DATA_PATH = Path(r"D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\Playbooks\Output\hasil survey  31 januari 2026_cleaned.xlsx")
OUTPUT_FOLDER = Path(__file__).parent / "Output"
VIZ_FOLDER = OUTPUT_FOLDER / "Visualizations" / "Kebijakan"
VIZ_FOLDER.mkdir(parents=True, exist_ok=True)

# Kolom kebijakan
KOLOM_KEBIJAKAN = {
    'wfa_sebelum': 'Berdasarkan kalender dan cuti bersama 2026, lebaran akan jatuh pada hari Sabtu 21 Maret, Jumat 20 Maret merupakan Cuti Bersama, selain itu terdapat tanggal libur hari Kamis 19 Maret Hari Raya Nyepi dan Rabu tanggal 18 Maret merupakan Cuti Bersama Hari Raya Nyepi. Apabila akan diberlakukan cuti bersama atau WFA tanggal berapa pilihan anda ?',
    'wfa_sebelum_response': 'Apabila diberlakukan WFA sebelum lebaran pada hari dan tanggal pilihan Anda tersebut, apakah Anda akan mengubah hari keberangkatan?',
    'wfa_sesudah': 'Setelah lebaran, hari senin tanggal 23 Maret dan hari selasa tanggal 24 Maret merupakan hari cuti bersama. Apabila akan diberlakukan WFA atau cuti bersama setelah lebaran tanggal berapa pilihan anda?',
    'wfa_sesudah_response': 'Apabila diberlakukan WFA setelah lebaran pada hari dan tanggal pilihan Anda tersebut, apakah Anda akan mengubah hari kepulangan?',
    'discount_tol': 'Apabila diberlakukan discount tarif tol apakah anda akan mengubah waktu jadwal perjalanan?',
    'rekayasa_lalin': 'Apabila diberlakukan rekayasa lalu lintas (seperti contra flow,  one way dan sebagainya) apakah anda akan mengubah waktu jadwal perjalanan?',
    'kebijakan_pengendalian': 'Apabila ada kebijakan pemerintah untuk mengendalikan pergerakan masyarakat, agar tidak terjadi kepadatan transportasi, mana yang Anda pilih ?',
    'batal_perjalanan': 'Hal apa yang paling memengaruhi Anda membatalkan perjalanan pada saat libur Lebaran 2026?',
    'saran': 'Apa Saran Anda untuk pemerintah dalam penyelenggaraan angkutan Lebaran 2026 ini?'
}


def load_data():
    """Load cleaned dataset"""
    print("=" * 100)
    print("EXPLORATORY DATA ANALYSIS - PREFERENSI KEBIJAKAN PEMERINTAH")
    print("=" * 100)
    print(f"\n⏳ Memuat data dari: {DATA_PATH.name}")
    
    df = pd.read_excel(DATA_PATH)
    print(f"✅ Data dimuat: {df.shape[0]:,} baris × {df.shape[1]} kolom")
    
    return df


def analyze_wfa(df):
    """Analisis respons terhadap kebijakan WFA"""
    print("\n" + "=" * 100)
    print("🏠 ANALISIS WORK FROM ANYWHERE (WFA)")
    print("=" * 100)
    
    col_sebelum = KOLOM_KEBIJAKAN['wfa_sebelum_response']
    col_sesudah = KOLOM_KEBIJAKAN['wfa_sesudah_response']
    
    # WFA Sebelum Lebaran
    print("\n1️⃣  WFA SEBELUM LEBARAN")
    print("-" * 100)
    wfa_sebelum_freq = df[col_sebelum].value_counts()
    wfa_sebelum_pct = df[col_sebelum].value_counts(normalize=True) * 100
    
    print("Respon:")
    for val, count in wfa_sebelum_freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({wfa_sebelum_pct[val]:.2f}%)")
    
    # WFA Sesudah Lebaran
    print("\n2️⃣  WFA SESUDAH LEBARAN")
    print("-" * 100)
    wfa_sesudah_freq = df[col_sesudah].value_counts()
    wfa_sesudah_pct = df[col_sesudah].value_counts(normalize=True) * 100
    
    print("Respon:")
    for val, count in wfa_sesudah_freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({wfa_sesudah_pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # WFA Sebelum
    colors1 = ['#27ae60', '#e74c3c', '#95a5a6']
    bars1 = ax1.bar(range(len(wfa_sebelum_freq)), wfa_sebelum_freq.values,
                    color=colors1, alpha=0.8, edgecolor='black', linewidth=2)
    ax1.set_xticks(range(len(wfa_sebelum_freq)))
    ax1.set_xticklabels(wfa_sebelum_freq.index, rotation=0, ha='center')
    ax1.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax1.set_title('Respons WFA Sebelum Lebaran\n(Berangkat Lebih Awal?)', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='y', alpha=0.3)
    
    for bar, val, pct in zip(bars1, wfa_sebelum_freq.values, wfa_sebelum_pct.values):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}\n({pct:.1f}%)', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # WFA Sesudah
    colors2 = ['#3498db', '#e67e22', '#95a5a6']
    bars2 = ax2.bar(range(len(wfa_sesudah_freq)), wfa_sesudah_freq.values,
                    color=colors2, alpha=0.8, edgecolor='black', linewidth=2)
    ax2.set_xticks(range(len(wfa_sesudah_freq)))
    ax2.set_xticklabels(wfa_sesudah_freq.index, rotation=0, ha='center')
    ax2.set_ylabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax2.set_title('Respons WFA Sesudah Lebaran\n(Pulang Lebih Lama?)', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, val, pct in zip(bars2, wfa_sesudah_freq.values, wfa_sesudah_pct.values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(val):,}\n({pct:.1f}%)', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '01_wfa_policy.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return wfa_sebelum_freq, wfa_sesudah_freq


def analyze_discount_rekayasa(df):
    """Analisis respons terhadap discount tol & rekayasa lalu lintas"""
    print("\n" + "=" * 100)
    print("🚗 ANALISIS DISCOUNT TOL & REKAYASA LALU LINTAS")
    print("=" * 100)
    
    col_discount = KOLOM_KEBIJAKAN['discount_tol']
    col_rekayasa = KOLOM_KEBIJAKAN['rekayasa_lalin']
    
    # Discount Tol
    print("\n1️⃣  DISCOUNT TARIF TOL")
    print("-" * 100)
    discount_freq = df[col_discount].value_counts()
    discount_pct = df[col_discount].value_counts(normalize=True) * 100
    
    print("Respon (Ubah jadwal perjalanan?):")
    for val, count in discount_freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({discount_pct[val]:.2f}%)")
    
    # Rekayasa Lalu Lintas
    print("\n2️⃣  REKAYASA LALU LINTAS")
    print("-" * 100)
    rekayasa_freq = df[col_rekayasa].value_counts()
    rekayasa_pct = df[col_rekayasa].value_counts(normalize=True) * 100
    
    print("Respon (Ubah jadwal perjalanan?):")
    for val, count in rekayasa_freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({rekayasa_pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Discount Tol
    colors1 = sns.color_palette("Set2", len(discount_freq))
    wedges1, texts1, autotexts1 = ax1.pie(discount_freq.values, labels=discount_freq.index,
                                           autopct='%1.1f%%', colors=colors1,
                                           startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
    ax1.set_title('Respons Terhadap Discount Tarif Tol\n(Apakah akan mengubah jadwal perjalanan?)', 
                  fontsize=14, fontweight='bold', pad=20)
    
    # Rekayasa Lalu Lintas
    colors2 = sns.color_palette("Pastel1", len(rekayasa_freq))
    wedges2, texts2, autotexts2 = ax2.pie(rekayasa_freq.values, labels=rekayasa_freq.index,
                                           autopct='%1.1f%%', colors=colors2,
                                           startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
    ax2.set_title('Respons Terhadap Rekayasa Lalu Lintas (Contraflow/One Way)\n(Apakah akan mengubah jadwal perjalanan?)', 
                  fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '02_discount_rekayasa.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return discount_freq, rekayasa_freq


def analyze_kebijakan_harapan(df):
    """Analisis kebijakan pemerintah yang paling diharapkan"""
    col = KOLOM_KEBIJAKAN['kebijakan_pengendalian']
    
    print("\n" + "=" * 100)
    print("🏛️  KEBIJAKAN YANG PALING DIHARAPKAN")
    print("=" * 100)
    
    freq = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    
    print("\nKebijakan yang Diharapkan:")
    for val, count in freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, ax = plt.subplots(figsize=(14, 8))
    
    colors = sns.color_palette("viridis", len(freq))
    bars = ax.barh(freq.index, freq.values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax.set_title('Kebijakan Pemerintah yang Paling Diharapkan\nuntuk Kelancaran Lalu Lintas Lebaran', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    
    for bar, val, pct_val in zip(bars, freq.values, pct.values):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,} ({pct_val:.1f}%)', 
                ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '03_kebijakan_harapan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_faktor_pembatalan(df):
    """Analisis faktor yang mempengaruhi pembatalan perjalanan"""
    col = KOLOM_KEBIJAKAN['batal_perjalanan']
    
    print("\n" + "=" * 100)
    print("❌ FAKTOR PEMBATALAN PERJALANAN")
    print("=" * 100)
    
    freq = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    
    print("\nFaktor yang Mempengaruhi Pembatalan:")
    for val, count in freq.items():
        if pd.notna(val):
            print(f"  {val}: {count:,} ({pct[val]:.2f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Bar chart
    colors = sns.color_palette("rocket", len(freq))
    bars = ax1.barh(freq.index, freq.values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_xlabel('Jumlah Responden', fontsize=12, fontweight='bold')
    ax1.set_title('Faktor Pembatalan Perjalanan Lebaran', fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars, freq.values):
        width = bar.get_width()
        ax1.text(width, bar.get_y() + bar.get_height()/2.,
                f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    # Pie chart
    wedges, texts, autotexts = ax2.pie(freq.values, labels=freq.index,
                                        autopct='%1.1f%%', colors=colors,
                                        startangle=90, textprops={'fontsize': 9, 'fontweight': 'bold'})
    ax2.set_title('Proporsi Faktor Pembatalan', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '04_faktor_pembatalan.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return freq, pct


def analyze_saran(df):
    """Analisis saran untuk pemerintah"""
    col = KOLOM_KEBIJAKAN['saran']
    
    print("\n" + "=" * 100)
    print("💬 SARAN UNTUK PEMERINTAH")
    print("=" * 100)
    
    # Hitung yang memberikan saran
    total = len(df)
    ada_saran = df[col].notna().sum()
    tidak_saran = total - ada_saran
    pct_saran = (ada_saran / total) * 100
    
    print(f"\nResponden yang memberikan saran: {ada_saran:,} ({pct_saran:.2f}%)")
    print(f"Responden yang tidak memberikan saran: {tidak_saran:,} ({100-pct_saran:.2f}%)")
    
    # Extract kata kunci umum dari saran (simple word frequency)
    saran_text = df[col].dropna().astype(str).str.lower()
    
    # Kata kunci yang dicari (domain specific)
    keywords = {
        'transportasi': ['transportasi', 'angkutan', 'bus', 'kereta', 'pesawat'],
        'tiket': ['tiket', 'harga', 'tarif', 'murah'],
        'jalan': ['jalan', 'tol', 'macet', 'kemacetan', 'lancar'],
        'pelayanan': ['pelayanan', 'service', 'layanan', 'fasilitas'],
        'jadwal': ['jadwal', 'waktu', 'schedule'],
        'diskon': ['diskon', 'discount', 'potongan', 'gratis'],
        'keamanan': ['aman', 'keamanan', 'safety', 'nyaman'],
        'informasi': ['informasi', 'info', 'data', 'update']
    }
    
    keyword_counts = {}
    for kategori, words in keywords.items():
        count = 0
        for word in words:
            count += saran_text.str.contains(word, na=False).sum()
        keyword_counts[kategori] = count
    
    # Sort by frequency
    keyword_counts = dict(sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True))
    
    print("\nKata Kunci dalam Saran (Top Tema):")
    for tema, count in keyword_counts.items():
        if count > 0:
            pct = (count / ada_saran) * 100
            print(f"  {tema.title()}: {count:,} saran menyebutkan ({pct:.1f}%)")
    
    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Proporsi yang memberikan saran
    sizes = [ada_saran, tidak_saran]
    labels = [f'Ada Saran\n{ada_saran:,}', f'Tidak Ada Saran\n{tidak_saran:,}']
    colors = ['#27ae60', '#95a5a6']
    wedges, texts, autotexts = ax1.pie(sizes, labels=labels, colors=colors,
                                        autopct='%1.1f%%', startangle=90,
                                        textprops={'fontsize': 11, 'fontweight': 'bold'})
    ax1.set_title('Proporsi Responden Memberikan Saran', fontsize=14, fontweight='bold', pad=20)
    
    # Tema saran
    tema_labels = list(keyword_counts.keys())
    tema_values = list(keyword_counts.values())
    colors2 = sns.color_palette("mako", len(tema_labels))
    
    bars = ax2.barh(tema_labels, tema_values, color=colors2, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xlabel('Jumlah Penyebutan', fontsize=12, fontweight='bold')
    ax2.set_title('Tema yang Disebutkan dalam Saran', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='x', alpha=0.3)
    
    for bar, val in zip(bars, tema_values):
        width = bar.get_width()
        if val > 0:
            ax2.text(width, bar.get_y() + bar.get_height()/2.,
                    f' {int(val):,}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '05_saran_pemerintah.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return ada_saran, keyword_counts


def generate_summary_report(df, stats):
    """Generate comprehensive report"""
    print("\n" + "=" * 100)
    print("📝 MEMBUAT LAPORAN")
    print("=" * 100)
    
    report_path = OUTPUT_FOLDER / f"LAPORAN_EDA_KEBIJAKAN_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write("LAPORAN EXPLORATORY DATA ANALYSIS - PREFERENSI KEBIJAKAN PEMERINTAH\n")
        f.write("=" * 100 + "\n")
        f.write(f"Waktu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Responden: {len(df):,}\n")
        f.write("=" * 100 + "\n\n")
        
        # WFA
        f.write("🏠 WORK FROM ANYWHERE (WFA)\n")
        f.write("-" * 100 + "\n")
        f.write("WFA Sebelum Lebaran (Berangkat lebih awal?):\n")
        for val, count in stats['wfa_sebelum'].items():
            pct = (count / stats['wfa_sebelum'].sum()) * 100
            f.write(f"  {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\nWFA Sesudah Lebaran (Pulang lebih lama?):\n")
        for val, count in stats['wfa_sesudah'].items():
            pct = (count / stats['wfa_sesudah'].sum()) * 100
            f.write(f"  {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\n")
        
        # Discount & Rekayasa
        f.write("🚗 DISCOUNT TOL & REKAYASA LALU LINTAS\n")
        f.write("-" * 100 + "\n")
        f.write("Discount Tol (Ubah jadwal?):\n")
        for val, count in stats['discount'].items():
            pct = (count / stats['discount'].sum()) * 100
            f.write(f"  {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\nRekayasa Lalu Lintas (Ubah jadwal?):\n")
        for val, count in stats['rekayasa'].items():
            pct = (count / stats['rekayasa'].sum()) * 100
            f.write(f"  {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\n")
        
        # Kebijakan Harapan
        f.write("🏛️  KEBIJAKAN YANG DIHARAPKAN\n")
        f.write("-" * 100 + "\n")
        for i, (val, count) in enumerate(stats['kebijakan_harapan'][0].items(), 1):
            pct = stats['kebijakan_harapan'][1][val]
            f.write(f"{i}. {val}: {count:,} ({pct:.2f}%)\n")
        f.write("\n")
        
        # Insights
        f.write("💡 KEY INSIGHTS\n")
        f.write("=" * 100 + "\n\n")
        
        # WFA adoption
        wfa_sebelum_ya = stats['wfa_sebelum'].get('Ya', 0)
        wfa_sesudah_ya = stats['wfa_sesudah'].get('Ya', 0)
        f.write(f"1. ADOPSI WFA\n")
        f.write(f"   - {wfa_sebelum_ya:,} responden akan memanfaatkan WFA untuk berangkat lebih awal\n")
        f.write(f"   - {wfa_sesudah_ya:,} responden akan memanfaatkan WFA untuk pulang lebih lama\n")
        f.write(f"   → WFA potensial mengurangi kepadatan di waktu peak\n\n")
        
        # Kebijakan dominan
        kebijakan_top = stats['kebijakan_harapan'][0].idxmax()
        kebijakan_pct = stats['kebijakan_harapan'][1].max()
        f.write(f"2. KEBIJAKAN TERPOPULER\n")
        f.write(f"   - {kebijakan_top}\n")
        f.write(f"   - Dipilih oleh {kebijakan_pct:.1f}% responden\n\n")
        
        # Saran
        f.write(f"3. SARAN MASYARAKAT\n")
        f.write(f"   - {stats['saran_count']:,} responden memberikan saran\n")
        f.write(f"   - Tema yang paling banyak disebutkan:\n")
        for tema, count in list(stats['keyword_counts'].items())[:3]:
            f.write(f"     • {tema.title()}: {count:,} saran\n")
        f.write("\n")
        
        f.write("=" * 100 + "\n")
        f.write(f"Visualisasi tersimpan di: {VIZ_FOLDER}\n")
        f.write("Total: 5 file PNG\n")
        f.write("=" * 100 + "\n")
    
    print(f"✅ Laporan tersimpan: {report_path.name}")
    return report_path


def main():
    """Main execution"""
    start_time = datetime.now()
    
    # Load data
    df = load_data()
    
    # Analyze
    stats = {}
    stats['wfa_sebelum'], stats['wfa_sesudah'] = analyze_wfa(df)
    stats['discount'], stats['rekayasa'] = analyze_discount_rekayasa(df)
    stats['kebijakan_harapan'] = analyze_kebijakan_harapan(df)
    stats['faktor_batal'] = analyze_faktor_pembatalan(df)
    stats['saran_count'], stats['keyword_counts'] = analyze_saran(df)
    
    # Generate report
    report_path = generate_summary_report(df, stats)
    
    # Summary
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print("\n" + "=" * 100)
    print("✅ ANALISIS SELESAI")
    print("=" * 100)
    print(f"\n⏱️  Waktu eksekusi: {duration:.2f} detik")
    print(f"\n📁 Output:")
    print(f"   - Laporan: {report_path.name}")
    print(f"   - Visualisasi: 5 file PNG di {VIZ_FOLDER.relative_to(OUTPUT_FOLDER)}")
    print("\n" + "=" * 100)


if __name__ == "__main__":
    main()
