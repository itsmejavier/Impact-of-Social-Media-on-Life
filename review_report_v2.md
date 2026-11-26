# Review Ulang (Ronde 2) Dashboard Impact of Social Media on Life

Tanggal review: **5 November 2026**  
Basis pemeriksaan: `sessions-history.md`, `audit_report.md`, `review_report.md`, dataset bersih, `preprocessing.py`, notebook terbaru, seluruh JSON, serta pemeriksaan Git read-only.

> **Batasan dan asumsi.** File existing tidak diubah. Saya menjalankan pembacaan, profiling, parsing JSON, `py_compile`, dan `marimo check` secara read-only. Saya tidak menjalankan notebook secara penuh karena notebook menulis ulang 14 file JSON saat dieksekusi. Karena itu, sinkronisasi JSON dinilai dari struktur file, timestamp, nama target, dan isi compiled spec; render frontend `vega-embed` belum diuji.

## 1. Ringkasan kondisi notebook dan JSON sekarang

### 1.1 Notebook

Notebook terbaru memiliki **23 cell**, termasuk 4 cell comment-only, dan panjangnya 1.158 baris. Terdapat 14 fungsi chart yang aktif serta 1 cell KPI.

Perbaikan ronde 2 yang terlihat dari kode:

- Kedua jalur pembacaan data, pandas dan Polars, sekarang membaca `Social_media_impact_on_life_clean.csv` pada baris 29-38.
- Notebook menambahkan kolom runtime `Sleep_Quality_Category` pada baris 39-65. Ini tidak menduplikasi kolom preprocessing karena `preprocessing.py` tidak membuat kolom tersebut.
- Tiga scatter utama kini memiliki polynomial regression orde 3 pada baris 194-204, 499-509, dan 585-595.
- Chart `academic_and_platform_comp()` hanya mempertahankan grouped bar platform x academic level. Chart kedua yang sebelumnya redundan dikomentari pada baris 281-294.
- `daily_usage_to_gender_and_device()` menambahkan confidence interval error bar pada baris 670-685.
- `impact_by_usage()` dan `platform_impact()` sekarang menghitung `Count`, `Total`, dan `Percentage` melalui transform Altair pada baris 876-896 dan 1027-1051.
- Histogram menghapus warna berbasis count dan memakai warna konstan pada baris 832-839 dan 1120-1127.
- Tinggi `impact_by_usage`, `mental_box`, `platform_impact`, dan `stress_by_comparison` dinaikkan menjadi 300 pada baris 898-900, 992-994, 1053-1055, dan 1086-1088.

Hal yang masih terlihat belum dikerjakan:

- KPI masih hardcoded pada baris 808-823.
- Tidak ada `mo.stat`, `mo.hstack`, `valid_n`, `subtitle`, atau judul chart melalui `.properties(title=...)`.
- Tidak ada filter global. Semua selection masih lokal pada chart/composite chart masing-masing.
- Tidak ada penggunaan aktif `Late_Night_Usage` atau `Age_Group`; kemunculan `Late_Night_Usage` pada baris 118-120 hanya berada di kode lama yang dikomentari.
- Titik scatter belum diberi `opacity` atau ukuran eksplisit untuk mengatasi overplotting.
- Chart usia-device tetap menggunakan `mark_line()` pada baris 742-750.
- Heatmap memang sekarang membaca clean CSV, tetapi belum menyertakan pairwise `n`.

### 1.2 Data bersih

Hasil hitung ulang dari `CSV/Social_media_impact_on_life_clean.csv`:

| Pemeriksaan | Hasil |
|---|---:|
| Baris x kolom | 4.500 x 20 |
| Missing cells | 131 |
| Baris dengan missing | 131 |
| Duplikat baris | 0 |
| Duplikat `Student_ID` | 0 |
| Missing `Perceived_Stress_Score` | 46 |
| Valid `Perceived_Stress_Score` | 4.454 |
| Missing `Academic_Performance_GPA` | 85 |
| Valid `Academic_Performance_GPA` | 4.415 |
| Mean `Daily_Usage_Hours` | 5,2959 jam |
| Mean `Sleep_Duration_Hours` | 6,7013 jam |
| Mean `Perceived_Stress_Score` | 13,5121; valid n=4.454 |
| Mean `Mental_Health_Index` | 79,8731 |
| Mean `Academic_Performance_GPA` | 3,4293; valid n=4.415 |
| `Overall_Impact = Beneficial` | 3.681 / 4.500 = 81,8% |
| `Late_Night_Usage = True` | 2.644 / 4.500 = 58,8% |

Korelasi Pearson yang dihitung ulang dari data bersih:

- `Daily_Usage_Hours` dengan `Mental_Health_Index`: **r = -0,8499**, n=4.500.
- `Daily_Usage_Hours` dengan `Sleep_Duration_Hours`: **r = -0,7159**, n=4.500.
- `Daily_Usage_Hours` dengan `Perceived_Stress_Score`: **r = +0,7545**, n=4.454.
- `Daily_Usage_Hours` dengan `Academic_Performance_GPA`: **r = -0,7101**, n=4.415.
- `Age` dengan `Daily_Usage_Hours`: **r = -0,0296**.

Pola `Late_Night_Usage` juga substantif: share Beneficial adalah 92,13% untuk `False` dan 74,55% untuk `True`; tetapi ini tetap asosiasi observasional, bukan bukti bahwa late-night usage menyebabkan outcome tersebut.

### 1.3 JSON

Folder JSON berisi **14 file**, semua memiliki pasangan nama yang ditulis oleh notebook. Sebanyak 13 file menyematkan 4.500 record; `corr_chart.json` menyematkan 64 sel korelasi. Total ukuran folder saat ini sekitar **52,46 MB**. Ini lebih besar daripada sekitar 49,70 MB yang dilaporkan pada ronde 1, sehingga masalah portabilitas belum selesai dan ukuran artefak justru membesar.

Semua file masih menggunakan schema compiled:

```text
https://vega.github.io/schema/vega/v6.json
```

Tidak ada file yang memakai `data.url`. Dua file, `usage_hist.json` dan `weekend_hist.json`, masih tidak dapat didekode sebagai UTF-8 dan baru dapat diparse sebagai CP1252. Dua belas file lain dapat didekode sebagai UTF-8.

## 2. Tabel status tindak lanjut ronde 1

Status di bawah menilai rekomendasi yang dapat diverifikasi dari kode/artefak. `SELESAI SEBAGIAN` berarti inti perbaikan sudah ada, tetapi denominator, interaksi, narasi, atau cakupannya belum lengkap. Item `C-*` adalah perubahan atas inisiatif pemilik, bukan kewajiban yang tertulis persis di ronde 1.

### 2.1 Temuan dan saran audit/review

| ID | Temuan/saran | Prioritas | Status | Catatan berbasis kode terbaru |
|---|---|---|---|---|
| H-01 | Semua chart memakai data bersih | High | **SELESAI** | pandas dan Polars sama-sama membaca clean CSV pada baris 29-38. Tidak ada string aktif `Social_media_impact_on_life.csv` di notebook. |
| H-02 | KPI harus dihitung dari dataframe dan memuat valid n | High | **BELUM** | KPI tetap berupa string hardcoded `4,500`, `5.30 h`, `6.70 h`, `81.8%` pada baris 808-810. Tidak ada stress/GPA valid n. |
| H-03 | KPI harus tampil sebagai card yang terbaca | High | **BELUM** | Cell masih `mark_text`; field `metric` hanya dipakai sebagai sumbu dengan `axis=None` pada baris 813-814. Tidak ada `mo.stat` atau `mo.hstack`. |
| H-04 | KPI dan semua chart harus mengikuti filter global | High | **BELUM** | Tidak ada state filter bersama. Selection `brush`, `nearest`, hover, dan legend dibuat per chart. |
| H-05 | Scatter diberi trendline, opacity, dan valid n | High | **SELESAI SEBAGIAN** | Polynomial orde 3 sudah ditambahkan pada baris 194-204, 499-509, 585-595. Namun titik tidak memiliki opacity/size eksplisit, valid n tidak tampil, dan metode orde 3 tidak diberi alasan. |
| H-06 | Tambahkan analisis `Late_Night_Usage` x `Overall_Impact` | High | **BELUM** | Tidak ada referensi aktif `Late_Night_Usage` pada chart. `impact_by_usage()` hanya memakai `Daily_Usage_Category`. |
| H-07 | Tambahkan judul naratif, subtitle, dan catatan non-kausal | High | **BELUM** | Search kode tidak menemukan `subtitle=` atau `.properties(title=...)`; JSON juga tidak memiliki root `title`/`description`. |
| H-08 | Pisahkan source spec dari data untuk web | High | **BELUM** | Semua JSON masih memakai `data.values`; tidak ada `data.url`. |
| H-09 | Tambahkan distribusi variabel utama | High | **SELESAI SEBAGIAN** | Histogram daily usage dan weekend ada; boxplot mental health ada. Distribusi sleep duration, stress, dan GPA belum lengkap. |
| H-10 | Impact menurut usage dan late-night | High | **SELESAI SEBAGIAN** | Impact menurut usage sudah memiliki count dan percentage pada baris 876-896. Panel late-night belum ada. |
| H-11 | Heatmap korelasi | High | **SELESAI** | `corr_chart()` sekarang memakai pandas clean CSV melalui cell baris 28-32; heatmap 8 x 8 dan skala -1 sampai +1 tersedia pada baris 924-978. Pairwise n masih merupakan gap terpisah. |
| M-01 | Boxplot outcome menurut usage band | Medium | **SELESAI SEBAGIAN** | `mental_box()` ada dan tingginya sudah 300 pada baris 984-1004. Outcome sleep, stress, dan GPA belum dibuat sebagai panel sejenis. |
| M-02 | Outcome menurut platform, age group, dan gender | Medium | **SELESAI SEBAGIAN** | `platform_impact()` membandingkan komposisi impact; gender/device membandingkan usage. Belum ada mean/median outcome menurut platform, `Age_Group`, dan gender secara konsisten. `Age_Group` bahkan tidak dipakai aktif. |
| M-03 | Social comparison x stress/mental health/impact | Medium | **SELESAI SEBAGIAN** | Boxplot stress menurut urutan ordinal ada pada baris 1079-1098. Mental health dan `Overall_Impact` belum ditambahkan, dan valid n tidak terlihat. |
| M-04 | Chart age-usage dipindah ke drill-down atau dihapus dari main dashboard | Medium | **BELUM** | `daily_usage_to_age_and_device()` tetap aktif dan masih memakai `mark_line()` pada baris 742-750. Tidak ada konsep main/drill-down di notebook. |
| M-05 | Tampilkan n dan uncertainty/CI pada subgroup | Medium | **SELESAI SEBAGIAN** | CI error bar sudah ditambahkan untuk mean daily usage gender x device pada baris 670-685. Tidak ada n; error bar belum mengikuti opacity selection; chart lain tetap tanpa uncertainty. |
| M-06 | Gunakan warna semantik untuk `Overall_Impact` | Medium | **SELESAI SEBAGIAN** | `reds` diganti `tableau10` pada impact charts. Ini menghindari sequential encoding, tetapi belum menetapkan domain semantik Beneficial=hijau, Neutral=abu-abu, Negative=merah. |
| M-07 | Urutan kategori, label, dan satuan eksplisit | Medium | **SELESAI SEBAGIAN** | `usage_order`, `impact_order`, dan `comparison_order` dipakai. Axis label cukup banyak, tetapi judul chart, subtitle, dan beberapa label count masih belum jelas. |
| M-08 | Heatmap menampilkan pairwise valid n | Medium | **BELUM** | `corr_chart()` hanya membuat `r` melalui `DataFrame.corr()` pada baris 941-942; tidak ada matriks n pasangan. |
| L-01 | Distribusi usia tetap tersedia | Low | **BELUM** | Cell usia pada baris 71-105 hanya komentar. Tidak ada chart `Age` atau `Age_Group` aktif. |
| L-02 | Hapus cell comment-only | Low | **BELUM** | `marimo check` masih memberi 4 warning pada baris 71, 108, 329, dan 363. |
| L-03 | Hapus encoding warna yang menduplikasi count dan perbaiki tinggi chart | Low | **SELESAI** | Histogram memakai warna konstan; impact/platform/boxplot/stress dinaikkan menjadi 300. |
| L-04 | Normalisasi seluruh JSON ke UTF-8 | Low | **BELUM** | `usage_hist.json` dan `weekend_hist.json` masih CP1252. |
| L-05 | Ekspor source Vega-Lite, bukan compiled Vega v6 | Low | **BELUM** | Notebook tetap memanggil `.to_json(format='vega')` pada 14 fungsi. Semua root schema masih Vega v6. |
| L-06 | Siapkan endpoint API dan context chatbot | Low | **BELUM** | Baru berupa rancangan di laporan; belum ada endpoint Laravel atau kontrak JSON di proyek. |
| L-07 | Layout final dan pemisahan main dashboard/drill-down | Low | **BELUM** | Notebook masih berupa rangkaian cell output; belum ada filter/layout final yang dapat diverifikasi. |
| R-01 | Ukuran artefak JSON tidak membesar | Low | **REGRESI** | Dibanding angka ronde 1 sekitar 49,70 MB, folder sekarang sekitar 52,46 MB. 13 file tetap membawa 4.500 record dan runtime menambah `Sleep_Quality_Category` ke data tertanam. |

### 2.2 Perubahan inisiatif pemilik

| ID | Perubahan | Status evaluasi | Penilaian |
|---|---|---|---|
| C-01 | Menambah `Sleep_Quality_Category` melalui `with_columns` | **SELESAI SEBAGIAN** | Berguna untuk tooltip chart sleep quality dan tidak menduplikasi preprocessing. Sebaiknya dipindahkan ke layer data bersih bila akan dipakai konsisten di Laravel. |
| C-02 | Polynomial regression orde 3 pada tiga scatter | **SELESAI SEBAGIAN** | Secara teknis masuk ke JSON sebagai transform regression. Namun orde 3 arbitrer dan dapat membuat kurva tampak lebih ilmiah daripada dasar analisisnya. Linear atau LOESS dengan catatan metodologi lebih mudah dijelaskan. |
| C-03 | Confidence interval error bar gender x device | **SELESAI SEBAGIAN** | CI mean dihitung oleh Altair dan muncul di JSON sebagai `ci0`, `ci1`, dan `mean`. Namun selection tidak dipasang pada error bar, sehingga error bar tidak ikut diredupkan ketika legend dipilih. |
| C-04 | Transform aggregate/joinaggregate untuk count, percentage, dan sorting platform | **SELESAI** | Perubahan memperbaiki tooltip dan sorting `Total`; struktur transform pada JSON mengonfirmasi implementasinya. Tetap perlu warna semantik dan n global. |
| C-05 | Menghapus panel academic level kedua yang redundan | **SELESAI** | Keputusan ini lebih baik daripada mempertahankan dua panel yang mengulang informasi. Chart aktif sekarang hanya grouped bar platform x academic level pada baris 258-279. |
| C-06 | Mengganti warna histogram menjadi warna konstan | **SELESAI** | Menghapus encoding count yang redundan sehingga tinggi bar menjadi satu-satunya encoding kuantitas. |

**Rekap status seluruh item di atas:** **SELESAI = 6**, **SELESAI SEBAGIAN = 12**, **BELUM = 14**, **REGRESI = 1**. Hitungan ini mencakup item tindak lanjut dan enam perubahan inisiatif pemilik.

## 3. Hasil verifikasi teknis

### 3.1 Pemeriksaan executable dan kualitas data

| Pemeriksaan | Hasil | Interpretasi |
|---|---|---|
| `py_compile` notebook | **OK** | Tidak ada syntax error pada notebook terbaru. |
| `py_compile` preprocessing | **OK** | Skrip preprocessing tetap dapat dikompilasi. |
| `marimo check` | **4 warning, 0 error** | Warning `empty-cells` pada baris 71, 108, 329, dan 363. Keempatnya berisi komentar/kode lama. |
| Profiling clean CSV | 4.500 x 20; 0 duplikat baris; 0 duplikat ID | Data bersih dapat dipakai sebagai sumber dashboard. |
| Missing outcome | stress 46; GPA 85 | Complete-case tetap diperlukan untuk statistik outcome. |
| Sumber raw CSV aktif di notebook | 0 occurrence aktif | Temuan sumber data ronde 1 sudah diperbaiki. |
| Sumber clean CSV | 2 pembacaan, pandas dan Polars | Konsisten secara file sumber. |
| Logika cleaning ganda | Tidak ditemukan | `with_columns` hanya membuat `Sleep_Quality_Category`; `Daily_Usage_Category` dan flag missing sudah berasal dari preprocessing. |
| Target ekspor JSON | 14 `to_json` dan 14 `open` | Semua chart aktif mempunyai mekanisme ekspor. |

Perlu dibedakan antara **sumber sudah bersih** dan **KPI sudah dinamis**. Sumber data sudah benar, tetapi KPI masih tidak membaca dataframe.

### 3.2 Hitung ulang KPI dan perbandingan dengan tampilan

Cell KPI terbaru hanya memiliki dependency `alt` dan `pl` pada baris 807 dan tidak memiliki dependency dataframe. Nilai ditulis langsung pada baris 809-810.

| KPI | Nilai di notebook | Hitung ulang dari clean CSV | Status angka | Masalah coverage |
|---|---:|---:|---|---|
| Record | 4.500 | 4.500 | Benar | Tidak dinamis |
| Mean daily usage | 5,30 jam | 5,2959 jam | Benar setelah pembulatan | Tidak ada n, meski n=4.500 |
| Mean sleep | 6,70 jam | 6,7013 jam | Benar setelah pembulatan | Tidak ada n, meski n=4.500 |
| Beneficial share | 81,8% | 3.681 / 4.500 = 81,8% | Benar | Tidak menunjukkan Neutral/Negative |
| Mean stress | Tidak ditampilkan | 13,5121; valid n=4.454 | Tidak ada | Missing 46 tidak terlihat |
| Mean GPA | Tidak ditampilkan | 3,4293; valid n=4.415 | Tidak ada | Missing 85 tidak terlihat |
| Mean mental health | Tidak ditampilkan | 79,8731; n=4.500 | Tidak ada | Outcome penting tidak masuk KPI |

Jadi, **angka KPI yang tersedia masih benar untuk snapshot data sekarang**, tetapi implementasinya belum dapat disebut KPI analitis. Saat data berubah atau pengguna memilih segmen, angka tidak akan berubah. Tidak ada filter saat ini yang dapat memicu perubahan KPI.

Contoh rancangan minimal yang seharusnya dipakai pada revisi berikutnya:

```python
@app.cell
def _(mo, pl, filtered_df):
    n = filtered_df.height
    stress_n = filtered_df.select(pl.col("Perceived_Stress_Score").count()).item()
    gpa_n = filtered_df.select(pl.col("Academic_Performance_GPA").count()).item()

    def fmt_mean(column, valid_n):
        value = filtered_df.select(pl.col(column).mean()).item()
        return "n.a." if valid_n == 0 or value is None else f"{value:.2f}"

    return mo.hstack([
        mo.stat(f"{n:,}", "Record", "Populasi setelah filter", bordered=True),
        mo.stat(f"{fmt_mean('Daily_Usage_Hours', n)} jam",
                "Daily usage", f"n={n:,}", bordered=True),
        mo.stat(f"{fmt_mean('Perceived_Stress_Score', stress_n)}",
                "Stress", f"valid n={stress_n:,}; missing={n-stress_n:,}", bordered=True),
        mo.stat(f"{fmt_mean('Academic_Performance_GPA', gpa_n)}",
                "GPA", f"valid n={gpa_n:,}; missing={n-gpa_n:,}", bordered=True),
    ], justify="start", gap=1, wrap=True)
```

Pada cell import, `mo` harus dikembalikan sebagai dependency atau di-import pada cell KPI. Untuk filter global, `filtered_df` harus menjadi sumber KPI dan chart yang sama.

### 3.3 Verifikasi filter dan interaktivitas

Interaksi sudah lebih banyak daripada ronde 1, tetapi masih **lokal**:

| Chart | Interaksi saat ini | Apakah memfilter KPI/chart lain? | Penilaian |
|---|---|---|---|
| GPA vs usage | Brush pada scatter; memfilter count platform | Tidak | Berguna sebagai drill-down, bukan filter global. Polynomial line tetap berasal dari data valid global. |
| Sleep duration vs usage | Brush; memfilter count usia | Tidak | Linked panel bekerja secara lokal. Titik masih tanpa opacity. |
| Mental health vs usage | Brush; memfilter count usia | Tidak | Sama seperti sleep duration. |
| Sleep quality vs usage | Nearest pointerover | Tidak | Hanya highlight/rule, bukan filter. |
| Gender/device | Legend selection device mengubah opacity bar dan count device | Error bar tidak ikut diberi kondisi selection | **Perlu perbaikan** karena layer tidak konsisten. |
| Age/device | Nearest pointerover | Tidak | Eksplorasi lokal dan masih memakai garis pada Age diskret. |
| Histogram/impact/heatmap/platform/weekend | Hover lokal | Tidak | Tooltip/highlight saja. |
| KPI | Tidak ada selection atau parameter | Tidak | **Bermasalah** untuk dashboard interaktif. |

Tidak ditemukan parameter bersama untuk `Academic_Level`, `Gender`, `Primary_Platform`, `Device_Type`, `Age_Group`, `Daily_Usage_Category`, dan `Late_Night_Usage`. `Age_Group` dan `Late_Night_Usage` bahkan tidak dipakai sebagai filter maupun chart aktif.

### 3.4 Verifikasi agregasi dan visual encoding

**Yang sudah membaik:**

- `impact_by_usage()` menghitung `Count`, `Total` per usage category, dan `Percentage` pada baris 876-895. Ini lebih dapat diaudit daripada hanya memakai `count()` pada encoding stack.
- `platform_impact()` menerapkan pola yang sama pada baris 1027-1050 dan mengurutkan platform berdasarkan `Total`. Ini memperbaiki kelemahan `sort="-x"` ronde 1.
- `daily_usage_to_gender_and_device()` memasukkan CI mean melalui `mark_errorbar(extent='ci')`. JSON compiled mengonfirmasi transform `ci0`, `ci1`, dan `mean`.
- Histogram tidak lagi memakai warna count yang menduplikasi tinggi bar.
- Tinggi beberapa chart sudah cukup untuk label dasar, walaupun judul naratif tetap hilang.

**Masalah yang masih ada:**

- Tiga scatter masih memakai `mark_point()` tanpa `opacity` atau `size` eksplisit pada baris 149, 479, dan 565. Dengan 4.500 record, overplotting masih berisiko.
- Polynomial orde 3 dipilih tanpa alasan metodologis. Dari data bersih, peningkatan in-sample R² terhadap garis linear hanya sekitar 0,025 untuk GPA, 0,039 untuk sleep duration, dan 0,018 untuk mental health. Itu belum membuktikan bahwa kurva orde 3 lebih tepat untuk inferensi.
- `Daily_Usage_Hours` dibatasi 0-14 pada chart GPA dan 0-15 pada chart mental health. Batas tersebut mencakup data saat ini, tetapi hardcoded scale dapat memotong data jika dataset diperbarui dengan nilai di luar rentang tersebut.
- `Age` masih dipakai sebagai kategori nominal pada panel count dan sebagai sumbu garis pada chart age/device. Garis dapat dibaca sebagai tren kontinu, padahal korelasi `Age`–usage hanya -0,0296.
- `platform_impact()` dan `impact_by_usage()` sudah menggunakan `tableau10`, tetapi palette tersebut belum menyatakan semantik tetap Beneficial/Neutral/Negative. Untuk pembaca, hijau/abu-abu/merah lebih mudah diingat dan dibandingkan antar chart.
- Tooltip outcome tidak menyatakan valid n. Boxplot `mental_box()` dan `stress_by_comparison()` tidak memiliki tooltip n sama sekali.
- Rule chart age/device melakukan `transform_pivot` atas nilai raw `Daily_Usage_Hours` pada baris 761-768, sedangkan garis menggunakan mean pada baris 746-747. Nilai tooltip rule dapat tidak merepresentasikan mean yang dilihat pada garis.

### 3.5 Narasi dan keterbatasan

Tidak ada teks aktif di notebook yang menyebut “observasional”, “korelasi bukan kausalitas”, bias survei, ketiadaan metadata sampling, atau bahwa `Mental_Health_Index` bukan diagnosis klinis. Tidak ada `title`/`description` pada root 14 JSON.

Dengan korelasi yang kuat, narasi tanpa catatan berisiko dibaca sebagai “penggunaan media sosial menyebabkan stress lebih tinggi” atau “menurunkan GPA”. Narasi yang aman adalah: **“Pada data ini, penggunaan harian yang lebih tinggi berasosiasi dengan stress lebih tinggi dan GPA yang lebih rendah; desain data tidak membuktikan sebab-akibat.”**
## 4. Review chart baru/berubah dan inisiatif pemilik

### 4.1 Ringkasan numerik untuk tiga trendline baru

Trendline terbaru adalah polynomial orde 3. Sebagai pembanding yang lebih mudah dijelaskan, hitung ulang garis linear dan polynomial dari data bersih menghasilkan:

| Hubungan | Valid n | Pearson r | R² linear | R² polynomial orde 3 | Penilaian |
|---|---:|---:|---:|---:|---|
| GPA vs daily usage | 4.415 | -0,7101 | 0,504 | 0,529 | Hubungan negatif kuat; tambahan R² kecil dan belum cukup untuk menyatakan bentuk kubik diperlukan. |
| Sleep duration vs daily usage | 4.500 | -0,7159 | 0,513 | 0,552 | Hubungan negatif kuat; kurva dapat membantu visualisasi, tetapi perlu label metode dan n. |
| Mental health vs daily usage | 4.500 | -0,8499 | 0,722 | 0,740 | Hubungan negatif sangat kuat pada dataset; tetap bukan bukti kausal. |

Angka R² di atas adalah hitung ulang reviewer, bukan angka yang tampil pada notebook. Notebook hanya menampilkan garis dan tidak menampilkan `r`, `R²`, atau valid n.

### 4.2 Inventarisasi output aktif terbaru

| No. | Fungsi / baris | Status visual | Penilaian ronde 2 dan isu yang masih tersisa |
|---:|---|---|---|
| 1 | `daily_usage_gpa_relation()` `142-249` | Scatter + polynomial line + bar count platform | **Perlu perbaikan.** Penggabungan scatter record-level tetap tepat. Regression orde 3 sudah muncul di JSON, tetapi titik masih opaque default, tidak ada n, tidak ada judul, dan legend `Polynomial Fit Degree` hanya mempunyai degree 3 sehingga redundant. Brush memfilter bar platform, bukan KPI atau outcome lain. |
| 2 | `academic_and_platform_comp()` `253-326` | Grouped bar platform x academic level | **Perlu perbaikan.** Menghapus panel kedua yang redundan adalah keputusan yang lebih baik. Namun tidak ada chart standalone untuk distribusi academic level, tidak ada judul, dan selection legend hanya mengubah opacity bar. |
| 3 | `daily_usage_sleep_quality_relation()` `398-467` | Line + point + rule mean usage per sleep quality | **Perlu perbaikan.** Penggunaan skor ordinal 1-5 dan axis format integer sudah lebih jelas. `Sleep_Quality_Category` membantu tooltip. Namun n per skor tidak tampil, tidak ada judul, dan tooltip hanya tersedia pada rule hover. Data menunjukkan n per skor 934, 1.311, 1.543, 621, dan 91; kategori skor 5 kecil perlu diberi konteks. |
| 4 | `daily_usage_sleep_duration_relation()` `473-554` | Scatter + polynomial line + bar count age | **Perlu perbaikan.** Trendline dan linked count panel ada. Overplotting, valid n, judul, dan catatan non-kausal belum ada. Count age adalah drill-down komposisi, bukan outcome comparison. |
| 5 | `daily_usage_mental_health_relation()` `560-640` | Scatter + polynomial line + bar count age | **Perlu perbaikan.** Ini masih visual hubungan paling penting dan arah korelasinya didukung r=-0,8499. Y scale 0-15 mencakup data saat ini. Namun tidak ada opacity, valid n, judul naratif, atau caveat kausal. |
| 6 | `daily_usage_to_gender_and_device()` `645-729` | Grouped bar mean usage + CI error bar + count device | **Perlu perbaikan.** Penambahan CI adalah keputusan analitis yang lebih baik daripada bar mean saja. Tetapi `error_bars` tidak memakai kondisi selection yang sama dengan `_chart_0`, sehingga legend dapat meredupkan bar sementara CI tetap tampil. Tidak ada n pada tooltip. Subgroup kecil juga ada, misalnya Tablet Non-Binary n=2 dan Tablet Prefer not to say n=2. |
| 7 | `daily_usage_to_age_and_device()` `734-803` | Line + point + pivot rule mean usage by age/device | **Bermasalah untuk main dashboard.** Audit sebelumnya sudah mengingatkan masalah ini, tetapi garis masih aktif. Dengan korelasi age-usage -0,0296, chart lebih tepat dipindah ke drill-down dan diubah menjadi dot/mean per age dengan n. Rule menggunakan raw pivot, sedangkan garis mean. |
| 8 | KPI `807-824` | Altair text chart | **Bermasalah.** Angka benar untuk snapshot tetapi hardcoded, tidak punya valid n, tidak punya data dependency, tidak mengikuti filter, dan bukan card yang kuat. |
| 9 | `usage_hist()` `828-865` | Histogram daily usage, warna konstan | **Bagus secara tipe dan encoding.** Perbaikan warna menghilangkan redundansi count. Tetap perlu judul chart, pilihan bin yang terdokumentasi, dan filter global jika menjadi dashboard utama. |
| 10 | `impact_by_usage()` `870-919` | 100% stacked bar dengan Count dan Percentage | **Bagus secara agregasi, perlu perbaikan presentasi.** Transform `aggregate` + `joinaggregate` benar untuk persentase per usage category dan tooltip sekarang informatif. Tinggi 300 membantu. Masih belum ada panel late-night dan warna belum semantik tetap. |
| 11 | `corr_chart()` `924-979` | Heatmap korelasi 8 x 8 | **Perlu perbaikan.** Sumber clean CSV sekarang benar dan label axis/tooltip membaik. Ukuran 350 lebih layak daripada 300. Namun pairwise n tidak tersedia, tidak ada judul/catatan interpretasi, dan heatmap tidak berubah berdasarkan filter. |
| 12 | `mental_box()` `984-1017` | Boxplot mental health per usage category | **Perlu perbaikan.** Tinggi 300 menyelesaikan masalah keterbacaan dasar. Tipe chart sesuai untuk median/IQR. Tidak ada n, tooltip, judul, atau palet semantik. Ini belum memenuhi rekomendasi distribusi semua outcome. |
| 13 | `platform_impact()` `1022-1074` | 100% stacked impact per platform | **Bagus secara transform, perlu perbaikan presentasi.** `Total` dan `Percentage` dihitung benar, serta sorting memakai total platform. Tidak ada n total per platform pada label, warna belum semantik, dan tidak ada filter global. |
| 14 | `stress_by_comparison()` `1079-1111` | Boxplot stress per social comparison | **Perlu perbaikan.** Urutan ordinal dan tinggi 300 sudah benar. Missing stress secara teknis diabaikan Altair, tetapi valid n per kategori tidak tampil. Panel mental health dan impact yang disarankan belum ada. |
| 15 | `weekend_hist()` `1116-1154` | Histogram weekend extra hours, warna konstan | **Bagus sebagai eksplorasi low priority.** Warna tidak lagi menduplikasi count. Tidak ada judul, tidak terhubung dengan outcome, dan belum perlu menjadi visual utama. |

### 4.3 Penilaian inisiatif yang lebih baik atau menimbulkan risiko

- **Lebih baik:** menghapus panel academic level kedua pada `academic_and_platform_comp()` mengurangi redundansi dan membuat composite chart lebih fokus. Konsekuensinya, distribusi academic level standalone tidak lagi tersedia.
- **Lebih baik:** transform `Count`/`Total`/`Percentage` pada dua stacked bar membuat denominator dapat diaudit dan tooltip lebih berguna.
- **Lebih baik:** confidence interval pada gender x device memberi konteks ketidakpastian yang sebelumnya hilang.
- **Perlu penyesuaian:** polynomial orde 3 bukan salah secara teknis, tetapi pemilihan degree tidak dijelaskan. Untuk audiens pemula, garis linear atau LOESS dengan catatan “deskriptif” lebih mudah dipertanggungjawabkan.
- **Risiko baru:** error bar tidak ikut selection legend, sehingga tampilan layer dapat memberi kesan bahwa subgroup yang diredupkan masih menjadi fokus.
- **Perlu dipindahkan:** `Sleep_Quality_Category` dibuat di notebook, bukan `preprocessing.py`. Ini tidak menggandakan cleaning, tetapi akan menambah perbedaan antara data bersih yang dipakai backend dan data runtime notebook jika tidak didokumentasikan.

## 5. Review folder JSON ronde 2

### 5.1 Sinkronisasi notebook versus folder

Notebook terbaru memiliki 14 fungsi yang memanggil `.to_json(format='vega')`, dan folder memiliki 14 file dengan nama yang sama. Tidak ditemukan target JSON yang hilang atau file JSON ekstra yang jelas stale berdasarkan nama dan target write.

| Chart aktif | JSON pasangan | Status sinkronisasi |
|---|---|---|
| `daily_usage_gpa_relation()` | `daily_usage_gpa_relation.json` | Ada; berisi polynomial transform terbaru |
| `academic_and_platform_comp()` | `academic_and_platform_comp.json` | Ada; hanya satu grouped bar, sesuai notebook terbaru |
| `daily_usage_sleep_quality_relation()` | `daily_usage_sleep_quality_relation.json` | Ada; memuat `Sleep_Quality_Category` |
| `daily_usage_sleep_duration_relation()` | `daily_usage_sleep_duration_relation.json` | Ada; memuat polynomial transform |
| `daily_usage_mental_health_relation()` | `daily_usage_mental_health_relation.json` | Ada; memuat polynomial transform |
| `daily_usage_to_gender_and_device()` | `daily_usage_to_gender_and_device.json` | Ada; memuat CI transform |
| `daily_usage_to_age_and_device()` | `daily_usage_to_age_and_device.json` | Ada; masih line/pivot chart |
| `usage_hist()` | `usage_hist.json` | Ada |
| `impact_by_usage()` | `impact_by_usage.json` | Ada; memuat Count/Total/Percentage transform |
| `corr_chart()` | `corr_chart.json` | Ada; 64 korelasi |
| `mental_box()` | `mental_box.json` | Ada |
| `platform_impact()` | `platform_impact.json` | Ada; memuat Count/Total/Percentage transform |
| `stress_by_comparison()` | `stress_by_comparison.json` | Ada |
| `weekend_hist()` | `weekend_hist.json` | Ada |

KPI tidak memiliki JSON karena cell KPI tidak mengekspor chart. Untuk web, ini keputusan yang baik secara arsitektur jika KPI nanti menjadi HTML card dari endpoint summary. Namun saat ini KPI juga belum memiliki endpoint atau implementasi dinamis.

### 5.2 Ukuran dan data yang tertanam

Status ronde 2 **belum membaik** pada pemisahan spec/data:

- Total folder JSON saat ini: **52.464.224 byte** atau sekitar 52,46 MB.
- Ronde 1: sekitar 49,70 MB. Ukuran saat ini naik sekitar 30,8% dibanding file pada `HEAD` Git dan sekitar 2,76 MB dibanding angka ronde 1.
- 13 file menanamkan 4.500 record pada `data.values`.
- `corr_chart.json` menanamkan 64 nilai korelasi dan berukuran sekitar 15 KB.
- Tidak ada `data.url`.
- Record tertanam memuat `Student_ID`, seluruh kolom clean, dan `Sleep_Quality_Category` runtime. Data mentah yang sama diulang pada banyak file.

Kenaikan ukuran adalah **regresi portabilitas**, walaupun bukan regresi kualitas data. Trendline, CI, dan kolom helper runtime menambah struktur/data yang dikompilasi tanpa menghilangkan 4.500 record mentah.

### 5.3 Format spec dan encoding

Semua 14 file dapat diparse sebagai JSON, tetapi semuanya memakai:

```text
$schema = https://vega.github.io/schema/vega/v6.json
```

Jadi file tersebut adalah **compiled Vega v6**, bukan source Vega-Lite. Tidak terdapat root `encoding`; encoding sudah berubah menjadi `marks`, `scales`, `signals`, dan data transform.

Encoding file belum konsisten:

| Encoding | Jumlah | File |
|---|---:|---|
| UTF-8 | 12 | Semua kecuali dua histogram |
| CP1252 | 2 | `usage_hist.json`, `weekend_hist.json` |

Penyebab yang paling mungkin dan konsisten dengan kode adalah `open(..., 'w')` pada setiap fungsi tanpa argumen `encoding='utf-8'`. Dua histogram berisi byte dash non-ASCII yang membuat decoder UTF-8 gagal.

Saran final untuk artefak web:

```python
# Untuk artefak debug jika tetap menulis JSON dari Python
with open(path, "w", encoding="utf-8") as f:
    f.write(chart.to_json(format="vega"))

# Untuk source spec yang dipelihara di web, simpan dictionary Vega-Lite
spec = chart.to_dict()  # validasi dan hapus data.values besar sebelum commit
```

`chart.to_dict()` tidak otomatis menyelesaikan masalah data yang tertanam. Source spec tetap harus dipisahkan dari endpoint data.

### 5.4 Interaktivitas dan kompatibilitas web

Compiled spec memuat signal untuk brush, legend selection, nearest pointerover, dan hover. Secara konsep ini dapat dirender oleh runtime Vega yang kompatibel. Namun:

- selection hanya berlaku di dalam satu compiled spec;
- 14 file yang di-embed terpisah tidak berbagi state filter;
- KPI tidak terhubung dengan signal apa pun;
- transform Python/Polars sudah hilang sebagai kode dan berubah menjadi transform/data Vega;
- `transform_regression`, `transform_pivot`, dan aggregate transform harus tetap didukung oleh runtime yang dipakai frontend;
- tidak ada bukti render aktual melalui `vega-embed` pada review ini.

Kesimpulan JSON ronde 2: **sinkron secara nama dan ada, tetapi belum siap dijadikan kontrak web**.

### 5.5 Struktur final yang direkomendasikan

Pisahkan tiga artefak:

1. `resources/vega-lite/*.vl.json` — source spec, tanpa `data.values` besar, dengan `data.url` atau data binding yang dikendalikan frontend.
2. Endpoint Laravel — data agregat/titik terfilter yang hanya membawa field yang dibutuhkan chart.
3. `resources/dashboard-config.json` — definisi metric, unit, urutan kategori, warna semantik, batas subgroup kecil, dan versi pipeline.

Untuk scatter, endpoint sebaiknya punya dua mode: `mode=sample` untuk titik terfilter dengan batas maksimum, dan `mode=aggregate` atau `mode=bin` untuk dataset penuh. Jangan menjadikan `Student_ID` sebagai field default.
## 6. Bug, regresi, risiko, dan hal yang menyesatkan

### 6.1 Bug atau risiko prioritas tinggi

1. **KPI masih bukan output analitik.** Nilainya benar pada snapshot, tetapi tidak memiliki dependency data dan tidak berubah saat data/filter berubah.
2. **Missing outcome tidak terlihat.** `Perceived_Stress_Score` dan `Academic_Performance_GPA` hanya dipakai pada chart yang secara implisit menghilangkan null. Tanpa valid n, pengguna dapat mengira denominator selalu 4.500.
3. **Tidak ada filter global.** Interaksi lokal terlihat aktif, tetapi pengguna tidak dapat membuat satu pertanyaan segmen yang mengubah KPI dan seluruh chart secara konsisten.
4. **Tidak ada catatan non-kausal.** Korelasi yang kuat sangat mudah dibaca sebagai dampak sebab-akibat jika dashboard tidak memberi caveat.
5. **Late-night tersedia di data tetapi tidak dianalisis.** Ini adalah gap langsung karena dataset memiliki 2.644 True dan 1.856 False.
6. **JSON masih membawa data mentah berulang.** Ini memperbesar payload, menyulitkan invalidasi cache, dan membawa `Student_ID` ke artefak chart yang tidak membutuhkannya.

### 6.2 Regresi/perubahan yang berisiko menimbulkan masalah baru

- **Regresi portabilitas JSON:** ukuran folder naik dari sekitar 49,70 MB pada ronde 1 menjadi 52,46 MB. Runtime `Sleep_Quality_Category` juga tertanam pada 13 file besar, tetapi 4.500 record mentah tetap disalin ke setiap file.
- **Regresi interaksi CI:** layer `error_bars` pada baris 670-685 tidak memiliki `alt.condition(selection, ...)`, `.transform_filter(selection)`, atau `.add_params(selection)` yang konsisten dengan `_chart_0`. Ketika legend Device_Type dipilih, bar berubah opacity tetapi CI tetap terlihat untuk semua device.
- **Risiko overfit visual:** polynomial orde 3 dapat membuat bentuk kurva terlihat sebagai pola substantif. Tidak ada pilihan degree, validasi, CI, atau narasi yang menjelaskan mengapa orde 3 digunakan. Ini bukan kesalahan sintaks, tetapi berisiko menyesatkan pembaca nonteknis.

### 6.3 Risiko analisis dan presentasi

- **Hardcoded axis domain:** chart GPA memakai y domain `[0, 14]`, chart mental health `[0, 15]`. Domain tersebut aman untuk data sekarang, tetapi akan memotong data jika dataset diperbarui tanpa revisi kode.
- **Age-device masih menggunakan garis:** garis menghubungkan kategori usia diskret dan dapat memberi impresi tren kontinu. Korelasi age-usage yang dihitung ulang hanya -0,0296.
- **Tooltip pivot tidak sejalan dengan garis:** chart age/device menampilkan mean pada garis, tetapi rule melakukan pivot pada nilai raw `Daily_Usage_Hours` tanpa agregasi mean.
- **Warna impact belum konsisten semantik:** `tableau10` lebih baik daripada `reds` sequential, tetapi domain warna tidak dikunci. Warna Beneficial dapat berubah atau sulit diingat antar chart.
- **Label sleep quality adalah asumsi analis:** `Sleep_Quality_Category` memetakan 1-5 menjadi Very Poor sampai Excellent. Kode sumber tidak menunjukkan data dictionary yang mengonfirmasi arti label tersebut. Label harus diberi catatan “kategori presentasi” atau dipindahkan ke konfigurasi/data dictionary.
- **Subgroup sangat kecil:** contoh yang dihitung ulang adalah Tablet x Non-Binary n=2 dan Tablet x Prefer not to say n=2. CI/mean untuk subgroup seperti ini tidak layak diberi narasi “tertinggi” atau “terendah”.
- **Judul chart tidak ada:** axis title saja belum cukup untuk pemilik dashboard non-BI. Chart perlu menjawab pertanyaan analitis dan menyatakan satuan/populasi.

## 7. Kesiapan Laravel dan chatbot

### 7.1 Kesiapan tiap chart

Penilaian berikut adalah untuk memindahkan **versi sekarang**, bukan konsep chart setelah dibangun ulang.

| Output | Kesiapan | Alasan dan pekerjaan sebelum ekspor |
|---|---|---|
| GPA vs daily usage | Perlu penyesuaian | Source spec perlu dipisah dari data; pilih linear/LOESS atau dokumentasikan orde 3; kirim valid n dan correlation metadata. |
| Sleep duration vs daily usage | Perlu penyesuaian | Scatter + trendline mudah dipindah, tetapi perlu sampling/binning dan endpoint data. Panel age count sebaiknya dipisah dari chart utama. |
| Mental health vs daily usage | Perlu penyesuaian | Konsep paling bernilai dan deklaratif; perlu opacity, caveat non-kausal, n, dan endpoint terfilter. |
| Academic level x platform | Perlu penyesuaian | Bar sederhana; endpoint agregat kecil. Tambahkan title dan pilihan apakah academic-level profile perlu chart terpisah. |
| Sleep quality vs usage | Perlu penyesuaian | Line/point mudah dipindah; endpoint perlu score, category label, mean, dan n per score. Jangan mengandalkan label Python tersembunyi. |
| Gender x device mean usage + CI | Perlu penyesuaian | Endpoint perlu mean, n, ci_low, ci_high; perbaiki selection CI sebelum dibawa ke web. |
| Age x device usage | Belum siap sebagai visual utama | Pertahankan hanya sebagai drill-down; ganti line menjadi dot/mean per age atau Age_Group, selaraskan tooltip dengan mean. |
| KPI | Belum siap sebagai chart sekarang | Ganti dengan HTML card dari `/summary`; jangan mengirim string hardcoded atau menjadikan KPI Vega-Lite. |
| Daily usage histogram | Perlu penyesuaian | Chart sederhana, tetapi source spec/data harus dipisah dan endpoint mengembalikan bin/count. |
| Impact by usage category | Perlu penyesuaian | Agregasi sudah benar; backend sebaiknya mengembalikan count/share, warna semantik, dan urutan kategori. |
| Correlation heatmap | Perlu penyesuaian | Endpoint perlu `r` dan pairwise n; spec source 8 x 8 mudah dipelihara setelah data dipisah. |
| Mental health boxplot | Perlu penyesuaian | Endpoint dapat mengirim quantile summary atau titik terfilter; tambahkan n dan title. |
| Platform impact | Perlu penyesuaian | Endpoint mengembalikan total n, impact n, share, dan small-n flag; jangan mengirim semua raw rows. |
| Stress by comparison | Perlu penyesuaian | Endpoint perlu quantile/points, valid n per kategori, dan missing rate. |
| Weekend histogram | Perlu penyesuaian | Mudah diekspor, tetapi tetap low priority dan perlu UTF-8/source spec. |

**Kesimpulan tabel:** tidak ada output yang benar-benar “Siap tanpa penyesuaian” karena seluruh JSON saat ini compiled dan data-embedded. Beberapa chart sudah memiliki konsep yang baik, tetapi kontrak data web belum ada.

### 7.2 Endpoint API yang disarankan

Semua endpoint menerima filter yang sama, misalnya `academic_level`, `gender`, `platform`, `device`, `age_group`, `usage_category`, dan `late_night`. Backend harus menerapkan filter terlebih dahulu, baru menghitung n, mean, median, korelasi, atau proporsi.

#### A. Opsi dan konfigurasi

`GET /api/social-media/options`

```json
{
  "dataset_version": "clean-v1",
  "filters": {
    "usage_category": ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"],
    "impact": ["Beneficial", "Neutral", "Negative"],
    "comparison_frequency": ["Never", "Rarely", "Sometimes", "Frequently", "Always"]
  },
  "colors": {
    "Beneficial": "#2ca25f",
    "Neutral": "#969696",
    "Negative": "#de2d26"
  }
}
```

#### B. KPI/summary

`GET /api/social-media/summary?platform=TikTok&age_group=18-20`

```json
{
  "filters": {"platform": "TikTok", "age_group": "18-20"},
  "n": 1226,
  "metrics": {
    "daily_usage_mean": 5.30,
    "sleep_duration_mean": 6.70,
    "stress_mean": 13.51,
    "mental_health_mean": 79.87,
    "gpa_mean": 3.43,
    "beneficial_share": 0.818
  },
  "valid_n": {"stress": 1214, "gpa": 1197},
  "missing_n": {"stress": 12, "gpa": 29},
  "warnings": []
}
```

Contoh di atas adalah bentuk kontrak, bukan angka yang dipakai reviewer untuk segmen TikTok. Angka segmen harus dihitung ulang backend dan tidak boleh disalin dari data unfiltered.

#### C. Data per chart

- `GET /api/social-media/distributions?metric=daily_usage&filters=...` — `bin_start`, `bin_end`, `n`, `share`.
- `GET /api/social-media/relationships?x=daily_usage&y=mental_health&mode=sample&filters=...` — `points`, `n`, `valid_n`, `pearson_r`, `trendline` metadata, dan batas sampling.
- `GET /api/social-media/segments?dimension=gender&secondary= device&metric=daily_usage&filters=...` — `group`, `secondary_group`, `n`, `mean`, `median`, `ci_low`, `ci_high`, `small_n`.
- `GET /api/social-media/impact-by?dimension=usage_category&filters=...` — `segment`, `impact`, `n`, `share`, `total_n`.
- `GET /api/social-media/impact-by?dimension=late_night&filters=...` — kontrak yang sama untuk gap late-night.
- `GET /api/social-media/boxplot?group=usage_category&metric=mental_health&filters=...` — `group`, `n`, `min`, `q1`, `median`, `q3`, `max`, atau titik terfilter jika boxplot dihitung di frontend.
- `GET /api/social-media/correlation-matrix?filters=...` — `row`, `column`, `r`, `pairwise_n`.
- `GET /api/social-media/quality` — missing rate, duplicate count, domain range, dataset version, dan refresh timestamp.

#### D. Context untuk chatbot

Backend sebaiknya mempunyai fungsi internal atau endpoint terkontrol seperti `get_summary(filters)`, `compare_segments(dimension, metric, filters)`, `get_relationship(x, y, filters)`, `get_impact_distribution(dimension, filters)`, dan `get_data_dictionary()`.

Contoh payload ke layer chatbot:

```json
{
  "question_scope": "Impact of Social Media on Life",
  "filters": {"usage_category": "10+ hours"},
  "n": 300,
  "valid_n": {"stress": 298, "gpa": 296},
  "summary": {
    "daily_usage_mean": 11.70,
    "mental_health_mean": 46.20,
    "stress_mean": 30.10,
    "gpa_mean": 2.35
  },
  "comparisons": [],
  "correlations": [],
  "limitations": [
    "observational data",
    "sampling metadata unavailable",
    "self-reported measures may be biased",
    "small subgroup results require caution"
  ]
}
```

Contoh nilai `10+ hours` di atas hanya menunjukkan bentuk payload dan tidak boleh dianggap sebagai angka terverifikasi untuk output API. Backend harus menghitung dan mengisi nilainya.

### 7.3 Risiko chatbot yang harus ditangani sejak awal

1. **Jawaban di luar data:** model dapat menjawab pengetahuan umum seolah-olah berasal dari dataset. Backend harus membedakan `data-backed answer` dan `general explanation`.
2. **Klaim kausal:** chatbot harus mengatakan “berasosiasi” dan menyebut observasional, bukan “menyebabkan”.
3. **Klaim klinis:** `Mental_Health_Index` dan `Perceived_Stress_Score` bukan diagnosis. Chatbot harus menolak interpretasi klinis yang tidak didukung.
4. **Denominator salah:** setiap perbandingan harus membawa `n`, valid n, dan missing count yang sesuai dengan filter.
5. **Subgroup kecil:** berikan `small_n` dan warning; jangan menyebut platform/gender sebagai “terbaik” dari n yang sangat kecil.
6. **Pertanyaan di luar topik:** batasi scope atau jawab bahwa chatbot hanya mendukung dataset dan definisi yang tersedia.
7. **Data leakage/privacy:** jangan kirim `Student_ID` atau seluruh raw row ke model sebagai default.
8. **Stale context:** sertakan dataset version/refresh timestamp agar jawaban tidak mencampur snapshot lama dengan data terbaru.
9. **Prompt injection atau instruksi pengguna:** data/result tool harus diperlakukan sebagai sumber terstruktur, bukan instruksi yang boleh mengubah aturan keselamatan atau denominator.
## 8. Saran lanjutan, gap tersisa, dan layout final

### 8.1 Prioritas High

#### H1. Implementasikan KPI dinamis dan coverage

**Masalah:** KPI tetap hardcoded pada baris 808-810 dan tidak mencantumkan stress/GPA valid n.  
**Alasan:** ini adalah bug kepercayaan paling terlihat; angka dapat benar hari ini tetapi stale besok.  
**Saran:** buat `filtered_df` sebagai dependency, hitung mean/count dari dataframe, tampilkan `n`, valid n, missing n, dan `n.a.` bila denominator nol. Gunakan `mo.stat` + `mo.hstack` sebagai HTML/Marimo UI, bukan `mark_text`.

#### H2. Buat satu state filter global

**Masalah:** brush, hover, nearest, dan legend selection hanya lokal.  
**Alasan:** filter dashboard yang tidak mengubah KPI dan chart lain bukan filter global.  
**Saran:** untuk fase Marimo, gunakan `mo.ui.multiselect`/dropdown untuk dimensi utama dan bangun satu `filtered_df`. Semua chart dan KPI membaca dataframe itu. Untuk chart interaktif yang tetap dikelola Vega, gunakan parameter yang sama hanya dalam satu composite spec; jangan mengandalkan 14 JSON terpisah untuk berbagi state.

Contoh pola ringkas:

```python
platform = mo.ui.multiselect(options=platform_options, label="Platform")
filtered_df = clean_df.filter(
    pl.col("Primary_Platform").is_in(platform.value)
    if platform.value else pl.lit(True)
)
```

#### H3. Tambahkan late-night impact dan outcome

**Masalah:** `Late_Night_Usage` tidak digunakan aktif sama sekali.  
**Alasan:** dataset memiliki 2.644 True vs 1.856 False, dan share Beneficial berbeda 74,55% vs 92,13%.  
**Saran:** buat normalized stacked bar `Late_Night_Usage` x `Overall_Impact` dengan warna domain tetap dan tooltip `n`, share, total n. Tambahkan satu panel ringkasan outcome late-night bila ruang cukup.

#### H4. Perbaiki scatter: opacity, n, dan metodologi trendline

**Masalah:** trendline sudah ada, tetapi titik default masih dapat overlap dan polynomial degree 3 tidak diberi konteks.  
**Alasan:** trendline bukan pengganti visualisasi kepadatan atau denominator.  
**Saran:** mulai dengan titik kecil opacity 0,25-0,35 dan trendline linear yang diberi label “asosiasi deskriptif”. Jika tetap memakai polynomial, tulis degree dan alasan. Tampilkan `r`/valid n sebagai caption atau KPI pendamping.

```python
points = alt.Chart(df).mark_circle(size=22, opacity=0.30).encode(
    x=alt.X("Daily_Usage_Hours:Q", title="Daily usage (hours)"),
    y=alt.Y("Mental_Health_Index:Q", title="Mental health index"),
)
trend = alt.Chart(df).transform_regression(
    "Daily_Usage_Hours", "Mental_Health_Index", method="linear"
).mark_line(color="#333333")
chart = (points + trend).properties(
    title="Daily usage and mental health index",
    subtitle="Observational association; Pearson r=-0.85, n=4,500"
)
```

#### H5. Pisahkan data dan spec JSON

**Masalah:** 52,46 MB compiled Vega dengan 13 salinan 4.500 record.  
**Alasan:** tidak efisien untuk web dan memperbesar risiko data stale.  
**Saran:** endpoint mengembalikan data teragregasi/titik terfilter; source Vega-Lite menyimpan encoding/parameter saja. Normalisasi seluruh output UTF-8 dalam pipeline baru, tanpa mengubah file existing pada review ini.

### 8.2 Prioritas Medium

1. **Pindahkan age/device ke drill-down.** Ubah menjadi dot/mean per Age atau Age_Group dengan n. Jangan gunakan sebagai bukti tren utama.
2. **Tambahkan valid n dan CI/quantile.** Error bar gender/device dipertahankan, tetapi tambahkan tooltip n dan terapkan selection yang sama ke CI. Boxplot stress/mental harus punya n per grup.
3. **Tambahkan pairwise n heatmap.** `pandas.corr()` tetap dapat dipakai untuk r, tetapi buat matrix `notna().T.dot(notna())` untuk denominator tiap pasangan.
4. **Kunci palette semantik:** `Beneficial=#2ca25f`, `Neutral=#969696`, `Negative=#de2d26`; palette platform/device juga disimpan pada config.
5. **Tambahkan distribusi outcome yang belum ada:** sleep duration dan GPA menurut usage category; stress juga jika missing rate ditampilkan. Hindari menumpuk semua panel di main view.
6. **Tambahkan judul/subtitle naratif.** Setiap chart harus menjawab pertanyaan dan menyebut satuan, populasi, serta apakah angka mean/median/share.
7. **Dokumentasikan `Sleep_Quality_Category`.** Jika ini hanya label presentasi, masukkan ke data dictionary/config dan jangan menyamarkannya sebagai label klinis.
8. **Gunakan range axis dinamis atau batas domain dari metadata.** Jangan hardcode 0-14/0-15 tanpa validasi saat refresh.

### 8.3 Prioritas Low

1. Hapus 4 cell comment-only agar `marimo check` bersih.
2. Tulis artefak baru dengan `encoding='utf-8'` pada pipeline berikutnya.
3. Pertahankan weekend histogram hanya sebagai drill-down kecuali ada hubungan tambahan yang terukur.
4. Hilangkan legend “Polynomial Fit Degree” bila hanya ada satu degree, atau tampilkan label degree di subtitle.
5. Tambahkan dataset version, refresh timestamp, dan definisi kolom ke metadata dashboard.

### 8.4 Gap analisis yang masih tersisa

- Tidak ada analisis `Late_Night_Usage` terhadap `Overall_Impact` atau outcome numerik.
- Distribusi sleep duration, stress, dan GPA menurut usage category belum lengkap.
- Tidak ada outcome comparison yang konsisten menurut platform, gender, dan Age_Group.
- Tidak ada global filter, KPI coverage, pairwise n, small-n flag, atau uncertainty yang konsisten.
- Tidak ada visualisasi `Age_Group` meski helper sudah tersedia di CSV clean.
- Tidak ada catatan observasional/non-kausal pada notebook/JSON.
- Tidak ada metadata sampling, periode survei, atau data dictionary yang mendukung interpretasi populasi.
- Label `Overall_Impact` memiliki distribusi sangat timpang, 81,8% Beneficial. Model/chatbot tidak boleh memperlakukan kelas itu sebagai bukti populasi umum.
- Pola impact terhadap usage sangat terstruktur: `<3 hours` semuanya Beneficial, sedangkan `10+ hours` 50,0% Negative dan 48,7% Neutral. Pola ini perlu disebut sebagai karakteristik dataset, bukan bukti efek dunia nyata.

### 8.5 Usulan layout final dashboard Marimo

1. **Header dan metodologi**
   - Judul, sumber, dataset version, refresh date.
   - Catatan observasional, non-kausal, dan definisi outcome.
2. **Filter global**
   - Academic level, gender, platform, device, Age_Group, Daily_Usage_Category, Late_Night_Usage.
   - Tombol reset, jumlah record terfilter, dan indikator small-n.
3. **KPI dan coverage**
   - Total n.
   - Mean/median usage.
   - Mean sleep.
   - Mean mental health.
   - Mean stress + valid n/missing.
   - Mean GPA + valid n/missing.
   - Beneficial share dan late-night share.
4. **Profil sampel**
   - Age_Group, academic level, gender, platform, device dalam bar chart ringkas.
5. **Pola penggunaan**
   - Daily usage histogram.
   - Late-night share.
   - Weekend extra hours sebagai panel sekunder.
6. **Hubungan utama**
   - Usage vs mental health.
   - Usage vs sleep duration.
   - Usage vs GPA.
   - Titik opacity, trendline terdokumentasi, r, valid n, tooltip.
7. **Outcome menurut segmen**
   - Boxplot mental/sleep/GPA/stress menurut usage category.
   - Impact by usage dan late-night.
   - Platform impact dengan total n dan share.
8. **Korelasi dan kualitas data**
   - Heatmap r + pairwise n.
   - Missingness, small-n, keterbatasan sampling.
9. **Drill-down**
   - Age/device.
   - Distribusi outcome tambahan.
   - Eksplorasi brush/hover lokal.
## 9. Kesimpulan: layak lanjut ke Laravel atau belum?

### Penilaian fase Marimo

Dashboard **sudah layak disebut prototipe analisis yang membaik**, tetapi **belum layak dianggap selesai sebagai dashboard final fase Marimo**.

Yang sudah cukup kuat:

- seluruh chart membaca CSV bersih;
- angka KPI yang ditampilkan saat ini benar untuk snapshot unfiltered;
- polynomial/trendline sudah ditambahkan ke tiga hubungan utama;
- transform count/percentage untuk impact sudah lebih dapat diaudit;
- error bar CI pada gender x device menambah konteks ketidakpastian;
- semua chart memiliki pasangan JSON dan JSON dapat diparse.

Yang membuatnya belum selesai:

- KPI masih hardcoded dan tidak memiliki valid n;
- tidak ada filter global;
- late-night belum dianalisis;
- valid n/missingness tidak tampil konsisten;
- polynomial orde 3 tidak dijelaskan;
- chart age/device masih berada sebagai line chart aktif;
- JSON masih compiled Vega, data-embedded, dan dua file belum UTF-8;
- belum ada judul naratif/catatan korelasi vs kausalitas;
- payload JSON membesar dibanding ronde 1.

### Boleh mulai Laravel?

**Boleh mulai tahap desain kontrak API dan mockup frontend, tetapi belum disarankan melakukan migrasi penuh atau menganggap chart JSON sekarang siap production.** Gunakan dashboard Marimo sekarang sebagai prototipe pertanyaan analitik, bukan sebagai sumber final spec/data.

### Syarat minimal sebelum freeze untuk Laravel

1. Satukan dataframe terfilter untuk semua chart dan KPI.
2. Ganti KPI hardcoded menjadi `mo.stat`/HTML card dinamis dengan `n`, valid n, dan missing.
3. Tambahkan global filter atau dokumentasikan secara eksplisit bahwa versi Marimo hanya exploratory.
4. Tambahkan late-night impact chart.
5. Tambahkan opacity dan valid n pada scatter; ganti polynomial orde 3 dengan metode yang dijelaskan atau tampilkan caveat.
6. Pindahkan age/device menjadi drill-down atau ubah menjadi point/mean per age group.
7. Tambahkan judul/subtitle/catatan observasional dan warna impact semantik.
8. Rancang endpoint summary, distributions, relationships, segments, impact, correlation, quality, serta context chatbot.
9. Buat source Vega-Lite tanpa data besar, normalisasi UTF-8, dan smoke-test dengan `vega-embed`.
10. Pastikan chatbot memakai hasil query terstruktur, menyebut n/valid n, menolak klaim kausal/klinis, dan tidak mengirim raw ID ke model.

Setelah sepuluh syarat tersebut terpenuhi, dashboard dapat dianggap cukup stabil untuk membangun Laravel secara bertahap: mulai dari `/summary` dan `/options`, lalu chart agregat, kemudian scatter/drill-down, dan terakhir chatbot.


