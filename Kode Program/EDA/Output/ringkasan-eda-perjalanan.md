# RINGKASAN HASIL EDA PERILAKU PERJALANAN LEBARAN 2026

**Tanggal Analisis:** 3 Februari 2026 
**Analyst:** Satria Divo

---

## DATASET OVERVIEW

| Kategori | Jumlah | Persentase |
|----------|--------|------------|
| Total Pemudik | 35,486 | 63.55% |
| Non-Pemudik | 20,352 | 36.45% |
| **Total Responden** | **55,838** | **100%** |

---

## 1. MODA TRANSPORTASI

### TOP 5 PILIHAN

| Ranking | Moda | Jumlah | Persentase |
|---------|------|--------|------------|
| 1 | Mobil Pribadi | 7,032 | 19.82% |
| 2 | Kereta Api Antar Kota | 5,462 | 15.39% |
| 3 | Bus | 5,279 | 14.88% |
| 4 | Sepeda Motor | 4,402 | 12.41% |
| 5 | Pesawat | 3,957 | 11.15% |

### PROGRAM PEMERINTAH

| Program | Jumlah | Persentase |
|---------|--------|------------|
| Angkutan Mudik Gratis (Bus) | 1,072 | 3.02% |
| Angkutan Mudik Gratis (KA) | 996 | 2.81% |
| Angkutan Mudik Gratis (Kapal) | 498 | 1.40% |
| **TOTAL AMG** | **2,566** | **7.23%** |

### INSIGHT
Moda darat mendominasi (**mobil + motor + bus = 47%**), menunjukkan infrastruktur jalan raya tetap menjadi tulang punggung mudik.

---

## 2. RUTE PERJALANAN

### TOP 5 DAERAH ASAL (DEPARTURE)

| Ranking | Daerah | Jumlah | Persentase |
|---------|--------|--------|------------|
| 1 | DKI Jakarta Timur | 1,471 | 4.15% |
| 2 | Kab. Bekasi | 1,413 | 3.98% |
| 3 | Kab. Bogor | 1,378 | 3.88% |
| 4 | DKI Jakarta Selatan | 1,263 | 3.56% |
| 5 | DKI Jakarta Barat | 1,070 | 3.02% |

### TOP 5 DAERAH TUJUAN (DESTINATION)

| Ranking | Daerah | Jumlah | Persentase |
|---------|--------|--------|------------|
| 1 | Kab. Kebumen (Jateng) | 662 | 1.87% |
| 2 | Kota Yogyakarta (DIY) | 563 | 1.59% |
| 3 | Kota Surabaya (Jatim) | 559 | 1.58% |
| 4 | Kab. Banyumas (Jateng) | 555 | 1.56% |
| 5 | Kota Bandung (Jabar) | 552 | 1.56% |

### POLA RUTE
**Jabodetabek → Jawa Tengah/DIY** adalah koridor mudik terbesar!

---

## 3. WAKTU PERJALANAN

### KEBERANGKATAN (TOP 5)

| Ranking | Waktu | Jumlah | Persentase |
|---------|-------|--------|------------|
| 1 | H-3 (Rabu 18 Maret) | 4,793 | 13.51% |
| 2 | H-5 (Senin 16 Maret) | 4,616 | 13.01% |
| 3 | H-1 (Jumat 20 Maret) | 2,960 | 8.34% |
| 4 | H-4 (Selasa 17 Maret) | 2,681 | 7.56% |
| 5 | H-7 (Sabtu 14 Maret) | 2,395 | 6.75% |

### KEPULANGAN (TOP 5)

| Ranking | Waktu | Jumlah | Persentase |
|---------|-------|--------|------------|
| 1 | H+5 (Jumat 27 Maret) | 5,964 | 16.81% |
| 2 | H+2 (Selasa 24 Maret) | 4,856 | 13.68% |
| 3 | H+3 (Rabu 25 Maret) | 4,562 | 12.86% |
| 4 | H+7 (Minggu 29 Maret) | 3,736 | 10.53% |
| 5 | H2 (Minggu 22 Maret) | 3,668 | 10.34% |

### INSIGHT
- Puncak arus mudik **H-3 hingga H-5** (9,409 pemudik = 26.5%)
- Arus balik **H+2 hingga H+5** (19,237 pemudik = 54.2%)
- **Minggu terakhir sekolah (H+5) jadi titik kritis macet!**

---

## 4. ⏱ DURASI & JUMLAH

### LAMA MENGINAP

| Ranking | Durasi | Jumlah | Persentase |
|---------|--------|--------|------------|
| 1 | 2-4 hari | 6,348 | 17.89% |
| 2 | >4-8 jam | 4,973 | 14.01% |
| 3 | Seminggu | 4,485 | 12.64% |
| 4 | Selama liburan lebaran | 4,286 | 12.08% |

### JUMLAH PEMUDIK PER GRUP

| Ranking | Jumlah | Grup | Persentase |
|---------|--------|------|------------|
| 1 | 4 orang (Keluarga inti) | 8,636 | 24.34% |
| 2 | 1 orang | 7,284 | 20.53% |
| 3 | 3 orang | 6,585 | 18.56% |

### INSIGHT
Mayoritas mudik keluarga (**4 orang = 1 keluarga**), tapi **20% mudik sendiri** (perantau).

---

## 5. BIAYA PERJALANAN

### BIAYA TRANSPORTASI

| Kategori | Jumlah | Persentase |
|----------|--------|------------|
| ≤ Rp 1 juta (Budget friendly) | 8,252 | 23.25% |
| Rp 1-3 juta | 4,631 | 13.05% |
| Rp 3-5 juta | 1,300 | 3.66% |

> **>60%** menganggarkan ≤ Rp 3 juta untuk transport

### BIAYA TOTAL (DI LUAR TRANSPORT)

| Kategori | Jumlah | Persentase |
|----------|--------|------------|
| Rp 1-3 juta | 10,801 | 30.44% |
| Rp 3-5 juta | 7,775 | 21.91% |
| ≤ Rp 1 juta | 7,221 | 20.35% |

> **72%** menganggarkan ≤ Rp 5 juta untuk konsumsi/akomodasi

### TOTAL ESTIMASI
Mayoritas pemudik siap budget **Rp 2-8 juta** (transport + akomodasi).

---

## 6. ALASAN & PERTIMBANGAN

### ALASAN MUDIK

| Ranking | Alasan | Jumlah | Persentase |
|---------|--------|--------|------------|
| 1 | Merayakan Idul Fitri di kampung halaman | 23,974 | 67.56% |
| 2 | Tradisi kunjungan keluarga | 6,420 | 18.09% |
| 3 | Wisata liburan lebaran | 3,846 | 10.84% |

### PERTIMBANGAN PILIH TRANSPORTASI

| Ranking | Pertimbangan | Jumlah | Persentase |
|---------|--------------|--------|------------|
| 1 | Biaya terjangkau | 14,786 | 41.67% |
| 2 | Aman & nyaman | 7,867 | 22.17% |
| 3 | Tepat waktu | 4,171 | 11.75% |
| 4 | Fleksibel | 4,033 | 11.37% |
| 5 | Cepat | 3,267 | 9.21% |

### INSIGHT KRITIS
**HARGA adalah faktor #1 (41.67%)**! Kebijakan subsidi/diskon tol sangat relevan untuk perilaku pemudik.

---

## KEY TAKEAWAYS

1. **Mobil pribadi dominan** (19.82%) karena fleksibel & hemat untuk keluarga 4 orang

2. **Jabodetabek → Jateng/DIY** adalah rute tersibuk

3. **H-3 & H-5** adalah hari puncak keberangkatan (perlu traffic engineering)

4. **H+5** adalah hari puncak kepulangan (akhir libur sekolah = bottleneck!)

5. **Sensitivitas harga tinggi** (41.67%) - diskon tol/BBM sangat efektif

6. **67% mudik untuk tradisi Idul Fitri** - budaya kuat yang tidak berubah

---

## REKOMENDASI KEBIJAKAN

- Fokus traffic management pada **H-3, H-5** (keberangkatan) dan **H+5** (kepulangan)
- Optimalkan program **diskon tol** untuk menekan biaya transport (faktor #1)
- Perkuat infrastruktur koridor **Jabodetabek-Jateng/DIY**
- Tingkatkan kapasitas AMG terutama bus & kereta (baru 7.23% penetrasi)
- Edukasi keberangkatan lebih awal (H-7 ke bawah) untuk meratakan beban jalan

---

## OUTPUT FILES

| File | Deskripsi |
|------|-----------|
| LAPORAN_EDA_PERJALANAN_*.txt | Laporan detail |
| Visualizations/Perjalanan/ | 6 file PNG |

---

**END OF REPORT**
