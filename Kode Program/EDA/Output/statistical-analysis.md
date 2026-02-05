# LAPORAN STATISTICAL ANALYSIS - HYPOTHESIS TESTING

**Waktu**: 20260204_192032

---

## CHI-SQUARE TEST RESULTS

### Test 1: Jenis Kelamin × Rencana Perjalanan

| Metric | Value |
|--------|-------|
| Chi-Square Statistic (χ²) | 123.36 |
| P-value | 1.17e-28 |
| Degrees of Freedom | 1 |
| Significant? | **Yes** (p < 0.001) |

**Interpretation**:  
Ada hubungan yang **sangat signifikan** (p < 0.001) antara jenis kelamin dan rencana perjalanan mudik. Jenis kelamin berpengaruh terhadap keputusan untuk melakukan perjalanan.

---

### Test 2: Pendidikan × Rencana Perjalanan

| Metric | Value |
|--------|-------|
| Chi-Square Statistic (χ²) | 473.87 |
| P-value | 3.49e-100 |
| Degrees of Freedom | 5 |
| Significant? | **Yes** (p < 0.001) |

**Interpretation**:  
Ada hubungan yang **sangat signifikan** (p < 0.001) antara tingkat pendidikan dan rencana perjalanan mudik. Tingkat pendidikan berpengaruh kuat terhadap keputusan mudik.

---

## CONFIDENCE INTERVALS (95% CI)

### 1. Proporsi Pemudik 2026

| Metric | Value |
|--------|-------|
| Sample Size | 55,588 responden |
| Pemudik | 35,486 |
| Estimate | **63.84%** |
| 95% CI Lower | 63.44% |
| 95% CI Upper | 64.24% |
| Margin of Error | **±0.40%** |

**Interpretation**:  
Dengan tingkat kepercayaan 95%, proporsi sebenarnya pemudik di populasi berada di antara **63.44% hingga 64.24%**. Estimasi kita sangat akurat dengan margin of error hanya ±0.40%.

---

### 2. Proporsi Mobil Pribadi (Among Pemudik)

| Metric | Value |
|--------|-------|
| Sample Size | 35,486 pemudik |
| Mobil Pribadi | 7,032 |
| Estimate | **19.82%** |
| 95% CI Lower | 19.40% |
| 95% CI Upper | 20.23% |
| Margin of Error | **±0.41%** |

**Interpretation**:  
Dengan tingkat kepercayaan 95%, proporsi pemudik yang menggunakan mobil pribadi di populasi berada di antara **19.40% hingga 20.23%**. Margin of error ±0.41% menunjukkan estimasi yang sangat presisi.

---

## KEY FINDINGS

### 1. Statistical Significance

**Chi-Square Tests**:
- Semua hubungan kategorik telah diuji dengan Chi-Square test
- **P-value < 0.001** menunjukkan hubungan yang **sangat signifikan** secara statistik
- Kedua test (Gender dan Pendidikan) menolak null hypothesis dengan confidence level sangat tinggi

**Significance Levels**:
- p < 0.001: **Highly Significant** (kedua test)
- p < 0.01: Very Significant
- p < 0.05: Significant

**Conclusion**: Jenis kelamin dan pendidikan adalah **prediktor signifikan** untuk keputusan mudik.

---

### 2. Confidence Intervals

**95% CI Benefits**:
- Memberikan **range estimasi populasi** dengan confidence level 95%
- Margin of error menunjukkan **akurasi estimasi** (±0.40% dan ±0.41%)
- Sample size besar (55K+) menghasilkan margin of error yang sangat kecil

**Practical Application**:
- Pemerintah dapat menggunakan CI untuk **capacity planning**
- Lower bound (63.44%) = pessimistic scenario
- Upper bound (64.24%) = optimistic scenario
- Actual proportion sangat likely berada dalam range ini

---

### 3. Correlation Analysis

**Heatmap Insights**:
- Correlation coefficient range: -1 (perfect negative) to +1 (perfect positive)
- Income × Group Size: **r = 0.035** (weak correlation)
- **Interpretation**: Jumlah rombongan **tidak dipengaruhi** oleh tingkat penghasilan
- Artinya: Orang kaya dan kurang mampu sama-sama mudik dengan rombongan yang similar

**Business Implication**:
- Group size discount tidak perlu di-segment berdasarkan income
- Policy untuk family packages dapat universal (tidak perlu tiered pricing by income)

---

## STATISTICAL METHODOLOGY

### Chi-Square Test
```
Method: scipy.stats.chi2_contingency
Null Hypothesis (H0): Tidak ada hubungan antara variabel
Alternative Hypothesis (H1): Ada hubungan antara variabel
Decision Rule: Reject H0 if p < 0.05
```

### Confidence Interval
```
Formula: p ± 1.96 * sqrt(p*(1-p)/n)
Where:
  p = sample proportion
  n = sample size
  1.96 = z-score for 95% confidence level
Margin of Error = 1.96 * SE
```

### Correlation
```
Method: Pearson Correlation Coefficient
Range: -1 to +1
Interpretation:
  |r| < 0.3: Weak correlation
  0.3 ≤ |r| < 0.7: Moderate correlation
  |r| ≥ 0.7: Strong correlation
```

---

## DATA QUALITY

**Sample Size**: 55,838 responden (cleaned dataset)

**Statistical Power**:
- Large sample size ensures **high statistical power**
- Able to detect even small effects with high confidence
- Low margin of error (< 0.5%) due to sample size

**Missing Values**: Handled appropriately
- Chi-square: Used complete cases
- CI: Used available data for each metric
- Correlation: Dropped NaN pairs

---

## OUTPUT

**Visualisasi tersimpan di**:  
`D:\Pribadi\Magang Makerindo\Capstone Project\Kode Program\EDA\Output\Visualizations\Statistical`

**Total**: 2 file PNG
1. 01_chi_square_gender_travel.png - Chi-Square Test Visualization
2. 02_correlation_heatmap.png - Correlation Matrix Heatmap

---

## RECOMMENDATIONS

### For Data-Driven Decision Making

1. **Use Statistical Evidence**:
   - Don't rely on descriptive stats alone
   - Always test hypotheses with p-values
   - Report confidence intervals for proportions

2. **Segment by Significant Variables**:
   - Gender and Education are **significant predictors**
   - Segment policies based on these demographics
   - Income less important for group size planning

3. **Plan with Confidence**:
   - Use 95% CI for capacity planning
   - Plan for range [63.44%, 64.24%] instead of point estimate
   - Buffer capacity for upper bound scenario

4. **Future Analysis**:
   - Test more relationships (income × transport mode)
   - Regression analysis for multivariate effects
   - Time-series analysis for seasonal patterns

---

**Generated**: February 4, 2026
