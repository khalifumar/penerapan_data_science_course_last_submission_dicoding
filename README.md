# Proyek Akhir: Menyelesaikan Permasalahan Jaya Jaya Institut

## Business Understanding

### Background
Jaya Jaya Institut merupakan salah satu institusi pendidikan perguruan yang telah berdiri sejak tahun 2000. Hingga saat ini ia telah mencetak banyak lulusan dengan reputasi yang sangat baik. Akan tetapi, terdapat banyak juga siswa yang tidak menyelesaikan pendidikannya alias dropout.

Jumlah dropout yang tinggi ini tentunya menjadi salah satu masalah yang besar untuk sebuah institusi pendidikan. Oleh karena itu, Jaya Jaya Institut ingin mendeteksi secepat mungkin siswa yang mungkin akan melakukan dropout sehingga dapat diberi bimbingan khusus. Untuk membantu menyelesaikan permasalahan tersebut, analisis faktor pemicu dropout, pembuatan business dashboard untuk pemantauan rutin, serta prototipe sistem deteksi dini berbasis machine learning dibangun menggunakan dataset yang tersedia pada tautan berikut: [Jaya Jaya Institut Student Performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance).

### Permasalahan Bisnis

1. Faktor apa saja yang paling berhubungan dengan tingginya angka dropout mahasiswa di Jaya Jaya Institut?
2. Bagaimana bagian akademik dapat memonitor faktor-faktor risiko dropout tersebut secara rutin dan mudah dipahami?
3. Bagaimana bagian akademik dapat mendeteksi mahasiswa yang berisiko dropout lebih awal agar dapat segera diberikan pendampingan?

### Cakupan Proyek

- Menginspeksi kualitas data dan menganalisis faktor yang berhubungan dengan dropout (EDA dan uji statistik Chi-square serta Cramér's V).
- Menyiapkan dataset bersih (`students_dashboard.csv`) dan membuat business dashboard di Looker Studio untuk memonitor faktor-faktor risiko dropout.
- Membangun model machine learning (Logistic Regression dengan 12 fitur akademik dan administratif) untuk memprediksi risiko dropout, beserta prototipe aplikasi web Streamlit (`app.py`).
- Menyusun kesimpulan dan rekomendasi tindakan bagi pihak akademik Jaya Jaya Institut.

## Persiapan

**Sumber data:** [Jaya Jaya Institut Student Performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance) (`data.csv`, 4.424 mahasiswa, 37 kolom dengan pemisah `;`). Data tidak memiliki nilai kosong maupun duplikat. Distribusi status mahasiswa terdiri dari 2.209 *Graduate* (49,9%), 1.421 *Dropout* (32,1%), dan 794 *Enrolled* (17,9%). Pada pemodelan dan dashboard, status `Dropout` diberi label 1 dan selainnya (`Graduate` dan `Enrolled`) diberi label 0.

**Struktur folder:**

```
.
├── notebook.ipynb              # analisis EDA, uji statistik, dan pemodelan
├── app.py                      # prototipe aplikasi web Streamlit
├── README1.md                  # dokumentasi proyek
├── PANDUAN_LOOKER1.md          # panduan pembuatan dashboard Looker Studio
├── data.csv                    # dataset asli mahasiswa Jaya Jaya Institut
├── students_dashboard.csv      # data bersih untuk dashboard Looker Studio
└── model/
    └── dropout_model.joblib    # model hasil notebook
```

**Setup environment** (Python 3.9 sampai 3.11):

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas numpy scikit-learn matplotlib joblib streamlit jupyter
```

**Menjalankan notebook:**

```bash
jupyter notebook notebook.ipynb
```

Jalankan semua sel dari atas ke bawah (*Run All*). Notebook menghasilkan ulang `students_dashboard.csv` dan `model/dropout_model.joblib`.

**Menjalankan prototipe aplikasi prediksi (Streamlit):**

```bash
streamlit run app.py
```

Dashboard monitoring memakai Looker Studio, sehingga tidak memerlukan kredensial login lokal (lihat bagian Business Dashboard).

## Business Dashboard

**Link dashboard (Looker Studio, dapat diakses publik):** `<https://datastudio.google.com/reporting/ed014339-e3ad-4015-923e-fec9f5b48f28>`

> Catatan: Simpan tangkapan layar dashboard di folder proyek (misalnya `dashboard.png`) dan perbarui link di atas setelah dashboard dipublikasikan. Panduan lengkap pembuatan dashboard tersedia di [PANDUAN_LOOKER1.md](PANDUAN_LOOKER1.md).

**Tujuan:** membantu bagian akademik Jaya Jaya Institut melihat kelompok mahasiswa mana yang paling rentan dropout dan memonitor faktor-faktor pemicunya dalam satu halaman. Semua grafik menampilkan **dropout rate per kategori** (bukan sekadar jumlah), supaya kelompok kecil dan besar dapat dibandingkan secara adil. Data dihitung dari seluruh 4.424 mahasiswa.

**Komponen dashboard dan cara membacanya**

- **KPI:** Total Mahasiswa (4.424), Mahasiswa Dropout (1.421), dan Dropout Rate (32,1%).
- **Filter:** Program Studi, Jalur Masuk, Waktu Kuliah, Gender, Status Pembayaran, dan Beasiswa. Gunakan untuk menelusuri segmen tertentu, misalnya mahasiswa kelas malam atau penerima beasiswa.
- **Chart faktor (bar chart):** tinggi batang menunjukkan persentase mahasiswa yang dropout pada kategori tersebut, dibandingkan dengan rata-rata keseluruhan 32,1%.
- **Heatmap:** dropout rate pada kombinasi Status Pembayaran dan Beasiswa. Warna lebih pekat berarti risiko dropout lebih tinggi.

**Insight utama per chart**

| Chart | Insight |
|---|---|
| Status Pembayaran | Mahasiswa yang menunggak memiliki dropout rate 86,6% vs 24,7% yang membayar tepat waktu. |
| Status Utang (Debitur) | Mahasiswa berutang mengalami dropout 62,0% vs 28,3% yang tidak berutang. |
| Beasiswa | Bukan penerima beasiswa 38,7% dropout vs penerima beasiswa hanya 12,2%. |
| Program Studi | Tertinggi: Biofuel Production Technologies (66,7%, n=12), Equinculture (55,3%), Informatics Engineering (54,1%), Management (evening) (50,7%). Terendah: Nursing (15,4%). |
| Jalur Masuk | Jalur usia di atas 23 tahun 55,4% dan pemegang diploma/pendidikan tinggi lain 39,3% vs jalur umum (fase 1-3) 23,9%. |
| Waktu Kuliah | Kelas malam 42,9% dropout vs kelas siang 30,8%. |
| Gender | Laki-laki 45,1% dropout vs perempuan 25,1%. |
| Status Pernikahan | Mahasiswa berstatus Married (47,2%) dan Divorced (46,2%) jauh lebih tinggi daripada Single (30,2%). |
| Kelompok Usia | Usia 26-30 tahun (59,8%) dan 31+ tahun (53,6%) jauh lebih rentan dibanding usia 17-19 tahun (21,0%). |
| Nilai Penerimaan | Rentang terendah 095-109 memiliki dropout rate 48,3% dibanding rentang 130-139 sebesar 28,7%. |
| MK Lulus Semester 1 | 0 unit lulus mencapai 79,4% dropout vs 6+ unit lulus hanya 10,2%. |
| MK Lulus Semester 2 | 0 unit lulus mencapai 83,6% dropout vs 6+ unit lulus hanya 7,4%. |
| Nilai Rata-rata Semester 1 | Tanpa nilai (`00 tanpa nilai`) 79,4% dan nilai 01-11,9 sebesar 36,5% vs nilai 14+ hanya 10,3%. |
| Nilai Rata-rata Semester 2 | Tanpa nilai (`00 tanpa nilai`) 83,6% dan nilai 01-11,9 sebesar 32,8% vs nilai 14+ hanya 9,0%. |
| Status Pembayaran x Beasiswa | Mahasiswa bukan penerima beasiswa yang menunggak mencapai 89,0% dropout, menjadi kombinasi paling berisiko. |

## Menjalankan Sistem Machine Learning

**Model:** Logistic Regression (`C=1.0`, `class_weight="balanced"`) di dalam `Pipeline` bersama preprocessing (`StandardScaler` untuk fitur numerik dan `OneHotEncoder` untuk fitur kategorikal). Model menggunakan **12 fitur terpilih** (akademik semester 1 & 2 serta administrasi biaya/beasiswa/program studi) dengan ambang keputusan (*threshold*) 0,5. Performa model 12 fitur ini hampir setara dengan model 36 fitur penuh, namun jauh lebih ringkas dan praktis untuk diisi oleh staf akademik.

**Performa pada data uji (885 mahasiswa, 284 dropout):**

| Metrik | Nilai |
|---|---|
| Accuracy | 0,88 |
| Recall (kelas Dropout) | 0,85 |
| Precision (kelas Dropout) | 0,79 |
| F1-score (kelas Dropout) | 0,82 |
| ROC-AUC | 0,93 |

**Cara menjalankan aplikasi prediksi:**

```bash
streamlit run app.py
```

Aplikasi memuat `model/dropout_model.joblib` (atau melatih ulang otomatis dari `data.csv` jika berkas model belum tersedia/tidak cocok versi library-nya). Staf akademik dapat memilih *preset* contoh kasus atau mengisi formulir data akademik semester 1 & 2, status pembayaran, beasiswa, dan program studi untuk melihat probabilitas dropout, kategori risiko, serta faktor-faktor pendorong utamanya.

## Streamlit Cloud Link
`<https://resiko-dropout-mahasiswa.streamlit.app/>`

## Conclusion

Dropout rate keseluruhan di Jaya Jaya Institut adalah **32,1%** (1.421 dari 4.424 mahasiswa). Angka ini menunjukkan perlunya pemantauan rutin dan intervensi dini terhadap mahasiswa yang rentan.

**1. Faktor yang berhubungan dengan dropout (permasalahan bisnis 1).** Ringkasan faktor utama dan perbandingannya:

| Faktor | Kelompok berisiko | Dropout rate | Pembanding |
|---|---|---|---|
| Status pembayaran | Menunggak | 86,6% | Tepat waktu 24,7% |
| MK lulus semester 2 | 0 unit lulus | 83,6% | 6+ unit lulus 7,4% |
| MK lulus semester 1 | 0 unit lulus | 79,4% | 6+ unit lulus 10,2% |
| Status utang (debitur) | Berutang | 62,0% | Tidak berutang 28,3% |
| Kelompok usia | 26-30 tahun | 59,8% | 17-19 tahun 21,0% |
| Jalur masuk | Usia di atas 23 tahun | 55,4% | Jalur umum 23,9% |
| Program studi | Equinculture / Informatics Eng. | 55,3% / 54,1% | Nursing 15,4% |
| Waktu kuliah | Kelas malam | 42,9% | Kelas siang 30,8% |
| Gender | Laki-laki | 45,1% | Perempuan 25,1% |
| Beasiswa | Bukan penerima | 38,7% | Penerima beasiswa 12,2% |

Kombinasi paling berisiko adalah mahasiswa **bukan penerima beasiswa yang menunggak biaya kuliah** (89,0% dropout). Faktor makroekonomi dan demografi dasar seperti kebangsaan, status internasional, kebutuhan khusus, tingkat pengangguran, dan inflasi hampir tidak menunjukkan pengaruh yang berarti terhadap dropout.

**2. Monitoring (permasalahan bisnis 2).** Dashboard Looker Studio menampilkan KPI utama dan seluruh faktor di atas dalam bentuk dropout rate per kategori lengkap dengan filter interaktif, sehingga pihak akademik dapat memantau kelompok berisiko setiap saat.

**3. Deteksi dini (permasalahan bisnis 3).** Model Logistic Regression dengan 12 fitur mampu menangkap 85% mahasiswa yang benar-benar dropout (recall 0,85, precision 0,79, F1 0,82, ROC-AUC 0,93) melalui aplikasi Streamlit `app.py`.

**Keterbatasan:** (1) mahasiswa berstatus `Enrolled` (17,9%) belum memiliki hasil akhir sehingga dihitung sebagai bukan dropout; (2) hubungan yang ditemukan merupakan asosiasi statistik, bukan bukti sebab-akibat; (3) beberapa subkelompok memiliki ukuran sampel kecil (misalnya Biofuel Production Technologies, n=12); (4) model memerlukan data semester 1 dan 2 sehingga paling cocok digunakan sebagai sistem peringatan dini setelah semester 2 berjalan.

### Rekomendasi Action Items

1. **Sistem peringatan dini tunggakan biaya kuliah:** bangun notifikasi otomatis dan program konseling keuangan (cicilan fleksibel atau bantuan dana darurat) bagi mahasiswa yang mulai menunggak atau berstatus debitur, khususnya yang tidak menerima beasiswa.
2. **Intervensi akademik pasca-semester 1 & 2:** mahasiswa yang lulus kurang dari 4 mata kuliah atau memiliki rata-rata nilai rendah di semester 1 segera dijadwalkan untuk bimbingan dosen wali atau kelas remedial sebelum memasuki semester 2.
3. **Pendampingan khusus mahasiswa dewasa dan kelas malam:** sediakan jadwal konsultasi akademik di luar jam kerja serta materi pembelajaran fleksibel bagi mahasiswa usia 23+ tahun, berstatus menikah, dan mahasiswa kelas malam.
4. **Evaluasi program studi berisiko tinggi:** lakukan peninjauan kurikulum, beban SKS, dan tingkat kepuasan mahasiswa pada program studi dengan dropout rate di atas 50% (seperti Equinculture, Informatics Engineering, dan Management kelas malam).
5. **Perluas cakupan beasiswa berbasis kinerja dan kebutuhan:** prioritaskan bantuan beasiswa bagi mahasiswa dengan kendala finansial namun masih menunjukkan progres kelulusan mata kuliah yang baik.
6. **Gunakan `app.py` secara berkala:** jalankan skrining risiko dropout setiap akhir semester 2 oleh tim akademik untuk menyusun daftar prioritas mahasiswa yang membutuhkan pendampingan khusus.
