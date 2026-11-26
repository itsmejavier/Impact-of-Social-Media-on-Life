# Review Lanjutan Dashboard Impact of Social Media on Life

Tanggal review: 26 Oktober 2026  
Basis review: pembacaan langsung terhadap `CSV/`, `PY/`, seluruh file `JSON/`, `audit_report.md`, `sessions-history.md`, serta pengecekan read-only Git.

> **Batasan review.** File proyek yang sudah ada tidak diubah. `py_compile`, `marimo check`, pembacaan CSV, parsing JSON, dan `git diff` dijalankan read-only. Saya tidak menjalankan browser/`vega-embed`, sehingga kemampuan render frontend disebut sebagai hal yang perlu diuji, bukan dinyatakan sudah berhasil.

## 1. Ringkasan kondisi notebook sekarang

### 1.1 Data yang dipakai

Data bersih berisi **4.500 baris dan 20 kolom**. Dataset asli berisi 4.500 baris dan 16 kolom. Data bersih mempertahankan nilai asli dan menambahkan:

- `Perceived_Stress_Score_Is_Missing`
- `Academic_Performance_GPA_Is_Missing`
- `Age_Group`
- `Daily_Usage_Category`

Kualitas data yang relevan untuk dashboard:

| Pemeriksaan | Hasil dari data bersih | Implikasi dashboard |
|---|---:|---|
| Baris | 4.500 | KPI total record saat ini benar bila memakai seluruh data |
| Duplikat baris | 0 | Tidak perlu deduplikasi tambahan di notebook |
| Duplikat `Student_ID` | 0 | ID unik; tetap tidak perlu dikirim ke chatbot |
| Missing `Perceived_Stress_Score` | 46 (1,02%) | Statistik stress harus menampilkan valid 
` = 4.454 |
| Missing `Academic_Performance_GPA` | 85 (1,89%) | Statistik GPA harus menampilkan valid 
` = 4.415 |
| Baris dengan minimal satu missing | 131 (2,91%) | Jangan menampilkan outcome seolah-olah tersedia untuk semua 4.500 baris |
| Mean `Daily_Usage_Hours` | 5,2959 jam | Tampilan 5,30 jam benar untuk snapshot ini |
| Mean `Sleep_Duration_Hours` | 6,7013 jam | Tampilan 6,70 jam benar untuk snapshot ini |
| `Overall_Impact = Beneficial` | 3.681 / 4.500 = 81,8% | Persentase perlu diberi konteks karena kelas sangat tidak seimbang |

Nilai utama tidak mengalami perubahan numerik pada preprocessing. Karena itu, korelasi dari raw dan clean saat ini dapat sama, tetapi notebook tetap perlu memakai satu sumber data yang konsisten agar hasil tidak divergen jika preprocessing berubah.

### 1.2 Struktur notebook dan sumber data

Notebook terbaru mempunyai 23 cell: 4 cell setup/pembacaan data, 4 cell tersembunyi yang hanya berisi komentar, dan 15 cell output chart/KPI. Ada 14 file JSON yang diekspor dari chart; KPI tidak diekspor sebagai JSON.

Pembacaan data saat ini bercabang:

- `Social_media_impact_on_life` dibaca dari **CSV bersih** pada `PY/Social_media_impact_on_life.py:35-67` menggunakan Polars.
- `Social_media_impact_on_life_pd` masih dibaca dari **CSV asli** pada `PY/Social_media_impact_on_life.py:27-31` menggunakan pandas.
- `corr_chart()` memakai dataframe pandas tersebut pada `PY/Social_media_impact_on_life.py:824-843`.
- Logika pembuatan `Daily_Usage_Category` lama sudah dikomentari pada `PY/Social_media_impact_on_life.py:38-64`; tidak ada cleaning aktif yang didobelkan dengan `preprocessing.py`.

Kesimpulannya, migrasi ke data bersih sudah dilakukan untuk jalur utama Polars, tetapi belum selesai untuk seluruh notebook. Ini merupakan temuan review penting, bukan alasan untuk mengubah data asli.

`py_compile` berhasil. `marimo check` menemukan empat warning `empty-cells` pada baris 70, 107, 284, dan 318. Semua cell tersebut berisi kode lama yang dikomentari.

### 1.3 Inventarisasi chart dan KPI aktif

| No. | Fungsi / baris | Jenis dan kolom | Agregasi / interaksi | Penilaian saat ini |
|---:|---|---|---|---|
| 1 | `daily_usage_gpa_relation()` `141-207` | Scatter `Academic_Performance_GPA` vs `Daily_Usage_Hours`, warna `Age`; bar `Primary_Platform` | Scatter record-level; brush pada scatter memfilter bar platform | **Perlu perbaikan**. Pertanyaan relevan dan digabung, tetapi tidak ada trendline, opacity, valid 
`, atau judul chart. Bar hanya menunjukkan platform dari titik yang terpilih, bukan perbandingan outcome platform. |
| 2 | `academic_and_platform_comp()` `211-281` | Grouped bar `Primary_Platform` x `Academic_Level`; bar jumlah per `Academic_Level` | Count `Student_ID`; selection legend `Academic_Level` mengatur opacity | **Perlu perbaikan**. Bar lebih tepat daripada pie, tetapi bar bawah mengulang sebagian informasi bar atas dan tidak memiliki judul. |
| 3 | `daily_usage_sleep_quality_relation()` `353-418` | Line + point + rule: mean `Daily_Usage_Hours` menurut `Sleep_Quality_Score` | Mean; nearest point saat pointerover | **Perlu perbaikan**. Tipe chart masuk akal untuk skor ordinal 1-5, tetapi 
`, judul, subtitle, dan definisi arah skor belum ada. |
| 4 | `daily_usage_sleep_duration_relation()` `422-491` | Scatter `Sleep_Duration_Hours` vs `Daily_Usage_Hours`; bar count menurut `Age` | Brush memfilter bar usia | **Perlu perbaikan**. Scatter tepat, tetapi 4.500 titik dapat overlap dan belum ada trendline. Panel count usia adalah drill-down teknis, bukan insight outcome utama. |
| 5 | `daily_usage_mental_health_relation()` `495-563` | Scatter `Mental_Health_Index` vs `Daily_Usage_Hours`; bar count menurut `Age` | Brush memfilter bar usia | **Perlu perbaikan**. Ini chart utama yang layak dipertahankan, tetapi belum ada trendline, valid 
`, judul naratif, atau catatan non-kausal. |
| 6 | `daily_usage_to_gender_and_device()` `567-637` | Grouped bar mean `Daily_Usage_Hours` menurut `Gender` dan `Device_Type`; bar count device | Mean; selection legend `Device_Type` mengatur opacity | **Perlu perbaikan**. Perbandingan tepat, tetapi subgroup kecil tidak diberi 
` atau uncertainty. |
| 7 | `daily_usage_to_age_and_device()` `641-711` | Line + point + rule mean `Daily_Usage_Hours` menurut `Age` dan `Device_Type` | Mean; nearest point; pivot pada rule | **Bermasalah untuk dashboard utama**. Garis menginterpolasi usia diskret dan dapat dibaca sebagai tren kontinu, padahal korelasi usia-penggunaan hanya sekitar -0,030. Tooltip rule juga dipivot dari nilai raw tanpa deklarasi mean yang sama dengan garis. |
| 8 | KPI `715-732` | Text chart dengan `Record`, mean usage, mean sleep, beneficial share | Nilai hardcoded | **Bermasalah**. Angka snapshot benar, tetapi tidak dihitung dari dataframe, tidak menampilkan valid 
` outcome, tidak berubah saat filter, dan `metric` tidak dijadikan teks sehingga label dapat kurang terbaca. |
| 9 | `usage_hist()` `736-774` | Histogram `Daily_Usage_Hours` | Bin max 20; hover | **Bagus sebagai distribusi awal**, tetapi warna berdasarkan count mengulang tinggi bar dan tidak menambah informasi. |
| 10 | `impact_by_usage()` `778-820` | 100% stacked bar `Overall_Impact` menurut `Daily_Usage_Category` | Normalized count; urutan usage dan impact eksplisit; hover | **Perlu perbaikan**. Insight kuat dan urutan benar, tetapi tooltip belum menampilkan persentase, palet `reds` tidak semantik untuk Beneficial/Neutral/Negative, dan tinggi 100 terlalu pendek. |
| 11 | `corr_chart()` `824-880` | Heatmap korelasi 8 variabel numerik | Korelasi pandas; hover | **Perlu perbaikan**. Heatmap tepat dan skala -1 sampai +1 benar, tetapi memakai raw CSV, tidak menampilkan pairwise 
`, dan label 8 x 8 dapat terlalu padat pada ukuran 300 x 300. |
| 12 | `mental_box()` `884-918` | Boxplot `Mental_Health_Index` menurut `Daily_Usage_Category` | Distribusi/median/IQR; tanpa tooltip | **Bagus secara tipe chart, perlu polishing**. Berguna untuk melengkapi mean, tetapi tinggi 125 terlalu pendek, tidak ada 
`, dan tidak ada judul chart. |
| 13 | `platform_impact()` `922-963` | 100% stacked bar `Overall_Impact` menurut `Primary_Platform` | Normalized count; urutan impact; hover | **Perlu perbaikan**. Pertanyaan tepat, tetapi count dan share belum dibedakan dalam tooltip, warna merah berurutan menyesatkan untuk kategori nominal, dan `sort="-x"` pada stack normalized sebaiknya diganti dengan urutan eksplisit atau sorting berdasarkan total 
` yang dihitung terpisah. |
| 14 | `stress_by_comparison()` `967-1000` | Boxplot `Perceived_Stress_Score` menurut `Social_Comparison_Frequency` | Complete-case implisit untuk stress; urutan ordinal eksplisit | **Perlu perbaikan**. Tipe chart sesuai, tetapi valid 
` tidak terlihat, tinggi 100 terlalu pendek, dan missingness outcome tidak dijelaskan. |
| 15 | `weekend_hist()` `1004-1044` | Histogram `Weekend_Extra_Hours` | Bin step 0,5; hover | **Bagus sebagai eksplorasi tambahan**, tetapi warna count redundan, tidak ada judul chart, dan belum menghubungkan weekend extra hours ke outcome. |

**Catatan chart audit lama yang tidak aktif:** chart distribusi usia (`Age`) yang dahulu dicatat sebagai chart #2 sekarang hanya tersisa sebagai komentar pada cell `70-104`; tabel di atas hanya menginventarisasi output aktif.

## 2. Tabel pemetaan saran audit dan perubahan

### Definisi kategori dan jumlah

Untuk menghindari ambiguitas, satu item berarti satu rekomendasi/keputusan yang dapat diverifikasi dari kode. Kategori **A** berarti inti saran audit sudah diwujudkan, walaupun masih ada kekurangan yang ditulis di status. Kategori **B** berarti implementasi inti belum terlihat dari kode; alasan pemilik sengaja melewati saran tidak dapat dipastikan dari file. Kategori **C** berarti perubahan tersebut tidak tertulis sebagai rekomendasi audit lama dan merupakan pilihan implementasi pemilik.

**Jumlah item pada tabel: A = 12, B = 12, C = 4.**

| ID | Saran/perubahan | Kategori | Status | Penilaian dan referensi |
|---|---|---|---|---|
| A-01 | Mengarahkan jalur utama notebook ke CSV bersih | A | Sebagian diikuti | Polars memakai clean CSV pada `35-37`; jalur pandas masih raw dan dibahas pada B-01. |
| A-02 | Menggabungkan konsep chart GPA lama menjadi satu scatter record-level | A | Diikuti | `daily_usage_gpa_relation()` pada `141-207` memakai titik raw dan satu composite chart. |
| A-03 | Mengganti pie academic level dan platform dengan bar | A | Diikuti | Cell arc lama menjadi komentar pada `284-349`; chart aktif memakai bar pada `211-281`. |
| A-04 | Menghapus chart device/late-night yang misleading | A | Sebagian diikuti | Cell arc lama pada `107-137` tidak aktif lagi. Namun chart pengganti late-night x impact belum dibuat. |
| A-05 | Menetapkan urutan kategori yang penting | A | Diikuti | `usage_order`, `impact_order`, dan `comparison_order` digunakan pada `780-781`, `969`, serta encoding terkait. |
| A-06 | Mengubah chart sleep quality menjadi line + point | A | Diikuti sebagian | `mark_line` dan `mark_point` ada pada `361-374`; valid 
`, judul, dan definisi skor belum ada. |
| A-07 | Menambah distribusi penggunaan | A | Diikuti | `usage_hist()` pada `736-774` memakai bin dan count. Distribusi sleep, mental health, dan GPA belum lengkap. |
| A-08 | Menambah impact menurut usage category | A | Diikuti sebagian | `impact_by_usage()` pada `778-820` benar-benar 100% stacked; dimensi `Late_Night_Usage` belum masuk. |
| A-09 | Menambah heatmap korelasi | A | Diikuti | `corr_chart()` pada `824-880` menghasilkan 64 sel dengan skala -1 sampai +1. Sumber datanya masih raw. |
| A-10 | Menambah distribusi outcome menurut usage band | A | Diikuti sebagian | `mental_box()` pada `884-918` ada; boxplot sleep duration, GPA, dan stress belum disediakan sebagai panel lengkap. |
| A-11 | Menambah perbandingan segment/platform/social comparison/weekend | A | Diikuti sebagian | `platform_impact()`, `stress_by_comparison()`, `weekend_hist()`, serta chart gender/device ada. 
`/uncertainty belum ada dan outcome menurut gender/age belum lengkap. |
| A-12 | Memasang selection yang sebelumnya hanya dideklarasikan | A | Diikuti sebagian | Ada `.add_params()` dan `.transform_filter()` pada banyak composite chart. Interaksi masih lokal per chart, bukan filter dashboard global. |
| B-01 | Semua jalur data, termasuk korelasi, memakai clean CSV | B | Belum selesai | `Social_media_impact_on_life_pd` membaca raw pada `27-31` dan digunakan oleh `corr_chart()` pada `824-843`. |
| B-02 | Menampilkan valid 
` dan missingness pada outcome | B | Belum diikuti | Tidak ada KPI/chart aktif yang memberi `valid_n` stress/GPA; boxplot dan scatter hanya menghilangkan null secara implisit. |
| B-03 | Menambah trendline dan mengatasi overlap scatter | B | Belum diikuti | Scatter pada `147-161`, `429-443`, dan `501-515` hanya `mark_point`, tanpa opacity kecil, size terkontrol, bin, atau regression line. |
| B-04 | Filter global untuk dimensi utama | B | Belum diikuti | Tidak ada parameter/filter bersama untuk academic level, gender, platform, device, age group, usage category, dan late-night. |
| B-05 | Klik platform pada bar profil memfilter scatter outcome | B | Belum diikuti | Brush saat ini memfilter bar platform atau age count, bukan selection platform yang digunakan lintas scatter outcome. |
| B-06 | Menghapus chart usia-penggunaan dari dashboard utama | B | Belum diikuti | `daily_usage_to_age_and_device()` tetap aktif pada `641-711` dan menggunakan `mark_line`. Belum ada pemisahan main view vs drill-down. |
| B-07 | Menampilkan impact menurut `Late_Night_Usage` | B | Belum diikuti | `impact_by_usage()` hanya memakai `Daily_Usage_Category`; `Late_Night_Usage` tidak menjadi dimensi chart aktif. |
| B-08 | Melengkapi distribusi variabel utama | B | Belum diikuti sepenuhnya | Yang ada hanya histogram usage dan weekend serta boxplot mental. Histogram/boxplot sleep, GPA, dan outcome lain belum lengkap. |
| B-09 | Judul chart, subtitle, definisi satuan, dan catatan non-kausal | B | Belum diikuti | Axis title cukup banyak, tetapi chart `.properties(title=...)`, subtitle naratif, dan catatan korelasi vs kausalitas tidak ditemukan pada chart aktif. |
| B-10 | 
` per subgroup dan uncertainty/CI atau median-IQR | B | Belum diikuti | Bar mean gender/device, sleep quality, dan age/device tidak menampilkan 
` atau interval; subgroup kecil tidak diberi peringatan. |
| B-11 | Membersihkan cell kosong yang berisi kode lama | B | Belum diikuti | `marimo check` masih memberi warning pada baris 70, 107, 284, dan 318. Menunda penghapusan dapat dimengerti karena notebook existing harus dijaga, tetapi versi berikutnya sebaiknya dibersihkan. |
| B-12 | Mempertahankan chart distribusi usia audit lama | B | Belum diikuti | Kode chart usia pada cell `70-104` hanya komentar; tidak ada chart usia aktif atau pengganti `Age_Group` di notebook terbaru. Audit lama menilai distribusi usia perlu dipertahankan sebagai profil sampel. |
| C-01 | Mengekspor setiap chart otomatis ke folder JSON | C | Inisiatif pemilik | Setiap fungsi chart memanggil `.to_json(format='vega')` dan menulis file. Audit lama hanya membahas kesiapan web, bukan kewajiban ekspor otomatis. |
| C-02 | Menambah hover pointerover pada chart tambahan | C | Inisiatif pemilik | `usage_hist`, `impact_by_usage`, `corr_chart`, `platform_impact`, dan `weekend_hist` memakai selection hover. Ini memberi feedback visual, tetapi tidak menambah informasi jika tooltip sudah cukup. |
| C-03 | Mengimplementasikan KPI sebagai Altair `mark_text` statis | C | Inisiatif pemilik, kualitas belum cukup | Bentuk ini berbeda dari rancangan KPI dinamis/coverage yang direkomendasikan audit. Implementasi ada pada `715-732`, tetapi nilainya hardcoded. |
| C-04 | Membuat linked count panel berdasarkan brush | C | Inisiatif desain | Chart GPA menautkan selection ke count platform; chart sleep/mental menautkan selection ke count age. Ini berguna untuk demo interaksi, tetapi belum sama dengan filter outcome lintas dashboard. |

Git hanya memiliki satu commit (`9b7c4ad first commit`). `git diff` read-only menunjukkan perubahan notebook yang terdeteksi terutama: path Polars ke clean CSV, menambahkan ukuran pada KPI text, dan memberi title pada tooltip heatmap. Seluruh JSON juga berubah sebagai hasil ekspor ulang. Tidak ada bukti dari Git bahwa semua rekomendasi audit sudah diimplementasikan.

## 3. Tanggapan kategori A: yang sudah diikuti

### A-01 dan A-02: sumber utama dan chart GPA

Perubahan ke `Social_media_impact_on_life_clean.csv` pada `35-37` benar dan mencegah notebook membuat ulang `Daily_Usage_Category`. Scatter GPA sekarang memakai field record-level pada `147-161`, sehingga tidak lagi menyamakan titik dengan mean per kelompok. Ini sesuai maksud audit.

Masih ada dua perbaikan yang harus menyertai keputusan ini:

1. Karena GPA memiliki 85 missing, jumlah titik yang terlihat bukan 4.500. Judul/subtitle atau KPI harus menyatakan `valid n = 4.415`.
2. Brush memfilter bar platform pada `173-175`, tetapi bar tersebut hanya menjawab “platform apa yang dimiliki oleh titik terpilih”. Ia belum menjawab “bagaimana GPA atau outcome berubah menurut platform”. Label panel sebaiknya menyatakan fungsi drill-down tersebut secara eksplisit.

### A-03 dan A-04: penggantian pie dan penghapusan chart misleading

Mengubah komposisi menjadi grouped/horizontal bar adalah keputusan yang lebih baik untuk pengguna yang belum berpengalaman dengan BI. Bar memudahkan membandingkan panjang kategori dan menghindari masalah tujuh slice pada platform.

Cell pie lama untuk device/late-night, academic level, dan platform sudah tidak aktif karena seluruh kodenya dikomentari. Ini memperbaiki masalah chart `valid(Late_Night_Usage)`, yang sebelumnya hanya akan menghitung non-null, bukan jumlah `True`. Namun penghapusan tanpa pengganti membuat dashboard kehilangan satu pertanyaan penting: apakah komposisi impact berbeda antara pengguna late-night dan non-late-night. Pengganti 100% stacked bar perlu masuk pada prioritas High.

### A-05 dan A-06: urutan kategori dan sleep quality

Urutan `Daily_Usage_Category` dan `Overall_Impact` sudah ditulis eksplisit. `Social_Comparison_Frequency` juga memakai urutan `Never` sampai `Always` pada `969-974`. Ini mencegah urutan alfabet yang dapat menyesatkan.

Line + point pada `361-384` tepat untuk skor sleep quality 1-5 yang bersifat ordinal. Namun kode mendefinisikan `Sleep_Quality_Score` sebagai `quantitative`, sehingga subtitle perlu menyatakan bahwa garis hanya merangkum lima kategori berurutan, bukan membuktikan skala kontinu. Tambahkan valid 
` per skor karena agregasi mean saja dapat menyembunyikan grup yang kecil.

### A-07 sampai A-11: chart tambahan

Chart tambahan sudah memperluas dashboard secara nyata:

- `usage_hist()` menjawab distribusi pemakaian harian.
- `impact_by_usage()` memperlihatkan perubahan komposisi impact menurut band penggunaan.
- `corr_chart()` memberi ringkasan hubungan numerik.
- `mental_box()` melengkapi mean dengan median, kuartil, dan sebaran mental health.
- `platform_impact()` memberi perbandingan komposisi impact antar platform.
- `stress_by_comparison()` menghubungkan social comparison dengan stress.
- `weekend_hist()` memberi eksplorasi tambahan.

Nilai analitisnya baik, tetapi implementasinya masih merupakan **proof of concept**, bukan dashboard produksi. Missing utama adalah valid 
`, uncertainty, judul naratif, dan hubungan late-night dengan outcome.

### A-12: selection sudah benar-benar dipasang, tetapi masih lokal

Berbeda dari audit lama yang menemukan selection tidak dipasang, notebook sekarang menggunakan `.add_params()` dan `.transform_filter()` pada composite chart. Misalnya brush dideklarasikan pada `144` dan dipasang pada `162`, lalu digunakan untuk filter pada `173-175`. Ini merupakan perbaikan nyata.

Batasannya:

- Selection pada chart GPA tidak otomatis memfilter chart mental health atau sleep duration lain.
- Selection pada satu file JSON tidak otomatis terhubung dengan file JSON lain.
- KPI tidak memakai selection apa pun.
- Tidak ada satu state filter global yang dibagikan ke semua visualisasi.

Dengan demikian, interaktivitas lokal sudah berfungsi secara logika, tetapi arsitektur dashboard belum menjadi linked dashboard.

## 4. Tanggapan kategori B: yang belum diikuti dan keputusan yang disarankan

### B-01: konsistensi data source — **wajib dikerjakan**

`corr_chart()` membaca raw CSV melalui `Social_media_impact_on_life_pd` pada `27-31` dan `824-843`. Saat ini hasil numeriknya masih dapat sama karena clean CSV hanya menambah kolom helper dan flag, tetapi sumber berbeda tetap berisiko. Jika preprocessing kelak melakukan koreksi tipe atau standardisasi, heatmap akan menampilkan dunia data yang berbeda dari chart lain.

Saran: baca clean CSV sekali saja, lalu gunakan Polars untuk chart dan buat dataframe pandas dari clean dataframe hanya untuk korelasi bila memang diperlukan. Jangan membaca raw CSV di notebook dashboard.

### B-02: valid 
` dan missingness — **wajib dikerjakan**

Altair akan mengabaikan null saat membuat mark atau agregasi outcome. Itu adalah perilaku yang benar secara teknis, tetapi menyesatkan jika pengguna melihat mean tanpa denominator. Contoh denominator yang sudah diverifikasi:

- Stress: valid 
 = 4.454`, missing = 46.
- GPA: valid 
 = 4.415`, missing = 85.
- Korelasi Daily Usage–Stress: pairwise 
 = 4.454`.
- Korelasi Daily Usage–GPA: pairwise 
 = 4.415`.

Saran minimal:

- Tooltip outcome menggunakan `count` pada field outcome, bukan `count(Student_ID)`.
- Subtitle menyatakan `Rata-rata; n adalah jumlah nilai valid`.
- KPI memperlihatkan missing rate dan valid 
`.
- Heatmap mempunyai tabel/tooltip pairwise 
` yang terpisah atau dapat diakses.

### B-03: trendline dan overlap — **wajib dikerjakan untuk tiga scatter utama**

Scatter pada GPA, sleep duration, dan mental health tidak mempunyai trendline atau opacity. Dengan 4.500 titik, overlap dapat membuat kepadatan terlihat seperti pola yang lebih kuat atau lebih lemah dari keadaan sebenarnya. Audit meminta trendline/opacity dan saran ini belum tampak di kode.

Contoh pola Altair untuk clean pandas dataframe:

```python
base = alt.Chart(df)  # tambahkan .transform_filter(global_filter) bila parameter filter sudah dibuat
points = base.mark_circle(size=28, opacity=0.30).encode(
    x=alt.X("Daily_Usage_Hours:Q", title="Daily usage (hours)"),
    y=alt.Y("Mental_Health_Index:Q", title="Mental health index"),
    tooltip=[
        "Student_ID:N",
        alt.Tooltip("Daily_Usage_Hours:Q", title="Daily usage (hours)", format=".2f"),
        alt.Tooltip("Mental_Health_Index:Q", title="Mental health index", format=".0f"),
    ],
)
trend = base.transform_regression(
    "Daily_Usage_Hours", "Mental_Health_Index"
).mark_line(color="#333333")
mental_relation = (points + trend).properties(
    title="Daily usage and mental health index"
)
```

Trendline harus diberi label sebagai asosiasi observasional, bukan efek kausal.

### B-04 dan B-05: filter global serta linked chart lintas outcome — **wajib dikerjakan sebelum Laravel**

Selection yang sekarang ada hanya berlaku di composite chart masing-masing. Untuk pengalaman dashboard, buat satu state filter yang dipakai oleh KPI, profil, hubungan, impact, dan boxplot. Minimal dimensinya: `Academic_Level`, `Gender`, `Primary_Platform`, `Device_Type`, `Age_Group`, `Daily_Usage_Category`, dan `Late_Night_Usage`.

Untuk linked chart, selection platform sebaiknya dideklarasikan satu kali dan digunakan pada bar platform serta scatter outcome. Hindari membuat selection dengan nama berbeda untuk setiap chart jika tujuannya adalah satu filter bersama.

### B-06: chart usia-penggunaan — **boleh dipindah ke drill-down, jangan menjadi visual utama**

Audit lama meminta chart ini dihapus dari dashboard utama karena `Age` diskret dan hubungan dengan usage sangat kecil. Kode saat ini tetap memakai `mark_line()` pada `650-658`. Mempertahankannya sebagai eksplorasi internal masih masuk akal, tetapi tampilkan sebagai point/mean per usia di halaman drill-down, bukan sebagai bukti tren.

Temuan data yang mendukung keputusan ini adalah korelasi `Age`–`Daily_Usage_Hours` sekitar **-0,030**, jauh lebih kecil daripada hubungan usage dengan mental health, sleep, stress, dan GPA.

### B-07: late-night impact — **wajib dikerjakan**

Data memiliki 2.644 `Late_Night_Usage=True` dan 1.856 `False`, tetapi tidak ada chart aktif yang membandingkan `Overall_Impact` menurut status tersebut. `impact_by_usage()` hanya memakai `Daily_Usage_Category` pada `785-792`.

Tambahkan panel 100% stacked bar:

```python
late_impact = alt.Chart(df).mark_bar().encode(
    x=alt.X("Late_Night_Usage:N", title="Late-night usage"),
    y=alt.Y("count():Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
    color=alt.Color(
        "Overall_Impact:N",
        scale=alt.Scale(
            domain=["Beneficial", "Neutral", "Negative"],
            range=["#2ca25f", "#9e9e9e", "#de2d26"],
        ),
        title="Overall impact",
    ),
    tooltip=[
        "Late_Night_Usage:N",
        "Overall_Impact:N",
        alt.Tooltip("count():Q", title="n"),
    ],
).properties(title="Overall impact by late-night usage")
```

Tambahkan persentase dan 
` pada tooltip; jangan menyimpulkan late-night menyebabkan impact.

### B-08: distribusi lengkap variabel utama — **sebaiknya dikerjakan, tetapi boleh dipisah sebagai drill-down**

`usage_hist()` dan `weekend_hist()` sudah ada. Namun audit meminta distribusi sebelum perbandingan outcome, termasuk sleep duration, mental health, dan GPA. Jika semua chart ditaruh di halaman utama, dashboard akan terlalu padat. Keputusan yang lebih baik adalah mempertahankan usage histogram di halaman utama dan memindahkan distribusi outcome lain ke halaman “Detail data”.

### B-09: judul, subtitle, satuan, dan catatan kausalitas — **wajib dikerjakan**

Axis title cukup banyak, tetapi judul chart naratif hampir tidak ada. Misalnya, pengguna perlu melihat “Daily usage and mental health index” bukan hanya dua nama field. Tambahkan catatan dashboard:

> Hubungan pada data ini bersifat observasional. Korelasi tidak membuktikan sebab-akibat. Nilai mental health, stress, dan impact tidak boleh ditafsirkan sebagai diagnosis klinis atau efek kausal.

Tambahkan juga keterangan bahwa data tidak mempunyai metadata sampling/periode survei di file yang diperiksa. Hindari narasi seperti “media sosial menurunkan GPA”; gunakan “penggunaan lebih tinggi berasosiasi dengan GPA lebih rendah pada data ini”.

### B-10: 
` subgroup dan uncertainty — **wajib untuk pembandingan yang dipublikasikan**

Jumlah subgroup bervariasi, misalnya `LinkedIn` hanya 96, `Tablet` 129, `Non-Binary` 122, `Prefer not to say` 93, dan `Postgraduate` 246. Tinggi bar tanpa denominator dapat memberi kesan kepastian yang tidak layak.

Minimal tampilkan 
` dan valid 
`; untuk halaman analisis, tambahkan median/IQR atau confidence interval. Jika belum ingin menambahkan CI, setidaknya urutkan output berdasarkan 
`, beri peringatan subgroup kecil, dan jangan memakai bahasa “terbaik/terburuk”.

### B-11: cell kosong — **prioritas rendah, dikerjakan saat ada revisi notebook berikutnya**

Empat cell comment-only membuat `marimo check` memberi warning. Ini bukan bug analisis dan tidak perlu menyentuh notebook pada review ini. Pada revisi berikutnya, hapus cell lama atau pindahkan dokumentasi ke Markdown agar notebook lebih mudah dirawat.

### B-12: distribusi usia — **sebaiknya dikerjakan atau dipindah ke profil/drill-down**

Audit lama menilai distribusi `Age` sebagai chart profil yang layak dipertahankan. Pada notebook terbaru, cell `70-104` hanya berisi kode yang dikomentari, dan tidak ada chart aktif yang menggantikannya dengan `Age_Group`. Jadi, saran ini belum diikuti. Jika ruang halaman utama terbatas, gunakan bar `Age_Group` sebagai versi ringkas di bagian profil sampel atau pindahkan distribusi usia detail ke drill-down.

## 5. Tanggapan kategori C: perubahan atas inisiatif pemilik

### C-01: ekspor JSON otomatis

Ekspor otomatis per chart membantu membuat artefak untuk eksperimen web. Namun format yang dipakai adalah `format='vega'`, sehingga JSON yang disimpan adalah **compiled Vega v6**, bukan source spec Vega-Lite yang mudah diedit. Penggunaan ini cocok sebagai snapshot/eksperimen, bukan sebagai kontrak API production.

### C-02: hover pada chart tambahan

Hover selection pada histogram, stacked bar, dan heatmap memberi respons visual. Nilainya paling jelas pada heatmap dan stacked bar jika tooltip juga menunjukkan informasi yang lengkap. Pada histogram, warna berdasarkan count sudah memetakan informasi yang sama dengan tinggi bar, sehingga opacity hover hanya menjadi polish.

### C-03: KPI `mark_text`

Membuat KPI sebagai chart adalah eksperimen yang wajar, tetapi implementasi sekarang hardcoded dan tidak mendukung filter. Di web, KPI lebih tepat menjadi HTML card dari endpoint summary. Evaluasi detailnya ada pada bagian 6.

### C-04: linked count panel

Panel count usia/platform di bawah scatter merupakan pilihan eksplorasi yang sah. Ia membantu pengguna melihat komposisi record yang sedang dipilih. Namun panel tersebut tidak boleh disebut sebagai outcome analysis dan jangan menggantikan chart yang benar-benar membandingkan outcome antar platform/usia.
## 6. Review KPI dan rancangan KPI yang diusulkan

### 6.1 Apakah angka KPI sekarang benar?

Ya, angka yang ditulis pada `715-718` cocok dengan perhitungan ulang dari data bersih:

| KPI sekarang | Tampil | Hasil hitung ulang | Status |
|---|---:|---:|---|
| Record | 4.500 | 4.500 | Benar |
| Mean daily usage | 5,30 jam | 5,2959 jam | Benar setelah pembulatan |
| Mean sleep | 6,70 jam | 6,7013 jam | Benar setelah pembulatan |
| Beneficial share | 81,8% | 3.681 / 4.500 = 81,8% | Benar |

Masalahnya bukan angka snapshot, melainkan provenance dan coverage:

- Nilai dibuat langsung sebagai string pada `718`, bukan dihitung dari `Social_media_impact_on_life`.
- Tidak ada mean/valid 
` untuk `Perceived_Stress_Score` dan `Academic_Performance_GPA`.
- Tidak ada missing rate.
- Tidak ikut berubah jika filter/selection digunakan.
- `metric` hanya dipasang sebagai posisi `y`, sedangkan `axis=None` pada `722`; label KPI dapat tidak tampil sebagai pasangan label yang jelas.

### 6.2 Rancangan KPI Marimo

Pada cell import, `mo` sudah di-import pada baris 9 tetapi tidak dikembalikan pada `return` baris 17. Tambahkan `mo` ke dependency cell pada versi notebook berikutnya, atau import ulang di cell KPI. Contoh berikut memakai Polars clean dataframe dan menghasilkan KPI yang menghitung ulang setiap eksekusi:

```python
@app.cell

def _(mo, pl, Social_media_impact_on_life):
    df = Social_media_impact_on_life
    n = df.height

    mean_usage = df.select(pl.col("Daily_Usage_Hours").mean()).item()
    mean_sleep = df.select(pl.col("Sleep_Duration_Hours").mean()).item()
    mean_stress = df.select(pl.col("Perceived_Stress_Score").mean()).item()
    mean_gpa = df.select(pl.col("Academic_Performance_GPA").mean()).item()

    stress_valid_n = df.select(pl.col("Perceived_Stress_Score").count()).item()
    gpa_valid_n = df.select(pl.col("Academic_Performance_GPA").count()).item()
    beneficial_n = df.select(
        (pl.col("Overall_Impact") == "Beneficial").sum()
    ).item()
    beneficial_share = beneficial_n / n if n else None

    mo.hstack(
        [
            mo.stat(f"{n:,}", "Record", f"Semua record terpilih"),
            mo.stat(f"{mean_usage:.2f} jam", "Rata-rata usage", f"n={n:,}"),
            mo.stat(f"{mean_sleep:.2f} jam", "Rata-rata sleep", f"n={n:,}"),
            mo.stat(
                f"{mean_stress:.2f}",
                "Rata-rata stress",
                f"valid n={stress_valid_n:,}; missing={n-stress_valid_n:,}",
            ),
            mo.stat(
                f"{mean_gpa:.2f}",
                "Rata-rata GPA",
                f"valid n={gpa_valid_n:,}; missing={n-gpa_valid_n:,}",
            ),
            mo.stat(
                f"{beneficial_share:.1%}",
                "Overall impact: Beneficial",
                f"n={n:,}",
            ),
        ],
        justify="start",
        gap=1,
        wrap=True,
    )
```

Catatan implementasi:

1. `filtered_df` harus menggantikan `df` jika filter global sudah dibuat. Dengan begitu KPI dan chart memakai populasi yang sama.
2. Bila suatu filter menghasilkan 
=0` atau valid 
=0`, tampilkan 
.a.` dan jangan membiarkan `mean()` terlihat seperti angka valid.
3. KPI dapat ditambah caption “data bersih, refresh terakhir …” jika pipeline sudah memiliki metadata refresh.
4. Jangan memakai `mo.stat` sebagai pengganti chart distribusi. KPI menjawab “berapa”, bukan “sebarannya bagaimana”.

### 6.3 Bentuk KPI yang cocok untuk Laravel

KPI tidak perlu dipaksa menjadi Vega-Lite. Laravel sebaiknya menerima response seperti:

```json
{
  "filters": {},
  "n": 4500,
  "metrics": {
    "daily_usage_mean": 5.2959,
    "sleep_duration_mean": 6.7013,
    "stress_mean": 13.5121,
    "mental_health_mean": 79.8731,
    "gpa_mean": 3.4293,
    "beneficial_share": 0.818
  },
  "valid_n": {
    "stress": 4454,
    "gpa": 4415
  },
  "missing_n": {
    "stress": 46,
    "gpa": 85
  }
}
```

Frontend Laravel/Blade dapat merender 
`, value, dan caption sebagai HTML cards. Ini lebih mudah dibaca, lebih mudah diakses, dan lebih mudah berubah saat filter dibandingkan `mark_text` yang berisi data inline.

## 7. Review folder JSON

### 7.1 Sinkronisasi nama file dengan notebook

Semua 14 target penulisan yang ditemukan di notebook mempunyai file JSON yang sesuai. Tidak ditemukan file target yang hilang atau file ekstra yang jelas stale berdasarkan nama dan kode saat ini.

| File JSON | Target tulis di notebook | Status nama/spec |
|---|---:|---|
| `daily_usage_gpa_relation.json` | `196-202` | Ada; sesuai composite GPA |
| `academic_and_platform_comp.json` | `270-276` | Ada; sesuai composite academic/platform |
| `daily_usage_sleep_quality_relation.json` | `407-413` | Ada |
| `daily_usage_sleep_duration_relation.json` | `480-486` | Ada |
| `daily_usage_mental_health_relation.json` | `552-558` | Ada |
| `daily_usage_to_gender_and_device.json` | `626-632` | Ada |
| `daily_usage_to_age_and_device.json` | `700-706` | Ada |
| `usage_hist.json` | `763-769` | Ada |
| `impact_by_usage.json` | `809-815` | Ada |
| `corr_chart.json` | `869-875` | Ada |
| `mental_box.json` | `907-913` | Ada |
| `platform_impact.json` | `952-958` | Ada |
| `stress_by_comparison.json` | `989-995` | Ada |
| `weekend_hist.json` | `1033-1039` | Ada |

Ini adalah sinkronisasi nama dan keberadaan. Ia belum membuktikan bahwa spec sudah siap dipakai sebagai kontrak web.

### 7.2 Validitas, schema, dan ukuran

Semua file dapat diparse sebagai JSON dengan decoder yang sesuai. Namun semuanya menggunakan root schema:

```text
https://vega.github.io/schema/vega/v6.json
```

Artinya file-file itu adalah **Vega v6 compiled specs**, bukan Vega-Lite source specs. Tidak ada root `encoding` Vega-Lite karena encoding sudah dikompilasi menjadi `marks`, `scales`, `signals`, dan transform.

Temuan ukuran/data:

- Folder JSON mempunyai 14 file dengan total sekitar **49.697.049 byte**.
- 13 file besar menanamkan **4.500 record** mentah, lengkap dengan sekitar 20 field, di `data.values`.
- `corr_chart.json` jauh lebih kecil, sekitar 15,6 KB, dan hanya menanamkan 64 nilai korelasi.
- Tidak ada `data.url`.
- Data yang tertanam memuat `Student_ID`; identifier tersebut tidak diperlukan untuk KPI atau chatbot.

Untuk web, menanamkan 4.500 record ke setiap spec akan membuat download, cache, versioning, dan kontrol privasi lebih buruk. Data sebaiknya dipisahkan dari spec.

### 7.3 Masalah encoding JSON

`usage_hist.json` dan `weekend_hist.json` tidak dapat didekode sebagai UTF-8. Keduanya baru dapat didekode dan diparse sebagai CP1252. Byte non-ASCII berasal dari label bin yang mengandung karakter dash yang ditulis oleh `open(..., "w")` tanpa `encoding="utf-8"`.

Dampaknya:

- Browser atau API yang mengasumsikan UTF-8 dapat gagal membaca dua file.
- JSON valid secara sintaks setelah dibaca sebagai CP1252, tetapi format encoding-nya tidak konsisten dengan file lain.

Saran untuk versi berikutnya: tulis file dengan `encoding="utf-8"`, atau lebih baik simpan source spec Vega-Lite dan data endpoint secara terpisah. File existing tidak diubah dalam review ini.

### 7.4 Interaktivitas dan kompatibilitas `vega-embed`

Spec compiled memuat `signals` untuk brush, legend selection, dan hover. Composite chart kemungkinan dapat dirender oleh runtime Vega yang kompatibel, tetapi perlu uji frontend nyata.

Hal yang tidak akan otomatis bekerja jika 14 file di-embed sebagai chart terpisah:

- selection dari satu file tidak mengubah chart pada file lain;
- KPI tidak terhubung karena tidak punya JSON;
- filter Python/Polars tidak menjadi state global;
- endpoint Laravel tidak menggantikan `data.values` yang sudah tertanam.

Untuk Laravel, lebih mudah memelihara source Vega-Lite:

```json
{
  "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
  "data": {"url": "/api/social-media/relationships?x=daily_usage&y=mental_health"},
  "mark": {"type": "circle", "opacity": 0.3},
  "encoding": {
    "x": {"field": "daily_usage", "type": "quantitative"},
    "y": {"field": "mental_health", "type": "quantitative"},
    "tooltip": [
      {"field": "daily_usage", "type": "quantitative"},
      {"field": "mental_health", "type": "quantitative"}
    ]
  }
}
```

Versi schema harus mengikuti runtime yang benar-benar dipasang di frontend; contoh di atas adalah pola, bukan instruksi untuk mengubah file existing.

### 7.5 Struktur data yang perlu dipisah untuk Laravel

Gunakan tiga lapisan:

1. **Spec source**: Vega-Lite JSON tanpa `data.values` besar. Berisi mark, encoding, scale, sort, tooltip, dan parameter yang benar-benar dibutuhkan.
2. **Data endpoint**: response agregat kecil atau titik yang sudah difilter. Untuk scatter, sediakan opsi sampling/binning jika jumlah titik besar.
3. **Metadata/config**: definisi metric, unit, urutan kategori, palet warna, minimum subgroup 
`, dan versi data.

Default API sebaiknya mengembalikan agregat. Raw `Student_ID` hanya boleh dikirim untuk drill-down yang memang dibutuhkan dan mempunyai kontrol akses; jangan dikirim ke OpenAI.
## 8. Bug, risiko, dan hal yang dapat menyesatkan

### Prioritas tinggi

1. **Sumber data bercabang.** Chart utama memakai clean CSV, heatmap memakai raw CSV. Ini berisiko membuat dashboard tidak reproducible setelah preprocessing berubah.
2. **KPI hardcoded.** Angka benar untuk snapshot sekarang, tetapi tidak refresh dan tidak mengikuti filter.
3. **Outcome missing tidak terlihat.** GPA dan stress dapat terlihat lebih lengkap daripada kenyataannya karena null diabaikan tanpa valid 
`.
4. **Tidak ada narasi kausalitas.** Korelasi usage dengan mental health, stress, sleep, dan GPA tidak boleh ditulis sebagai efek sebab-akibat.
5. **Palet `reds` untuk `Overall_Impact`.** Beneficial, Neutral, dan Negative adalah kategori nominal/semantik, bukan tingkat satu arah. Gunakan palet semantik divergen atau domain warna tetap.
6. **Late-night belum masuk analisis impact.** Ini menghilangkan dimensi yang disebut dalam audit dan tersedia di dataset.

### Prioritas menengah

7. **Scatter tidak memiliki trendline/opacity.** Tiga outcome utama kurang mudah dibaca pada 4.500 titik.
8. **Chart usia memakai garis.** `Age` diskret; garis dapat membuat hubungan kecil tampak sebagai tren kontinu.
9. **Tooltip panel pivot belum konsisten dengan agregasi garis.** Pada `daily_usage_to_age_and_device()`, garis memakai mean, sedangkan rule pivot menerima `Daily_Usage_Hours` tanpa deklarasi mean.
10. **Stack normalized dan sorting.** `sort="-x"` pada `platform_impact()` tidak cukup eksplisit untuk urutan berdasarkan total n sebelum normalisasi.
11. **Tinggi chart terlalu rendah.** `impact_by_usage` 100 px, `mental_box` 125 px, `platform_impact` 100 px, dan `stress_by_comparison` 100 px dapat membuat label dan interaksi sulit dibaca.
12. **Warna count redundan.** Histogram usage dan weekend memakai warna berdasarkan count yang sama dengan tinggi bar.
13. **Subgroup kecil tidak diberi uncertainty.** Platform, device, gender, level, dan kategori impact memiliki ukuran yang tidak seimbang.

### Prioritas rendah tetapi perlu dirapikan

14. **Empat cell komentar-only.** Tidak merusak analisis, tetapi menambah warning dan noise.
15. **JSON tidak konsisten UTF-8.** Dua file membutuhkan CP1252.
16. **JSON compiled terlalu besar.** Setiap chart membawa data mentah yang sama; ini tidak efisien untuk web.
17. **Tidak ada judul chart/subtitle.** Pengguna non-BI harus menebak pertanyaan yang dijawab chart.
18. **Heatmap tidak menyediakan pairwise n.** Nilai korelasi dengan stress/GPA dihitung pada pasangan data yang lebih sedikit daripada 4.500.

## 9. Saran lanjutan, gap analisis, dan layout final

### 9.1 Prioritas High

| Masalah | Mengapa penting | Saran konkret |
|---|---|---|
| Sumber data tidak tunggal | Hasil antar chart dapat berbeda setelah preprocessing berubah | Ubah `corr_chart()` agar memakai clean dataframe; jangan membaca raw CSV di notebook dashboard. |
| KPI statis dan coverage tidak terlihat | Angka inti tidak dapat dipercaya saat filter digunakan | Gunakan `mo.stat` + `mo.hstack`; tampilkan 
`, mean/median, valid 
`, missing rate, dan beneficial share. |
| Tidak ada filter global | Pengguna tidak dapat menjawab pertanyaan “bagaimana hasil pada segmen saya?” | Buat satu state filter untuk tujuh dimensi dan gunakan pada semua chart serta KPI. |
| Tidak ada trendline/n pada hubungan utama | Pola 4.500 titik sulit dibaca dan denominator outcome hilang | Tambahkan point opacity 0,25-0,40, regression line, tooltip valid 
`, dan subtitle non-kausal. |
| Late-night belum dianalisis | Saran audit penting masih kosong | Tambahkan 100% stacked impact menurut `Late_Night_Usage` dan, bila perlu, boxplot outcome. |
| Spec/data web masih tercampur | JSON 49,7 MB tidak efisien | Pisahkan Vega-Lite source spec, data endpoint, dan metadata/config. |

Contoh pola filter gabungan yang dapat dijadikan dasar, dengan nama parameter disesuaikan pada versi Altair yang dipakai:

```python
filters = alt.param(
    name="filters",
    select={"type": "point", "fields": ["Primary_Platform"]},
)

base = alt.Chart(df).add_params(filters).transform_filter(filters)
```

Untuk beberapa dropdown global, lebih aman membangun parameter UI Marimo lalu memfilter dataframe sebelum chart; satu selection Vega-Lite tidak otomatis menyediakan tujuh dropdown lintas file JSON.

### 9.2 Prioritas Medium

| Masalah | Saran |
|---|---|
| Outcome distribution belum lengkap | Tambahkan panel boxplot/violin untuk mental health, sleep duration, stress, dan GPA menurut usage category. Beri valid 
` per outcome. |
| Palet tidak semantik | Tetapkan satu domain warna `Overall_Impact`: Beneficial hijau, Neutral abu-abu, Negative merah. Tetapkan palette categorical stabil untuk platform/device. |
| Chart usia masih aktif | Pindahkan ke tab drill-down dan ubah menjadi point/mean per usia dengan 
`; jangan gunakan sebagai visual utama. |
| Segment comparison belum memiliki uncertainty | Sediakan mean + CI atau median/IQR; beri flag `small_n` ketika subgroup di bawah ambang yang disepakati. |
| Heatmap kurang informatif untuk missing | Tambahkan pairwise n pada tooltip atau tabel pendamping. |
| Judul terlalu teknis | Ganti dengan pertanyaan analisis, misalnya “Apakah usage harian berasosiasi dengan kesehatan mental?” |

### 9.3 Prioritas Low

| Masalah | Saran |
|---|---|
| Weekend histogram belum terhubung ke outcome | Tambahkan scatter/bin ringan hanya jika hubungan dengan outcome memberi insight tambahan. |
| Hover count redundan | Pertahankan hover hanya jika memberi tooltip yang lebih lengkap; jangan memakai warna sebagai duplikasi count. |
| Cell komentar-only | Hapus atau ubah menjadi Markdown pada revisi notebook berikutnya. |
| Semua chart diekspor sebagai compiled Vega | Simpan source Vega-Lite versioned untuk web; compiled Vega boleh menjadi artefak uji, bukan sumber utama. |

### 9.4 Gap analisis yang masih tersisa

1. **Late-night x impact/outcome** belum ada.
2. **GPA, stress, sleep duration, dan mental health menurut usage category** belum lengkap dalam bentuk distribusi yang konsisten.
3. **Valid 
` dan missing rate per filter/subgroup** belum terlihat.
4. **Perbandingan outcome menurut platform, gender, dan age group** belum lengkap; saat ini sebagian besar yang ditampilkan adalah mean usage atau komposisi impact.
5. **Uncertainty** belum ada. Dashboard hanya menampilkan point estimate.
6. **Korelasi vs kausalitas** belum dijelaskan dalam notebook.
7. **Kualitas sampling** tidak dapat dinilai karena CSV tidak mempunyai metadata periode, metode sampling, atau data dictionary yang lengkap.
8. Pola `Overall_Impact` menurut usage sangat terstruktur: `<3 hours` semuanya Beneficial, sedangkan `10+ hours` didominasi Neutral/Negative. Ini perlu disebut sebagai pola pada dataset dan kemungkinan aturan pembentukan label, bukan bukti efek dunia nyata.

### 9.5 Usulan layout final

Urutan dari atas ke bawah:

1. **Header dan metodologi singkat**
   - Judul, sumber, ukuran data, tanggal refresh jika ada.
   - Catatan observasional dan non-kausal.
2. **Filter global**
   - Academic level, gender, platform, device, age group, usage category, late-night.
   - Tombol reset dan indikator filter aktif.
3. **KPI dan coverage**
   - Record terpilih.
   - Mean/median daily usage.
   - Mean sleep.
   - Mean mental health.
   - Mean stress + valid n.
   - Mean GPA + valid n.
   - Beneficial share.
   - Missing rate stress/GPA.
4. **Profil sampel**
   - Bar age group, academic level, gender, platform, dan device seperlunya.
   - Jangan memakai semua sebagai pie.
5. **Pola penggunaan**
   - Histogram daily usage.
   - Share late-night.
   - Weekend extra hours sebagai panel sekunder.
6. **Hubungan utama dengan outcome**
   - Daily usage vs mental health.
   - Daily usage vs sleep duration.
   - Daily usage vs GPA.
   - Semua memakai trendline, opacity, tooltip, valid 
`, dan catatan korelasi.
7. **Outcome menurut segmen**
   - Boxplot outcome menurut usage category.
   - 100% stacked impact menurut usage category dan late-night.
   - Impact menurut platform dengan total n.
8. **Korelasi dan kualitas data**
   - Heatmap korelasi + pairwise n.
   - Ringkasan missing, subgroup kecil, dan keterbatasan data.
9. **Drill-down**
   - Age/device line atau point.
   - Distribusi outcome lengkap.
   - Linked exploratory charts yang tidak perlu memenuhi halaman utama.

Tidak semua 15 output sekarang perlu tampil di halaman utama. Pilih chart yang menjawab pertanyaan dan pindahkan chart exploratory ke drill-down agar pengguna baru tidak melihat terlalu banyak panel sekaligus.

## 10. Kesiapan pindah ke Laravel

### 10.1 Chart yang relatif siap diekspor setelah dipisahkan dari data

Chart berikut bersifat deklaratif dan mudah dibuat sebagai Vega-Lite source spec dengan data dari endpoint:

- histogram daily usage dan weekend extra hours;
- 100% stacked bar impact by usage/late-night/platform;
- boxplot outcome menurut usage category/social comparison;
- heatmap korelasi;
- scatter dengan trendline;
- bar segment dengan count dan valid 
`.

KPI sebaiknya tidak diekspor sebagai Vega-Lite. Render sebagai HTML card dari response summary.

**Status sinkronisasi saat ini:** semua 14 target penulisan JSON yang ditemukan di notebook memiliki file pasangan. Namun, itu hanya sinkronisasi nama/keberadaan; belum membuktikan bahwa spec dapat dipelihara atau bahwa perilaku interaksi cocok dengan frontend.

### 10.2 Bagian yang masih bergantung pada Python/Marimo

- KPI saat ini bergantung pada string hardcoded di Python.
- Korelasi dan reshape dilakukan dengan pandas sebelum chart dibuat.
- Derived fields berasal dari preprocessing Python.
- Selection lintas composite chart berada di satu spec compiled; selection tersebut tidak otomatis menjadi filter global Laravel.
- JSON yang ada memasukkan data mentah, bukan `data.url`.

Sebelum membuat frontend, tetapkan pipeline backend yang melakukan filter, grouping, valid 
`, missingness, dan korelasi secara konsisten dengan notebook.
### 10.3 Endpoint API yang disarankan

Semua endpoint menerima filter yang sama dan mengembalikan metadata 
`/`valid_n` bila relevan:

- `GET /api/social-media/options`
  - Nilai dan urutan kategori untuk filter.
- `GET /api/social-media/summary`
  - KPI, 
`, valid 
`, missing count/rate, dan metadata refresh.
- `GET /api/social-media/distributions?metric=daily_usage`
  - Bin, count, share, lower/upper bound bin.
- `GET /api/social-media/segments?dimension=platform&metric=mental_health`
  - Mean, median, valid 
`, total 
`, dan CI/IQR jika tersedia.
- `GET /api/social-media/impact-by?dimension=usage_category`
  - Count dan proporsi Beneficial/Neutral/Negative.
- `GET /api/social-media/relationships?x=daily_usage&y=mental_health`
  - Titik terfilter atau bin, correlation, valid 
`, dan trendline metadata.
- `GET /api/social-media/correlation-matrix`
  - Matrix `r` serta pairwise 
` untuk setiap pasangan.
- `GET /api/social-media/quality`
  - Missing rate, duplicate count, domain range, versi pipeline, dan refresh timestamp.

Untuk performa, default endpoint sebaiknya mengembalikan agregat. Scatter raw hanya dikirim bila filter cukup kecil atau memakai sampling yang terdokumentasi.

### 10.4 Konteks statistik untuk chatbot OpenAI

Chatbot sebaiknya memakai tool/function backend yang mengembalikan hasil query terstruktur, bukan diberi seluruh CSV. Contoh payload unfiltered yang angkanya sesuai data bersih saat ini:

```json
{
  "filters": {},
  "n": 4500,
  "valid_n": {
    "stress": 4454,
    "gpa": 4415
  },
  "missing_n": {
    "stress": 46,
    "gpa": 85
  },
  "summary": {
    "daily_usage_mean": 5.2959,
    "sleep_duration_mean": 6.7013,
    "mental_health_mean": 79.8731,
    "gpa_mean": 3.4293,
    "beneficial_share": 0.818
  },
  "group_comparison": [],
  "correlations": [],
  "limitations": [
    "observational data",
    "sampling metadata unavailable",
    "self-reported measures may be biased"
  ]
}
```

Untuk request yang memakai filter, backend harus menghitung ulang 
`, valid 
`, missing, mean/median, dan korelasi setelah filter diterapkan. Jangan menyalin denominator dari data unfiltered ke subgroup.

Fungsi backend yang berguna:

- `get_summary(filters)`;
- `compare_segments(dimension, metric, filters)`;
- `get_relationship(x, y, filters)`;
- `get_impact_distribution(dimension, filters)`;
- `get_data_dictionary()`.

Prompt/system policy chatbot harus mewajibkan:

- menyebut 
` dan `valid_n` saat membandingkan grup;
- menyebut korelasi bukan kausalitas;
- tidak menyebut `Mental_Health_Index` sebagai diagnosis klinis;
- tidak mengarang angka di luar response backend;
- mengakui subgroup kecil dan missingness;
- tidak mengirim `Student_ID` atau raw row ke model kecuali benar-benar diperlukan dan sudah dikendalikan.

API key OpenAI tetap berada di backend Laravel melalui environment variable, bukan di browser.

### Kesimpulan review

Notebook sudah bergerak dari kumpulan chart awal ke prototipe dashboard yang lebih beragam. Perbaikan paling jelas adalah penggunaan data bersih di jalur Polars, penggantian pie dengan bar, scatter record-level, heatmap korelasi, boxplot, stacked impact, dan selection lokal. Namun kualitas dashboard belum cukup meyakinkan untuk dipublikasikan karena KPI statis, valid 
` tidak terlihat, sumber data belum tunggal, tidak ada filter global, dan narasi korelasi belum dibatasi secara eksplisit. JSON saat ini berguna sebagai artefak eksperimen, tetapi perlu dipisah menjadi source Vega-Lite dan data API sebelum dipindahkan ke Laravel.
