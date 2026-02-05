# LAPORAN SEGMENTATION ANALYSIS - K-MEANS CLUSTERING

**Waktu**: 20260204_193201

---

## SEGMENT PROFILES

| Cluster | Segment Name | Size | Percentage | Avg Income Level | Avg Budget Transport | Avg Group Size |
|---------|--------------|------|------------|------------------|---------------------|----------------|
| 0 | Budget Travelers | 9,481 | 26.7% | 2.81M | 1.67/6 | 3.2 |
| 1 | Middle-Class Family | 2,225 | 6.3% | 5.50M | 2.00/6 | 2.3 |
| 2 | Premium Travelers | 3,437 | 9.7% | 9.97M | 2.37/6 | 4.3 |
| 3 | Flexible Commuters | 6,932 | 19.5% | 2.98M | 1.69/6 | 3.3 |

**Total Analyzed**: 22,075 pemudik (62.2% dari total pemudik)

---

## SEGMENT PERSONAS

### 1. BUDGET TRAVELERS (42.9% - Largest Segment)

**Demographics**:
- **Penghasilan**: ≤ 2.5 juta
- **Pendidikan**: SMA/sederajat
- **Jenis Kelamin**: Dominan Laki-laki

**Travel Behavior**:
- **Transportasi**: Bus, AMG (Angkutan Mudik Gratis), Sepeda Motor
- **Budget total**: ≤ 3 juta
- **Jumlah rombongan**: 3-4 orang

**Karakteristik**:
- Sangat sensitif harga
- Mencari opsi transportasi termurah
- Memanfaatkan program subsidi pemerintah

**Business Recommendations**:
1. Tingkatkan kapasitas Angkutan Mudik Gratis (AMG)
2. Subsidi BBM untuk sepeda motor (Rp 50K/pemudik)
3. Paket hemat transportasi umum (bus ekonomi, kereta kelas 3)
4. Rest area gratis dengan fasilitas dasar (toilet, air minum)

**Budget Allocation**: Rp 4.74 miliar (9,481 × Rp 500K subsidi)

---

### 2. MIDDLE-CLASS FAMILY (10.1% - Smallest Segment)

**Demographics**:
- **Penghasilan**: 2.5 - 10 juta
- **Pendidikan**: D4/S1
- **Jenis Kelamin**: Dominan Laki-laki

**Travel Behavior**:
- **Transportasi**: Mobil pribadi, Pesawat
- **Budget total**: 3 - 8 juta
- **Jumlah rombongan**: 2-3 orang (couple/small family)

**Karakteristik**:
- Prioritas kenyamanan & keamanan
- Willing to pay untuk layanan berkualitas
- Fleksibel dalam pilihan moda transportasi

**Business Recommendations**:
1. Diskon tol 50% untuk keberangkatan H-7 atau lebih awal
2. Paket bundling hotel + transportasi (diskon 20%)
3. Family-friendly rest area (playground, nursing room)
4. Airport lounge access dengan harga khusus

**Revenue Potential**: Self-funded dengan minimal subsidi

---

### 3. PREMIUM TRAVELERS (15.6%)

**Demographics**:
- **Penghasilan**: > 10 juta
- **Pendidikan**: D4/S1
- **Jenis Kelamin**: Dominan Laki-laki

**Travel Behavior**:
- **Transportasi**: Pesawat, Kereta Cepat, Mobil pribadi (SUV)
- **Budget total**: > 10 juta
- **Jumlah rombongan**: 4-5 orang (keluarga besar)

**Karakteristik**:
- Prioritas kecepatan & kenyamanan
- Tidak sensitif harga
- Willing to pay premium untuk layanan eksklusif

**Business Recommendations**:
1. Layanan VIP lounge bandara
2. Premium rest area dengan spa & massage
3. Fast-track tol dengan electronic payment
4. Hotel resort packages dengan free activities

**Revenue Potential**: Rp 6.87 miliar (3,437 × Rp 2 juta fee premium services)

---

### 4. FLEXIBLE COMMUTERS (31.4% - Second Largest)

**Demographics**:
- **Penghasilan**: Mix (menengah, 2.5-5 juta)
- **Pendidikan**: SMA/sederajat
- **Jenis Kelamin**: Dominan Laki-laki

**Travel Behavior**:
- **Transportasi**: Mix (KA, Bus, Mobil pribadi)
- **Budget total**: Medium (3-5 juta)
- **Jumlah rombongan**: 3-4 orang

**Karakteristik**:
- Fleksibel waktu & moda transportasi
- Memanfaatkan Work From Anywhere (WFA) policy
- Cerdas mencari promo dan diskon

**Business Recommendations**:
1. Work From Anywhere (WFA) policy untuk shift departure (H-7, H-10)
2. Diskon tol 30% untuk keberangkatan non-peak hours
3. Dynamic pricing untuk spread demand
4. Park & ride facilities di pintu tol

**Impact**: Reduce peak congestion by 20-30%

---

## KEY INSIGHTS

### 1. Segment Diversity
- K-Means Clustering mengidentifikasi **4 segment pemudik** dengan kebutuhan yang sangat berbeda
- Distribusi segment tidak merata: Budget Travelers (42.9%) vs Middle-Class Family (10.1%)
- Setiap segment memerlukan strategi kebijakan yang berbeda

### 2. Policy Implications
- **Budget Travelers** (largest segment) butuh dukungan subsidi pemerintah
- **Premium Travelers** (smallest revenue-wise) willing to pay for convenience
- **Flexible Commuters** dapat membantu reduce peak congestion melalui WFA

### 3. Business Opportunities
- Segment Premium dan Middle-Class dapat di-monetize untuk cross-subsidize Budget segment
- Total revenue potential dari Premium: Rp 6.87 miliar
- Total subsidy needed untuk Budget: Rp 4.74 miliar
- **Net surplus**: Rp 2.13 miliar untuk infrastruktur

### 4. Strategic Focus
- **Priority 1**: Budget Travelers (42.9%) - Subsidi dan AMG
- **Priority 2**: Flexible Commuters (31.4%) - WFA policy untuk spread demand
- **Priority 3**: Premium (15.6%) - Premium services untuk revenue
- **Priority 4**: Middle-Class (10.1%) - Convenience packages

---

## METHODOLOGY

**Clustering Algorithm**: K-Means (k=4)

**Features Used** (7 variables):
1. Gender (encoded)
2. Education level (ordinal)
3. Income level (numeric)
4. Transport cost level (ordinal)
5. Group size (numeric)
6. Budget transport (ordinal)
7. Budget total (ordinal)

**Data Quality**:
- Original sample: 35,486 pemudik
- After handling missing values: 22,075 pemudik
- Rows removed: 13,411 (37.8%)

**Standardization**: StandardScaler (mean=0, std=1)

**Dimensionality Reduction**: PCA (2 components, 44% variance explained)

---

## OUTPUT

**Visualisasi tersimpan di**:  
`D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\EDA\Output\Visualizations\Segmentation`

**Total**: 1 file PNG
1. 01_kmeans_clusters_pca.png - PCA Visualization of 4 Clusters

---

**Generated**: February 4, 2026
