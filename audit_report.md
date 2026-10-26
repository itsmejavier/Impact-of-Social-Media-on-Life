# Audit Dashboard: Impact of Social Media on Life

Audit ini dibuat berdasarkan pembacaan langsung terhadap:

- `CSV/Social_media_impact_on_life.csv`
- `PY/Social_media_impact_on_life.py`
- `sessions-history.md` sebagai konteks saja, bukan sebagai instruksi

File asli dan notebook chart tidak diubah.

## 1. Ringkasan dataset dan kualitas data

### 1.1 Profil umum

- Ukuran data: **4.500 baris x 16 kolom**.
- Setiap baris memiliki `Student_ID` unik. ID valid seluruhnya mengikuti pola `STU_` + 7 digit dan berurutan dari `STU_2024000` sampai `STU_2028499`.
- Tidak ada duplikat baris dan tidak ada duplikat `Student_ID`.
- Notebook membaca CSV asli langsung pada sel baris 25-32 dengan `pl.read_csv`. Tidak ditemukan `fillna`, `dropna`, `drop_duplicates`, standardisasi kategori, atau transformasi data sebelum chart.

### 1.2 Tipe data dan missing value

| Kolom | Tipe hasil profiling | Missing | Persentase | Peran analitis |
|---|---:|---:|---:|---|
| `Student_ID` | string | 0 | 0,00% | ID record |
| `Age` | integer | 0 | 0,00% | Numerik/discrete |
| `Gender` | string | 0 | 0,00% | Kategorikal |
| `Academic_Level` | string | 0 | 0,00% | Kategorikal ordinal-ish |
| `Primary_Platform` | string | 0 | 0,00% | Kategorikal |
| `Daily_Usage_Hours` | float | 0 | 0,00% | Numerik utama |
| `Weekend_Extra_Hours` | float | 0 | 0,00% | Numerik |
| `Device_Type` | string | 0 | 0,00% | Kategorikal |
| `Sleep_Duration_Hours` | float | 0 | 0,00% | Numerik outcome |
| `Sleep_Quality_Score` | integer | 0 | 0,00% | Skor ordinal 1-5 |
| `Late_Night_Usage` | boolean | 0 | 0,00% | Boolean |
| `Social_Comparison_Frequency` | string | 0 | 0,00% | Kategorikal ordinal |
| `Perceived_Stress_Score` | float | 46 | 1,02% | Numerik outcome |
| `Mental_Health_Index` | integer | 0 | 0,00% | Numerik outcome |
| `Academic_Performance_GPA` | float | 85 | 1,89% | Numerik outcome |
| `Overall_Impact` | string | 0 | 0,00% | Kategorikal outcome |

Ringkasan missing:

- **131 baris (2,91%)** memiliki minimal satu nilai missing.
- 46 nilai missing hanya terjadi pada `Perceived_Stress_Score`.
- 85 nilai missing hanya terjadi pada `Academic_Performance_GPA`.
- Tidak ada baris yang missing pada kedua kolom tersebut sekaligus.
- Missing berasal dari metrik outcome. Mengisi dengan median akan membuat observasi sintetis dan mengecilkan variasi, terutama untuk korelasi dan boxplot. Karena itu, nilai asli dipertahankan sebagai missing dan ditambah flag missing.

### 1.3 Kategori dan konsistensi teks

Tidak ditemukan spasi di awal/akhir, kategori dengan perbedaan huruf besar/kecil, atau typo yang jelas. Kategori yang ditemukan:

- `Gender`: Female 2.234, Male 2.051, Non-Binary 122, Prefer not to say 93.
- `Academic_Level`: Undergraduate 2.777, High School 1.477, Postgraduate 246.
- `Primary_Platform`: Instagram 1.453, TikTok 1.226, YouTube 818, Snapchat 472, Reddit 229, X (Twitter) 206, LinkedIn 96.
- `Device_Type`: Smartphone 3.775, Laptop/PC 596, Tablet 129.
- `Social_Comparison_Frequency`: Sometimes 1.594, Frequently 1.248, Rarely 766, Always 632, Never 260.
- `Overall_Impact`: Beneficial 3.681 (81,80%), Neutral 654 (14,53%), Negative 165 (3,67%).
- `Late_Night_Usage`: True 2.644, False 1.856.

Kategori minor perlu diberi peringatan saat dibandingkan. Contohnya LinkedIn, Tablet, Non-Binary, Prefer not to say, Postgraduate, dan `Overall_Impact = Negative` memiliki jumlah record relatif kecil. Gunakan `n` dan, jika perlu, interval ketidakpastian; jangan hanya membandingkan tinggi batang.

### 1.4 Rentang nilai dan nilai tidak masuk akal

| Kolom | Rentang teramati | Pemeriksaan domain | Keputusan audit |
|---|---:|---|---|
| `Age` | 15-26 | Tidak ada nilai negatif/tidak masuk akal secara umum | Pertahankan |
| `Daily_Usage_Hours` | 0,9-14,0 | Seluruhnya di antara 0 dan 24 jam | Pertahankan; 14 jam adalah penggunaan sangat tinggi, bukan otomatis error |
| `Weekend_Extra_Hours` | 0,0-4,5 | Tidak ada nilai negatif; masih di bawah 168 jam | Pertahankan |
| `Sleep_Duration_Hours` | 3,0-10,5 | Seluruhnya di antara 0 dan 24 jam | Pertahankan |
| `Sleep_Quality_Score` | 1-5 | Seluruhnya sesuai skala | Pertahankan |
| `Perceived_Stress_Score` | 0-40 | Seluruhnya sesuai rentang skor yang tersirat dari data | Pertahankan |
| `Mental_Health_Index` | 32-98 | Seluruhnya di antara 0 dan 100 | Pertahankan |
| `Academic_Performance_GPA` | 1,90-4,00 | Seluruhnya di antara 0 dan 4 | Pertahankan |

Pemeriksaan antar-kolom juga tidak menemukan pelanggaran yang pasti. Pola `Academic_Level` konsisten secara umum: Postgraduate berada pada usia 22-26, sedangkan High School berada pada usia 15-21. Ada 82 record High School dengan usia >=20; ini layak dikonfirmasi melalui data dictionary, tetapi tidak cukup bukti untuk menghapusnya.

### 1.5 Outlier statistik

Metode IQR menghasilkan flag berikut. Flag ini tidak sama dengan data salah.

| Kolom | Batas IQR | Jumlah flag | Interpretasi |
|---|---:|---:|---|
| `Age` | <12,5 atau >24,5 | 51 | Usia 25-26 masih masuk akal |
| `Daily_Usage_Hours` | <-1,4 atau >11,4 | 162 | Penggunaan tinggi, maksimum 14 jam, masih domain-valid |
| `Weekend_Extra_Hours` | <-0,2 atau >3,8 | 10 | Nilai 3,8-4,5 masih masuk akal |
| `Sleep_Duration_Hours` | <3,75 atau >9,75 | 72 | Ekor tidur pendek/panjang, tidak otomatis salah |
| `Sleep_Quality_Score` | <0,5 atau >4,5 | 91 | Semua skor 5 ditandai oleh IQR, padahal valid |
| `Perceived_Stress_Score` | <-4,5 atau >31,5 | 75 | Skor tinggi 32-40 masih berada pada rentang data |
| `Mental_Health_Index` | <46,5 atau >114,5 | 85 | Nilai rendah 32-46 valid dalam skala 0-100 |
| `Academic_Performance_GPA` | <2,42 atau >4,5 | 68 | GPA rendah 1,90-2,41 valid dalam skala 0-4 |

**Keputusan:** tidak ada outlier domain-invalid yang perlu dibuang. IQR tidak dipakai untuk winsorizing atau penghapusan karena akan menghapus segmen substantif, terutama record dengan penggunaan tinggi dan outcome yang lebih buruk. Dashboard sebaiknya menampilkan rentang, median, dan `n`, bukan menyebut record tersebut sebagai error.

### 1.6 Sinyal analitis yang penting

Korelasi Pearson pada pasangan data yang tersedia menunjukkan hubungan yang cukup kuat antara `Daily_Usage_Hours` dan beberapa outcome:

- `Mental_Health_Index`: r = **-0,850**, n = 4.500.
- `Perceived_Stress_Score`: r = **+0,755**, n = 4.454.
- `Sleep_Duration_Hours`: r = **-0,716**, n = 4.500.
- `Academic_Performance_GPA`: r = **-0,710**, n = 4.415.

Sebaliknya, hubungan usia dengan penggunaan harian sangat kecil, r = -0,030. Hubungan yang sangat kuat tersebut adalah alasan utama untuk menambah chart hubungan dan korelasi. Namun ini **bukan bukti kausalitas**. Polanya juga terlihat sangat terstruktur: pada kelompok penggunaan `<3 hours`, 100% record berlabel Beneficial; pada kelompok `10+ hours`, 50,0% Negative dan 48,7% Neutral. Ini dapat merefleksikan konstruksi outcome atau aturan pembentukan data; perlu dijelaskan sebagai keterbatasan, bukan dipresentasikan sebagai efek sebab-akibat.

## 2. Keputusan preprocessing

### 2.1 Keputusan umum

Preprocessing **perlu**, tetapi bersifat ringan dan non-destruktif. Alasan utamanya adalah adanya 131 sel missing pada dua metrik outcome dan belum adanya layer data bersih yang dipakai notebook. Kualitas lain sudah cukup baik sehingga tidak dibutuhkan penghapusan record atau rekayasa nilai yang agresif.

| Masalah | Temuan | Tindakan | Dampak |
|---|---|---|---:|
| Missing `Perceived_Stress_Score` | 46 nilai | Nilai asli dipertahankan sebagai missing; tambah `Perceived_Stress_Score_Is_Missing` | 46 flag True |
| Missing `Academic_Performance_GPA` | 85 nilai | Nilai asli dipertahankan sebagai missing; tambah `Academic_Performance_GPA_Is_Missing` | 85 flag True |
| Duplikat baris | 0 | Tidak ada baris yang dihapus | 0 |
| Duplikat ID | 0 | Tidak ada tindakan | 0 |
| Spasi/kategori tidak konsisten | 0 cell terpengaruh | Skrip tetap melakukan trim secara idempotent | 0 |
| Tipe data | Sudah numerik/kategorikal/boolean | Verifikasi saat dibaca; tidak ada coercion yang mengubah data | 0 |
| Outlier domain-invalid | 0 | Tidak dibuang atau di-winsorize | 0 |
| Kelompok usia | Belum tersedia | Tambah `Age_Group` dengan label 15-17, 18-20, 21-23, 24-26 | 1 kolom |
| Kelompok penggunaan | Belum tersedia | Tambah `Daily_Usage_Category` dengan interval `<3`, `3-<5`, `5-<7`, `7-<10`, `10+` jam | 1 kolom |

Missing tidak diimputasi karena dua kolom tersebut adalah outcome/indikator penting. Chart yang memakai salah satu kolom harus menggunakan complete-case aggregation dan menampilkan `valid_n`. Jika aplikasi kelak membutuhkan angka lengkap untuk model tertentu, buat kolom imputasi terpisah dan jangan menimpa kolom asli.

### 2.2 File yang dihasilkan

- Skrip: `PY/preprocessing.py`.
- Data bersih: `CSV/Social_media_impact_on_life_clean.csv`.
- Skrip selalu membaca dataset asli dan menulis ke file baru. Dataset asli tidak ditulis ulang.
- Skrip idempotent: dijalankan dua kali menghasilkan output yang sama.

### 2.3 Ringkasan sebelum dan sesudah

| Ukuran | Sebelum | Sesudah | Catatan |
|---|---:|---:|---|
| Baris | 4.500 | 4.500 | Tidak ada record dihapus |
| Kolom | 16 | 20 | Tambah 4 kolom helper/flag |
| Missing cells | 131 | 131 | Missing outcome dipertahankan secara eksplisit |
| Baris dengan missing | 131 | 131 | Tidak ada imputasi |
| Duplikat baris | 0 | 0 | Tidak berubah |
| ID unik | 4.500 | 4.500 | Tidak berubah |
| Kategori baru | - | `Age_Group`, `Daily_Usage_Category` | Untuk grouping dashboard |
| Flag missing baru | - | 2 kolom boolean | Memudahkan valid N/missingness |

Verifikasi yang sudah dilakukan:

```text
py -3 PY\preprocessing.py
py -3 -m py_compile PY\preprocessing.py
```

Output berhasil dibuat, dapat dibaca kembali, tidak memiliki ID duplikat, dan hash output sama pada dua kali eksekusi.

## 3. Inventarisasi visualisasi yang ada

Notebook memiliki **11 chart cell**. Label `Keep` di bawah berarti konsep chart tetap dipakai setelah polishing, bukan berarti kode saat ini tidak perlu disentuh.

| # / baris | Jenis chart | Kolom yang dipakai | Insight yang dicoba | Penilaian | Keputusan |
|---|---|---|---|---|---|
| 1 / 35-67 | Point chart dengan agregasi | `Daily_Usage_Hours`, mean `Academic_Performance_GPA`, `Primary_Platform` | Hubungan penggunaan harian dan GPA menurut platform | Pertanyaan berguna, tetapi x tidak diagregasi sementara y di-mean. Ini bukan scatter record-level dan tidak ada judul/count | **Ubah/gabung** dengan #4 |
| 2 / 70-98 | Bar chart horizontal | `Age`, count `Student_ID` | Distribusi usia | Konsep tepat. `Age` sebaiknya nominal/discrete dan sumbu perlu judul | **Keep** dengan perbaikan kecil |
| 3 / 101-131 | Pie/arc | `Device_Type`, valid count `Late_Night_Usage` | Tampaknya ingin membandingkan device dan late-night usage | Karena `Late_Night_Usage` tidak missing, `valid` hanya menghitung record per device. Chart tidak membedakan True vs False dan misleading | **Hapus/ganti** |
| 4 / 134-166 | Scatter/point chart | `Academic_Performance_GPA`, `Daily_Usage_Hours`, warna `Age` | Hubungan penggunaan harian dan GPA | Lebih tepat sebagai scatter record-level, tetapi redundan dengan #1, belum ada trendline, opacity, n, atau judul | **Keep** sebagai chart utama setelah diperbaiki |
| 5 / 169-200 | Pie/arc | `Academic_Level`, count `Student_ID` | Komposisi level akademik | Valid untuk komposisi dengan 3 kategori, tetapi bar chart lebih mudah dibandingkan dan tooltip count duplikat | **Ubah** menjadi bar |
| 6 / 208-239 | Pie/arc | `Primary_Platform`, count `Student_ID` | Komposisi platform utama | Valid untuk profil sampel, tetapi 7 slice sulit dibandingkan dan tidak menjawab dampak | **Ubah** menjadi horizontal bar |
| 7 / 242-270 | Line chart | `Sleep_Quality_Score`, mean `Daily_Usage_Hours` | Apakah penggunaan berbeda menurut kualitas tidur | Line dapat dipakai karena skor 1-5 berurutan. Tambah point, n, judul, dan definisi arah skor | **Keep** dengan perbaikan |
| 8 / 273-305 | Scatter/point chart | `Sleep_Duration_Hours`, `Daily_Usage_Hours`, warna `Age` | Hubungan penggunaan dan durasi tidur | Pertanyaan relevan. 4.500 titik dapat overlap; trendline/opacity diperlukan | **Keep** dengan perbaikan |
| 9 / 308-340 | Scatter/point chart | `Mental_Health_Index`, `Daily_Usage_Hours`, warna `Age` | Hubungan penggunaan dan indeks kesehatan mental | Ini salah satu chart paling penting. Perlu trendline, subtitle korelasi/valid n, dan catatan non-kausal | **Keep** dengan perbaikan |
| 10 / 343-377 | Grouped bar | `Gender`, mean `Daily_Usage_Hours`, `Device_Type` | Perbandingan penggunaan menurut gender dan device | Jenis chart tepat untuk perbandingan. Kelompok kecil perlu n; judul kosong dan skala/uncertainty belum ada | **Keep** dengan perbaikan |
| 11 / 380-413 | Line chart | `Age`, mean `Daily_Usage_Hours`, `Device_Type` | Tren penggunaan menurut usia dan device | Age discrete, sehingga garis menginterpolasi antar kategori dan dapat menyesatkan. Hubungan usia-penggunaan juga sangat kecil, r = -0,030 | **Hapus** dari dashboard utama |

Rekap disposisi konseptual: **6 keep/refine** (#2, #4, #7, #8, #9, #10), **3 ubah/gabung** (#1, #5, #6), dan **2 hapus/ganti** (#3, #11).

Catatan kode tambahan:

- `click = alt.selection_point(on="click")` pada baris 38 dibuat tetapi tidak pernah dipasang ke chart. Saat ini tidak ada interaktivitas yang bekerja.
- Sel kosong pada baris 203-206 tidak memberi nilai analitis.
- Sebagian besar chart tidak memiliki `title` chart. Beberapa tooltip memiliki judul kosong atau count yang sama dua kali.
- Notebook lulus `py_compile`; `marimo check` hanya memberi warning bahwa sel kosong dapat dihapus. Warning tersebut tidak diperbaiki karena notebook asli tidak boleh diubah.

## 4. Yang sebaiknya dihapus atau digabung

1. **Hapus/ganti chart #3.** `valid(Late_Night_Usage)` bukan jumlah late-night True. Ganti dengan bar 100% stacked `Late_Night_Usage` x `Overall_Impact`, atau grouped bar `Device_Type` x proporsi late-night True.
2. **Gabungkan chart #1 dan #4.** Keduanya membahas hubungan `Daily_Usage_Hours` dan `Academic_Performance_GPA`. Pertahankan satu scatter record-level, tambahkan trendline, tooltip, dan filter `Primary_Platform`. Jangan menampilkan dua orientasi chart yang sama.
3. **Gabungkan chart #5 dan #6 di section profil sampel.** Keduanya hanya memberi komposisi. Gunakan dua horizontal bar kecil yang konsisten, atau pilih satu sesuai ruang dashboard. Jangan memakai dua pie dengan warna dan legenda terpisah.
4. **Jangan menampilkan pie chart sebagai default untuk semua kategori.** Pie/arc tetap bisa dipakai untuk 2-3 kategori yang sangat sederhana, tetapi bar chart lebih tepat untuk membandingkan platform, level, atau gender.
5. **Hapus sel kosong baris 203-206 pada versi notebook berikutnya.** Ini bukan chart, tetapi menambah noise saat notebook dieksekusi.

## 5. Yang sebaiknya diperbaiki

### 5.1 Data dan agregasi

- Ubah input notebook pada baris 27-29 agar membaca `Social_media_impact_on_life_clean.csv`.
- Jangan menganggap `mean` sebagai data individual. Pada chart scatter, gunakan field mentah tanpa agregasi, atau nyatakan jelas bahwa titik adalah mean per grup.
- Tambahkan `count()`/`valid_n` pada tooltip dan subtitle, khususnya untuk `Academic_Performance_GPA` dan `Perceived_Stress_Score` yang memiliki missing.
- Tampilkan persentase untuk `Overall_Impact`, bukan hanya count, karena 81,80% record berlabel Beneficial.
- Pakai urutan eksplisit: `Daily_Usage_Category` dari `<3 hours` ke `10+ hours`; `Social_Comparison_Frequency` dari Never ke Always; `Overall_Impact` dari Beneficial, Neutral, Negative.

### 5.2 Visual encoding

- Gunakan warna kategorikal yang konsisten untuk `Primary_Platform`, `Device_Type`, dan `Overall_Impact`. Jangan mengganti palet antar chart tanpa alasan.
- Gunakan warna divergen untuk korelasi negatif/positif dan sequential untuk skor satu arah.
- Untuk scatter dengan 4.500 titik, tambahkan `opacity=0.25-0.45`, ukuran titik kecil, atau gunakan bin/heatmap jika overlap berat.
- Untuk chart #7, gunakan `mark_line(point=True)` dan jelaskan bahwa `Sleep_Quality_Score` adalah ordinal 1-5.
- Untuk chart #10, tampilkan `n` per subgroup. Pertimbangkan confidence interval atau gunakan median/IQR jika distribusi tidak simetris.
- Jika chart usia-penggunaan #11 tetap dibutuhkan sebagai drill-down, gunakan `mark_point()` atau `mark_line(point=True)` dan jangan mengandalkan garis sebagai bukti tren kontinu antar usia. Jangan tampilkan di dashboard utama.

### 5.3 Judul, label, dan narasi

- Setiap chart perlu judul yang menjawab pertanyaan, bukan hanya nama kolom. Contoh: `Penggunaan harian dan indeks kesehatan mental`.
- Tambahkan satuan pada sumbu: jam, skor, atau GPA.
- Hindari tooltip kosong seperti `title=''`; gunakan label yang bisa dipahami pengguna non-BI.
- Beri subtitle singkat untuk definisi: `Rata-rata per kelompok; n menunjukkan jumlah record valid`.
- Tambahkan catatan global: `Hubungan bersifat observasional; korelasi tidak membuktikan sebab-akibat`.

### 5.4 Interaktivitas Altair

- Buat selection/parameter yang benar-benar dipakai dengan `.add_params(selection)`.
- Gunakan filter global untuk `Academic_Level`, `Gender`, `Primary_Platform`, `Device_Type`, `Age_Group`, `Daily_Usage_Category`, dan `Late_Night_Usage`.
- Gunakan linked charts: klik platform pada bar profil untuk memfilter scatter outcome.
- Tambahkan tooltip pada setiap titik/bar dan `selection_point` untuk highlight, bukan hanya deklarasi selection yang tidak dipakai.

Contoh pola interaksi yang lebih berguna:

```python
platform_select = alt.selection_point(fields=["Primary_Platform"], empty="all")

bars = alt.Chart(df).mark_bar().encode(
    x="count():Q",
    y=alt.Y("Primary_Platform:N", sort="-x"),
    color=alt.condition(platform_select, "Primary_Platform:N", alt.value("#D9DEE7")),
).add_params(platform_select)

scatter = alt.Chart(df).transform_filter(platform_select).mark_circle(opacity=0.35).encode(
    x="Daily_Usage_Hours:Q",
    y="Mental_Health_Index:Q",
    tooltip=["Student_ID:N", "Daily_Usage_Hours:Q", "Mental_Health_Index:Q"],
)
```

## 6. Yang sebaiknya ditambah

Prioritas di bawah ini adalah rekomendasi analisis tambahan. Semuanya tidak harus tampil sekaligus; mulai dari item High.

Rekap tambahan: **7 konsep visualisasi/analisis chart baru** dan **1 blok KPI**.

Contoh snippet memakai asumsi `df` adalah pandas DataFrame agar ringkas. Notebook saat ini memakai Polars; gunakan `clean_df.to_pandas()` untuk snippet yang memerlukan `pd.DataFrame`/`.corr()`, atau terjemahkan operasi tersebut ke padanan Polars.

### High 1 - KPI dan coverage data

- **Pertanyaan:** Berapa banyak record yang dianalisis, berapa rata-rata penggunaan, dan berapa valid `n` untuk outcome?
- **Chart:** KPI cards/text, bukan chart kompleks.
- **Kolom:** `Student_ID`, `Daily_Usage_Hours`, `Sleep_Duration_Hours`, `Mental_Health_Index`, `Academic_Performance_GPA`, `Overall_Impact`, flag missing.
- **Contoh Altair:**

```python
kpi = pd.DataFrame({
    "metric": ["Record", "Mean daily usage", "Mean sleep", "Beneficial share"],
    "label": ["4,500", "5.30 h", "6.70 h", "81.8%"],
})

alt.Chart(kpi).mark_text(size=24, align="left").encode(
    y=alt.Y("metric:N", axis=None), text="label:N"
)
```

KPI outcome harus menampilkan `valid_n`, misalnya `GPA mean = 3,43 (n=4.415)`, bukan menyiratkan semua 4.500 record terisi.

### High 2 - Distribusi variabel utama

- **Pertanyaan:** Seperti apa distribusi penggunaan harian, durasi tidur, kesehatan mental, dan GPA sebelum dibandingkan antar segmen?
- **Chart:** Histogram atau density ringan; gunakan beberapa chart kecil dengan skala yang sesuai.
- **Kolom:** `Daily_Usage_Hours`, `Sleep_Duration_Hours`, `Mental_Health_Index`, `Academic_Performance_GPA`.
- **Contoh Altair:**

```python
usage_hist = alt.Chart(df).mark_bar().encode(
    x=alt.X("Daily_Usage_Hours:Q", bin=alt.Bin(maxbins=20), title="Daily usage (hours)"),
    y=alt.Y("count():Q", title="Record count"),
    tooltip=[alt.Tooltip("count():Q", title="n")],
)
```

### High 3 - Dampak menurut kelompok penggunaan dan late-night

- **Pertanyaan:** Bagaimana komposisi `Overall_Impact` berubah menurut band penggunaan dan penggunaan larut malam?
- **Chart:** 100% stacked bar; gunakan dua panel, satu untuk `Daily_Usage_Category` dan satu untuk `Late_Night_Usage`.
- **Kolom:** `Daily_Usage_Category`, `Late_Night_Usage`, `Overall_Impact`.
- **Contoh Altair:**

```python
usage_order = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
impact_order = ["Beneficial", "Neutral", "Negative"]

impact_by_usage = alt.Chart(df).mark_bar().encode(
    x=alt.X("Daily_Usage_Category:N", sort=usage_order, title="Daily usage"),
    y=alt.Y("count():Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
    color=alt.Color("Overall_Impact:N", sort=impact_order, title="Overall impact"),
    tooltip=["Daily_Usage_Category:N", "Overall_Impact:N", alt.Tooltip("count():Q", title="n")],
)
```

### High 4 - Heatmap korelasi

- **Pertanyaan:** Variabel numerik mana yang bergerak bersama dan outcome mana yang paling terkait dengan penggunaan?
- **Chart:** Correlation heatmap dengan skala -1 sampai +1.
- **Kolom:** `Age`, `Daily_Usage_Hours`, `Weekend_Extra_Hours`, `Sleep_Duration_Hours`, `Sleep_Quality_Score`, `Perceived_Stress_Score`, `Mental_Health_Index`, `Academic_Performance_GPA`.
- **Contoh Altair:**

```python
numeric_cols = ["Age", "Daily_Usage_Hours", "Weekend_Extra_Hours",
                "Sleep_Duration_Hours", "Sleep_Quality_Score",
                "Perceived_Stress_Score", "Mental_Health_Index",
                "Academic_Performance_GPA"]
corr = (df[numeric_cols].corr().rename_axis("row").reset_index()
        .melt("row", var_name="column", value_name="r"))

alt.Chart(corr).mark_rect().encode(
    x="column:N", y="row:N",
    color=alt.Color("r:Q", scale=alt.Scale(domain=[-1, 1], scheme="redblue")),
    tooltip=["row:N", "column:N", alt.Tooltip("r:Q", format=".2f")],
)
```

### High 5 - Distribusi outcome menurut band penggunaan

- **Pertanyaan:** Apakah median dan sebaran outcome berbeda antar tingkat penggunaan, bukan hanya berbeda pada rata-rata?
- **Chart:** Boxplot atau violin plot untuk `Mental_Health_Index`, `Sleep_Duration_Hours`, dan `Academic_Performance_GPA`; gunakan panel terpisah karena skala berbeda.
- **Kolom:** `Daily_Usage_Category` dan outcome numerik.
- **Contoh Altair:**

```python
mental_box = alt.Chart(df).mark_boxplot(size=24).encode(
    x=alt.X("Daily_Usage_Category:N", sort=usage_order, title="Daily usage"),
    y=alt.Y("Mental_Health_Index:Q", title="Mental health index"),
    tooltip=["Daily_Usage_Category:N"],
)
```

### Medium 1 - Outcome menurut platform, usia, dan gender

- **Pertanyaan:** Apakah perbedaan outcome tetap terlihat saat data dikelompokkan menurut platform, `Age_Group`, atau `Gender`?
- **Chart:** Horizontal bar/dot plot untuk mean atau median outcome, plus 100% stacked bar untuk `Overall_Impact`; tampilkan `n`.
- **Kolom:** `Primary_Platform`, `Age_Group`, `Gender`, `Overall_Impact`, `Mental_Health_Index`, `Academic_Performance_GPA`.
- **Contoh Altair:**

```python
platform_impact = alt.Chart(df).mark_bar().encode(
    y=alt.Y("Primary_Platform:N", sort="-x", title="Platform"),
    x=alt.X("count():Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
    color=alt.Color("Overall_Impact:N", sort=impact_order),
    tooltip=["Primary_Platform:N", "Overall_Impact:N", alt.Tooltip("count():Q", title="n")],
)
```

### Medium 2 - Social comparison dan outcome

- **Pertanyaan:** Apakah frekuensi social comparison berasosiasi dengan stress, mental health, atau `Overall_Impact`?
- **Chart:** Boxplot stress/mental health menurut kategori ordinal, ditambah bar share `Overall_Impact`.
- **Kolom:** `Social_Comparison_Frequency`, `Perceived_Stress_Score`, `Mental_Health_Index`, `Overall_Impact`.
- **Contoh Altair:**

```python
comparison_order = ["Never", "Rarely", "Sometimes", "Frequently", "Always"]

stress_by_comparison = alt.Chart(df).mark_boxplot().encode(
    x=alt.X("Social_Comparison_Frequency:N", sort=comparison_order, title="Social comparison"),
    y=alt.Y("Perceived_Stress_Score:Q", title="Perceived stress"),
)
```

### Low - Weekend extra hours

- **Pertanyaan:** Apakah `Weekend_Extra_Hours` memberi informasi tambahan di luar penggunaan harian?
- **Chart:** Histogram dan scatter ringan terhadap outcome; jangan memprioritaskan jika hubungan tetap mendekati nol.
- **Kolom:** `Weekend_Extra_Hours`, `Daily_Usage_Hours`, `Overall_Impact`, `Mental_Health_Index`.
- **Contoh Altair:**

```python
weekend_hist = alt.Chart(df).mark_bar().encode(
    x=alt.X("Weekend_Extra_Hours:Q", bin=alt.Bin(step=0.5), title="Weekend extra hours"),
    y=alt.Y("count():Q", title="Record count"),
)
```

## 7. Usulan layout dashboard

Urutan dari atas ke bawah:

1. **Header dan definisi**
   - Judul dashboard, sumber data, jumlah record, periode data jika tersedia.
   - Catatan bahwa data bersifat observasional dan korelasi bukan kausalitas.

2. **Filter global**
   - `Age_Group`, `Gender`, `Academic_Level`, `Primary_Platform`, `Device_Type`, `Daily_Usage_Category`, `Late_Night_Usage`.
   - Sediakan tombol reset filter.

3. **KPI dan coverage**
   - Total record.
   - Mean/median daily usage.
   - Mean sleep duration.
   - Mean mental health index.
   - Mean GPA dengan valid `n`.
   - Share `Overall_Impact`.
   - Missing rate untuk stress dan GPA.

4. **Profil sampel**
   - Horizontal bar untuk age group, gender, academic level, platform, dan device.
   - Jangan menampilkan semua sebagai pie.

5. **Pola penggunaan**
   - Histogram daily usage.
   - Distribusi weekend extra hours bila diperlukan.
   - Share `Late_Night_Usage`.

6. **Hubungan penggunaan dengan outcome**
   - Scatter/trendline daily usage vs mental health sebagai visual utama.
   - Scatter/trendline daily usage vs sleep duration.
   - Scatter/trendline daily usage vs GPA.
   - Tooltip berisi ID, nilai mentah, platform, age group, dan status late-night.

7. **Outcome menurut segmen**
   - Boxplot outcome menurut usage category.
   - 100% stacked impact menurut usage category dan late-night.
   - Perbandingan platform/age group/gender dengan `n`.

8. **Korelasi dan catatan interpretasi**
   - Heatmap korelasi.
   - Catatan missing, ukuran subgroup kecil, potensi bias survei, dan batasan kausalitas.

## 8. Catatan kesiapan pindah ke web Laravel

### 8.1 Chart yang mudah diekspor

Chart berikut relatif mudah diekspor ke Vega-Lite JSON karena encodings-nya deklaratif:

- Bar dan normalized stacked bar.
- Point/scatter dengan tooltip dan selection.
- Line/point untuk kategori ordinal.
- Boxplot.
- Rect heatmap.
- Layered chart point + regression line.
- KPI text sederhana.

Gunakan `chart.to_dict()` atau `chart.to_json()` untuk mengambil spec. Namun `to_json()` yang memakai DataFrame langsung dapat menyematkan seluruh 4.500 baris ke dalam spec. Untuk web, lebih baik:

1. Bangun spec Vega-Lite yang hanya berisi encoding dan parameter.
2. Kirim data agregat dari Laravel API melalui `data.url` atau `data.values` yang kecil.
3. Gunakan `vega-embed` di Blade/frontend untuk merender spec.
4. Simpan palet, urutan kategori, definisi metric, dan filter di satu konfigurasi agar hasil Python dan web konsisten.

Pie/arc juga dapat diekspor, tetapi tidak menjadi prioritas karena bar lebih mudah dibandingkan dan lebih jelas untuk kategori platform/level.

### 8.2 Endpoint API yang disarankan

Semua endpoint sebaiknya mendukung filter yang sama dan mengembalikan `n` serta `valid_n`.

- `GET /api/social-media/options`
  - Daftar kategori dan urutannya untuk filter: platform, device, gender, academic level, age group, usage category, impact.
- `GET /api/social-media/summary`
  - `n`, median/mean usage, sleep, stress, mental health, GPA, share impact, missing counts.
- `GET /api/social-media/distributions?metric=daily_usage`
  - Bin, count, persentase, dan batas bin.
- `GET /api/social-media/segments?dimension=platform&metric=mental_health`
  - Mean, median, valid `n`, dan jika memungkinkan confidence interval.
- `GET /api/social-media/impact-by?dimension=usage_category`
  - Count dan proporsi `Overall_Impact` per segmen.
- `GET /api/social-media/relationships?x=daily_usage&y=mental_health`
  - Data titik terfilter atau data bin, korelasi, valid `n`, dan parameter trendline.
- `GET /api/social-media/correlation-matrix`
  - Matriks korelasi dan `n` pasangan untuk setiap pasangan variabel.
- `GET /api/social-media/quality`
  - Missing rate, duplicate count, rentang valid, dan tanggal refresh jika pipeline sudah memiliki metadata.

Default API sebaiknya mengembalikan agregat, bukan semua record. `Student_ID` tidak diperlukan untuk chatbot dan sebaiknya tidak dikirim ke model.

### 8.3 Ringkasan statistik untuk chatbot OpenAI

Chatbot sebaiknya menerima hasil query terstruktur dari backend, bukan pertanyaan mentah saja. Paket konteks minimal:

```json
{
  "filters": {"platform": "TikTok", "age_group": "18-20"},
  "n": 1226,
  "valid_n": {"stress": 1214, "gpa": 1197},
  "missing": {"stress": 12, "gpa": 29},
  "summary": {"daily_usage_mean": 5.33, "mental_health_mean": 79.85},
  "group_comparison": [],
  "correlations": [],
  "limitations": ["observational", "self-reported measures may be biased"]
}
```

Fungsi/tool backend yang berguna:

- `get_summary(filters)` untuk KPI dan valid `n`.
- `compare_segments(dimension, metric, filters)` untuk platform/gender/age group.
- `get_relationship(x, y, filters)` untuk korelasi dan ringkasan scatter.
- `get_impact_distribution(dimension, filters)` untuk count dan persentase outcome.
- `get_data_dictionary()` untuk menjelaskan definisi kolom dan batas skor.

Prompt sistem chatbot harus mewajibkan:

- Mengutip `n`/`valid_n` saat membandingkan grup.
- Menyebutkan bahwa korelasi bukan kausalitas.
- Tidak menyimpulkan efek kesehatan klinis dari `Mental_Health_Index`.
- Tidak mengarang angka di luar context JSON.
- Mengakui ketika subgroup kecil atau missing cukup besar.

API key OpenAI tetap berada di backend Laravel melalui `.env`, bukan di browser.

## 9. Bagian notebook yang perlu diarahkan ke data bersih

Notebook tidak diubah. Setelah pemilik proyek siap mengedit versi baru, arahkan bagian berikut:

| Bagian notebook | Baris | Arah perubahan |
|---|---:|---|
| Sel pembacaan data | 25-32 | Ganti nama file menjadi `Social_media_impact_on_life_clean.csv`; tetap gunakan path relatif dari `PY` |
| Chart penggunaan vs GPA agregat | 35-67 | Jika dipertahankan, jelaskan agregasi; rekomendasi utama adalah gabungkan dengan chart #4 dan gunakan scatter record-level |
| Distribusi usia | 70-98 | Tetap gunakan data bersih; ubah `Age` menjadi kategori discrete dan tambahkan judul/sumbu |
| Chart device/late-night | 101-131 | Data bersih saja tidak memperbaiki semantik; rewrite encoding agar membedakan True/False atau impact share |
| Scatter GPA vs usage | 134-166 | Gunakan data bersih, opacity/trendline, tooltip, dan valid `n` |
| Pie academic level | 169-200 | Arahkan ke data bersih, lalu ubah ke horizontal bar |
| Pie platform | 208-239 | Arahkan ke data bersih, lalu ubah ke horizontal bar |
| Line sleep quality vs usage | 242-270 | Gunakan data bersih, point=True, urutan skor 1-5, dan n |
| Scatter sleep duration vs usage | 273-305 | Gunakan data bersih, opacity/trendline, dan tooltip |
| Scatter mental health vs usage | 308-340 | Gunakan data bersih; jadikan visual utama dengan trendline dan catatan non-kausal |
| Bar gender/device | 343-377 | Gunakan data bersih; tambah judul, n, dan pertimbangkan uncertainty |
| Line age/device | 380-413 | Gunakan `Age_Group` atau point/line dengan n; hindari interpolasi yang tidak perlu |
| Selection yang belum dipakai | 35-39 | Pasang selection dengan `.add_params()` dan `.transform_filter()`, atau hapus pada versi berikutnya |
| Sel kosong | 203-206 | Hapus pada versi notebook berikutnya |

## Asumsi dan batasan audit

- Profiling dilakukan pada isi CSV yang tersedia saat audit, bukan metadata Kaggle di luar file.
- Tidak ada tanggal pengambilan data atau informasi sampling pada CSV. Karena itu, audit tidak dapat menilai representativeness, periode survei, atau perubahan perilaku dari waktu ke waktu.
- Label `Overall_Impact` diperlakukan sebagai outcome yang sudah tersedia, bukan label yang dibuat ulang oleh audit.
- `Age_Group` dan `Daily_Usage_Category` adalah helper untuk dashboard. Analisis inferensial tetap sebaiknya menggunakan nilai numerik mentah dan melaporkan pilihan bin.
- Nilai `Perceived_Stress_Score` dan `Academic_Performance_GPA` yang missing tidak diganti. Pengguna dashboard harus melihat valid `n` pada setiap statistik.

