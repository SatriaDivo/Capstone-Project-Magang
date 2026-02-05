"""
SEGMENTATION ANALYSIS - CLUSTERING & PERSONA PROFILING
======================================================

Melakukan segmentasi pemudik menggunakan:
1. K-Means Clustering berdasarkan behavior & demographics
2. Persona Creation (Budget, Middle-class, Premium Travelers)
3. Segment Profiling (karakteristik detail per segment)
4. Business Recommendations per Segment

Output:
- Cluster visualization (PCA, scatter plots)
- Segment profiling table
- Persona cards
- Business recommendations

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.decomposition import PCA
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
VIZ_FOLDER = OUTPUT_FOLDER / "Visualizations" / "Segmentation"
VIZ_FOLDER.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load cleaned dataset and filter pemudik only"""
    print("=" * 100)
    print("SEGMENTATION ANALYSIS - K-MEANS CLUSTERING")
    print("=" * 100)
    print(f"\nMemuat data dari: {DATA_PATH.name}")
    
    df = pd.read_excel(DATA_PATH)
    print(f"Data dimuat: {len(df):,} responden, {len(df.columns)} kolom")
    
    # Filter hanya pemudik
    col_travel = 'Pada Pada masa lebaran 2026 (Idul Fitri 1447 H) nanti,  apakah anda berencana akan melakukan perjalanan ke luar kota untuk mudik/liburan?'
    df_pemudik = df[df[col_travel].str.strip() == 'a. Ya'].copy()
    
    print(f"Pemudik yang dianalisis: {len(df_pemudik):,} ({len(df_pemudik)/len(df)*100:.1f}%)")
    
    return df_pemudik


def prepare_features(df):
    """Prepare features for clustering"""
    print("\n" + "=" * 100)
    print("FEATURE ENGINEERING FOR CLUSTERING")
    print("=" * 100)
    
    # Kolom yang akan digunakan
    col_gender = 'Jenis kelamin:'
    col_edu = 'Pendidikan terakhir Anda?'
    col_income = 'Berapa penghasilan per bulan saat ini?'
    col_transport = 'Berdasarkan pertimbangan tersebut, transportasi utama apa yang akan Anda gunakan untuk perjalanan ke luar kota pada masa Lebaran?'
    col_jumlah = 'Berapa jumlah orang yang melakukan perjalanan ke luar kota termasuk Anda?'
    col_biaya_transport = 'Perkiraan biaya transportasi pulang dan pergi (Biaya BBM dan tol) :'
    col_biaya_total = 'Perkiraan total dana yang akan dihabiskan untuk liburan lebaran di luar kota? (di luar biaya transportasi)'
    
    features_df = pd.DataFrame()
    feature_names = []
    
    # 1. Gender (binary)
    if col_gender in df.columns:
        le = LabelEncoder()
        features_df['gender_encoded'] = le.fit_transform(df[col_gender].fillna('Unknown'))
        feature_names.append('gender_encoded')
    
    # 2. Education level (ordinal)
    if col_edu in df.columns:
        edu_map = {
            'a.\tSD/sederajat': 1,
            'b.\tSMP/sederajat': 2,
            'c.\tSMA/sederajat': 3,
            'd.\tD1/D2/D3/sederajat': 4,
            'e.\tD4/S1': 5,
            'f.\tS2/S3': 6
        }
        features_df['education_level'] = df[col_edu].map(edu_map).fillna(3)  # default SMA
        feature_names.append('education_level')
    
    # 3. Income level (numeric)
    if col_income in df.columns:
        income_map = {
            'a.\tTidak punya penghasilan ': 0,
            'b.\t≤ 2,5 juta': 1.25,
            'c.\t> 2,5 juta s.d. 5 juta': 3.75,
            'd.\t> 5 juta s.d. 10 juta': 7.5,
            'e.\t> 10 juta s.d. 20 juta': 15,
            'f.\t> 20 juta s.d. 30 juta': 25,
            'g.\t> 30 juta': 35,
            'h.\tTidak ingin menjawab': 3.75  # assume median
        }
        features_df['income_level'] = df[col_income].map(income_map).fillna(3.75)
        feature_names.append('income_level')
    
    # 4. Transport category (ordinal by cost)
    if col_transport in df.columns:
        transport_cost_map = {
            'Pesawat': 5,
            'Kereta Cepat': 4,
            'Mobil pribadi': 3,
            'Kereta Api': 3,
            'Mobil Sewa': 3,
            'Bus': 2,
            'Sepeda Motor': 2,
            'Kapal': 2,
            'Angkutan Mudik Gratis': 1
        }
        
        def map_transport(val):
            if pd.isna(val):
                return 2  # default
            val_str = str(val).lower()
            for key, score in transport_cost_map.items():
                if key.lower() in val_str:
                    return score
            return 2
        
        features_df['transport_cost_level'] = df[col_transport].apply(map_transport)
        feature_names.append('transport_cost_level')
    
    # 5. Group size (numeric)
    if col_jumlah in df.columns:
        def extract_group_size(val):
            if pd.isna(val):
                return 3  # default
            val_str = str(val)
            if 'Lebih dari 5' in val_str:
                return 6
            else:
                # Extract number
                import re
                match = re.search(r'(\d+)', val_str)
                if match:
                    return int(match.group(1))
                return 3
        
        features_df['group_size'] = df[col_jumlah].apply(extract_group_size)
        feature_names.append('group_size')
    
    # 6. Budget transport (ordinal)
    if col_biaya_transport in df.columns:
        budget_map = {
            'a.\t≤ Rp. 1.000.000': 1,
            'b.\t> Rp. 1.000.000 – Rp. 3.000.000': 2,
            'c.\t> Rp. 3.000.000 – Rp. 5.000.000': 3,
            'd.\t> Rp. 5.000.000 – Rp. 7.000.000': 4,
            'e.\t> Rp. 7.000.000 – Rp. 10.000.000': 5,
            'f.\t> Rp. 10.000.000': 6
        }
        features_df['budget_transport'] = df[col_biaya_transport].map(budget_map).fillna(2)
        feature_names.append('budget_transport')
    
    # 7. Budget total (ordinal)
    if col_biaya_total in df.columns:
        budget_total_map = {
            'a.\t≤ Rp. 1.000.000': 1,
            'b.\t> Rp. 1.000.000 – Rp. 3.000.000': 2,
            'c.\t> Rp. 3.000.000 – Rp. 5.000.000': 3,
            'd.\t> Rp. 5.000.000 – Rp. 7.000.000': 4,
            'e.\t> Rp. 7.000.000 – Rp. 10.000.000': 5,
            'f.\t> Rp. 10.000.000 – Rp. 15.000.000': 6,
            'g.\t> Rp. 15.000.000 – Rp. 20.000.000': 7,
            'h.\t> Rp. 20.000.000': 8
        }
        features_df['budget_total'] = df[col_biaya_total].map(budget_total_map).fillna(3)
        feature_names.append('budget_total')
    
    print(f"\nFeatures created: {len(feature_names)}")
    for i, name in enumerate(feature_names, 1):
        print(f"  {i}. {name}")
    
    print(f"\nFeature matrix shape: {features_df.shape}")
    print(f"Missing values: {features_df.isnull().sum().sum()}")
    
    return features_df, feature_names


def perform_clustering(features_df, n_clusters=4):
    """Perform K-Means clustering"""
    print("\n" + "=" * 100)
    print(f"K-MEANS CLUSTERING (k={n_clusters})")
    print("=" * 100)
    
    # Handle missing values - drop rows with NaN
    print(f"Original feature matrix: {features_df.shape}")
    features_clean = features_df.dropna()
    print(f"After removing NaN: {features_clean.shape}")
    print(f"Rows removed: {len(features_df) - len(features_clean):,}")
    
    # Standardize features
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features_clean)
    
    # K-Means
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(features_scaled)
    
    print(f"\nClustering completed!")
    print(f"Cluster distribution:")
    
    cluster_counts = pd.Series(clusters).value_counts().sort_index()
    for cluster_id, count in cluster_counts.items():
        pct = (count / len(clusters)) * 100
        print(f"  Cluster {cluster_id}: {count:,} pemudik ({pct:.1f}%)")
    
    # PCA for visualization
    pca = PCA(n_components=2)
    features_pca = pca.fit_transform(features_scaled)
    
    print(f"\nPCA variance explained: {pca.explained_variance_ratio_.sum()*100:.1f}%")
    
    return clusters, features_pca, kmeans, features_clean.index


def visualize_clusters(features_pca, clusters, n_clusters):
    """Visualize clusters using PCA"""
    print("\n" + "=" * 100)
    print("CLUSTER VISUALIZATION")
    print("=" * 100)
    
    plt.figure(figsize=(12, 8))
    
    colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c']
    
    for cluster_id in range(n_clusters):
        mask = clusters == cluster_id
        plt.scatter(features_pca[mask, 0], features_pca[mask, 1],
                   c=colors[cluster_id % len(colors)], 
                   label=f'Cluster {cluster_id}',
                   alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
    
    plt.xlabel('Principal Component 1', fontsize=12, fontweight='bold')
    plt.ylabel('Principal Component 2', fontsize=12, fontweight='bold')
    plt.title('Segmentasi Pemudik - K-Means Clustering (PCA Visualization)', 
             fontsize=14, fontweight='bold')
    plt.legend(loc='best', fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(VIZ_FOLDER / '01_kmeans_clusters_pca.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Visualisasi saved: 01_kmeans_clusters_pca.png")


def profile_segments(df, clusters, features_df, valid_indices):
    """Profile each cluster/segment"""
    print("\n" + "=" * 100)
    print("SEGMENT PROFILING")
    print("=" * 100)
    
    # Only use rows that were actually clustered
    df_clustered = df.loc[valid_indices].copy()
    df_clustered['cluster'] = clusters
    
    segment_profiles = []
    
    # Definisikan nama segment berdasarkan karakteristik
    segment_names = {
        0: 'Budget Travelers',
        1: 'Middle-Class Family',
        2: 'Premium Travelers',
        3: 'Flexible Commuters'
    }
    
    for cluster_id in sorted(df_clustered['cluster'].unique()):
        cluster_data = df_clustered[df_clustered['cluster'] == cluster_id]
        
        print(f"\n{'='*50}")
        print(f"SEGMENT {cluster_id}: {segment_names.get(cluster_id, f'Cluster {cluster_id}')}")
        print(f"{'='*50}")
        print(f"Ukuran: {len(cluster_data):,} pemudik ({len(cluster_data)/len(df)*100:.1f}%)")
        
        # Karakteristik demografis
        col_gender = 'Jenis kelamin:'
        col_edu = 'Pendidikan terakhir Anda?'
        col_income = 'Berapa penghasilan per bulan saat ini?'
        
        if col_gender in cluster_data.columns:
            top_gender = cluster_data[col_gender].value_counts().index[0]
            print(f"\nJenis Kelamin dominan: {top_gender}")
        
        if col_edu in cluster_data.columns:
            top_edu = cluster_data[col_edu].value_counts().index[0]
            print(f"Pendidikan dominan: {top_edu}")
        
        if col_income in cluster_data.columns:
            top_income = cluster_data[col_income].value_counts().index[0]
            print(f"Penghasilan dominan: {top_income}")
        
        # Karakteristik perjalanan
        col_transport = 'Berdasarkan pertimbangan tersebut, transportasi utama apa yang akan Anda gunakan untuk perjalanan ke luar kota pada masa Lebaran?'
        col_jumlah = 'Berapa jumlah orang yang melakukan perjalanan ke luar kota termasuk Anda?'
        
        if col_transport in cluster_data.columns:
            top_transport = cluster_data[col_transport].value_counts().index[0] if len(cluster_data[col_transport].value_counts()) > 0 else 'N/A'
            print(f"Transportasi dominan: {top_transport}")
        
        if col_jumlah in cluster_data.columns:
            top_jumlah = cluster_data[col_jumlah].value_counts().index[0] if len(cluster_data[col_jumlah].value_counts()) > 0 else 'N/A'
            print(f"Jumlah pemudik dominan: {top_jumlah}")
        
        # Feature averages
        cluster_features = features_df.loc[cluster_data.index]
        print(f"\nRata-rata features:")
        print(f"  Income level: {cluster_features['income_level'].mean():.2f}")
        print(f"  Education level: {cluster_features['education_level'].mean():.2f}")
        print(f"  Budget transport: {cluster_features['budget_transport'].mean():.2f}")
        print(f"  Budget total: {cluster_features['budget_total'].mean():.2f}")
        print(f"  Group size: {cluster_features['group_size'].mean():.1f}")
        
        segment_profiles.append({
            'Cluster': cluster_id,
            'Segment_Name': segment_names.get(cluster_id, f'Cluster {cluster_id}'),
            'Size': len(cluster_data),
            'Percentage': f"{len(cluster_data)/len(df)*100:.1f}%",
            'Avg_Income_Level': f"{cluster_features['income_level'].mean():.2f}",
            'Avg_Budget_Transport': f"{cluster_features['budget_transport'].mean():.2f}",
            'Avg_Group_Size': f"{cluster_features['group_size'].mean():.1f}"
        })
    
    return pd.DataFrame(segment_profiles)


def business_recommendations(segment_profiles):
    """Generate business recommendations per segment"""
    print("\n" + "=" * 100)
    print("BUSINESS RECOMMENDATIONS PER SEGMENT")
    print("=" * 100)
    
    recommendations = {
        0: {
            'name': 'Budget Travelers',
            'characteristics': 'Penghasilan rendah, sensitif harga, cari opsi termurah',
            'recommendations': [
                'Tingkatkan kapasitas Angkutan Mudik Gratis (AMG)',
                'Subsidi BBM atau diskon tol untuk kendaraan pribadi',
                'Paket hemat transportasi umum (bus, kereta ekonomi)'
            ]
        },
        1: {
            'name': 'Middle-Class Family',
            'characteristics': 'Keluarga 4 orang, mobil pribadi, budget menengah',
            'recommendations': [
                'Diskon tol khusus keluarga (50% off)',
                'Rest area family-friendly dengan fasilitas anak',
                'Paket bundling hotel + transportasi'
            ]
        },
        2: {
            'name': 'Premium Travelers',
            'characteristics': 'Penghasilan tinggi, pesawat, budget besar',
            'recommendations': [
                'Layanan VIP lounge bandara',
                'Fast-track immigration & security',
                'Premium hotel packages dengan free transport'
            ]
        },
        3: {
            'name': 'Flexible Commuters',
            'characteristics': 'Mix transport, fleksibel waktu, medium budget',
            'recommendations': [
                'Work From Anywhere (WFA) policy untuk shift departure',
                'Multi-modal transport incentives',
                'Dynamic pricing untuk spread demand'
            ]
        }
    }
    
    for cluster_id, rec in recommendations.items():
        print(f"\n{rec['name']} (Cluster {cluster_id}):")
        print(f"  Karakteristik: {rec['characteristics']}")
        print(f"  Rekomendasi:")
        for i, r in enumerate(rec['recommendations'], 1):
            print(f"    {i}. {r}")
    
    return recommendations





def main():
    """Main execution"""
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Load data (pemudik only)
    df = load_data()
    
    # Prepare features
    features_df, feature_names = prepare_features(df)
    
    # Perform clustering
    n_clusters = 4
    clusters, features_pca, kmeans, valid_indices = perform_clustering(features_df, n_clusters)
    
    # Visualize
    visualize_clusters(features_pca, clusters, n_clusters)
    
    # Profile segments
    segment_profiles = profile_segments(df, clusters, features_df, valid_indices)
    
    # Business recommendations
    recommendations = business_recommendations(segment_profiles)
    
    print("\n" + "=" * 100)
    print("ANALISIS SELESAI")
    print("=" * 100)
    print(f"\nOutput:")
    print(f"   - Visualisasi: {len(list(VIZ_FOLDER.glob('*.png')))} file PNG")
    print("=" * 100 + "\n")


if __name__ == "__main__":
    main()
