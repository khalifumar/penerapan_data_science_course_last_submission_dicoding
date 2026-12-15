# Proyek Akhir: Menyelesaikan Permasalahan Jaya Jaya Institut

## Business Understanding

Jaya Jaya Institut adalah institusi pendidikan tinggi yang telah mencetak banyak lulusan berreputasi baik. Namun, cukup banyak mahasiswa yang tidak menyelesaikan studinya (dropout). Dropout yang tinggi merugikan mahasiswa, menurunkan pendapatan dan reputasi institusi, serta menyia-nyiakan sumber daya pengajaran. Institusi ingin mengenali mahasiswa yang berisiko dropout sedini mungkin agar dapat memberikan bimbingan khusus.

### Permasalahan Bisnis

1. Faktor apa saja yang berkaitan dengan dropout mahasiswa?
2. Bagaimana pihak institusi dapat memonitor performa mahasiswa dan faktor-faktor tersebut secara rutin?
3. Bagaimana institusi dapat mengenali mahasiswa berisiko dropout lebih awal?

### Cakupan Proyek

- Menginspeksi kualitas data dan menganalisis faktor yang berkaitan dengan dropout (EDA dan uji statistik).
- Membuat business dashboard di Looker Studio untuk memonitor performa mahasiswa dan faktor dropout.
- Membangun model machine learning (Logistic Regression) untuk memprediksi risiko dropout, lalu membuat prototipe Streamlit yang dapat dijalankan di Streamlit Community Cloud.
- Menyusun kesimpulan dan rekomendasi action items.

## Persiapan

**Sumber data:** [Students' Performance](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/README.md), berkas `data/data.csv` (4.424 mahasiswa, 36 fitur, target `Status` berisi Dropout, Enrolled, dan Graduate; dipisahkan titik koma).

**Struktur folder:**

```
.
├── notebook.ipynb                       # analisis, pemodelan, dan evaluasi
├── app.py                               # prototipe Streamlit
├── requirements.txt
├── README.md
├── PANDUAN_LOOKER.md                    # langkah dan susunan dashboard
├── khalifumar_dicoding-dashboard.png    # screenshot dashboard
├── data/
│   ├── data.csv                         # data asli
│   └── students_dashboard.csv           # data untuk dashboard
└── model/
    └── dropout_model.joblib             # model hasil notebook
```

**Setup environment** (dikembangkan untuk Python 3.9 sampai 3.11):

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install notebook             # jika Jupyter belum terpasang
```

**Menjalankan notebook:**

```
jupyter notebook notebook.ipynb
```

Jalankan semua sel dari atas ke bawah (Run All). Notebook membuat ulang `data/students_dashboard.csv` dan `model/dropout_model.joblib`.

## Business Dashboard

**Link dashboard (Looker Studio, dapat diakses publik):** [TEMPEL LINK LOOKER STUDIO DI SINI]

![Dashboard](khalifumar_dicoding-dashboard.png)

**Tujuan:** membantu Jaya Jaya Institut memantau performa mahasiswa dan mengenali kelompok yang paling rentan dropout dalam satu halaman. Dashboard memakai data seluruh 4.424 mahasiswa. Susunan dan cara pembuatannya ada di [PANDUAN_LOOKER.md](PANDUAN_LOOKER.md).

**Cara membaca:** semua chart (kecuali proporsi status) menampilkan **Dropout Rate**, yaitu persentase mahasiswa dalam suatu kategori yang berstatus Dropout. Angka **n** pada label menunjukkan jumlah mahasiswa pada kategori itu (n tidak berubah saat filter dipakai). Dropout rate keseluruhan adalah **32,1%**, dan semakin tinggi bar, semakin berisiko kelompoknya.

**Komponen dashboard**

- **KPI:** Total Mahasiswa (4.424), Mahasiswa Dropout (1.421), Mahasiswa Enrolled (794), Mahasiswa Lulus (2.209), dan Dropout Rate (32,1%).
- **Proporsi status (donut):** Lulus 49,9%, Dropout 32,1%, Enrolled 17,9%.
- **Chart performa akademik:** Dropout Rate berdasarkan jumlah mata kuliah lulus semester 1 dan 2, serta kelompok nilai rata-rata semester 1 dan 2.
- **Chart faktor keuangan:** Dropout Rate berdasarkan pembayaran biaya kuliah, beasiswa, status utang, dan heatmap pembayaran x beasiswa.
- **Chart faktor program dan profil:** Dropout Rate berdasarkan program studi, jalur masuk, usia saat masuk, nilai penerimaan, waktu kuliah, gender, dan status pernikahan.
- **Filter (6):** Program Studi, Waktu Kuliah, Jalur Masuk, Gender, Status Pembayaran, dan Beasiswa.

**Insight utama per chart**

| Chart | Insight |
|---|---|
| MK Lulus Sem. 1 | Tidak lulus satu pun: 79,4% dropout (n=718). 1-3 mata kuliah: 61,9% (n=556). 4-5: 26,2% (n=1.156). 6 atau lebih: hanya 10,2% (n=1.994). |
| MK Lulus Sem. 2 | Pola lebih tajam: 0 mata kuliah lulus 83,6% (n=870), 1-3: 55,1% (n=597), 4-5: 20,3% (n=1.140), 6 atau lebih: 7,4% (n=1.817). Semester 2 adalah indikator terkuat. |
| Nilai Sem. 1 | Tanpa nilai 79,4% (n=718), di bawah 12: 36,2% (n=1.092), 12-13,9: 19,3% (n=1.956), 14 ke atas: 11,9% (n=658). |
| Nilai Sem. 2 | Tanpa nilai 83,6% (n=870), di bawah 12: 32,9% (n=1.043), 12-13,9: 15,4% (n=1.812), 14 ke atas: 10,3% (n=699). |
| Pembayaran | Menunggak 86,6% (n=528) vs tepat waktu 24,7% (n=3.896). Faktor kategorikal terkuat. |
| Beasiswa | Bukan penerima 38,7% (n=3.325) vs penerima 12,2% (n=1.099). |
| Status Utang | Berutang 62,0% (n=503) vs tidak berutang 28,3% (n=3.921). |
| Pembayaran x Beasiswa | Menunggak dan tanpa beasiswa 89,0% (n=482); tepat waktu dan berbeasiswa hanya 10,1% (n=1.053). Menunggak tetapi berbeasiswa 60,9% (n=46, sampel kecil). |
| Program Studi | Tertinggi: Equinculture 55,3% (n=141), Informatics Engineering 54,1% (n=170), Management kelas malam 50,7% (n=268), Basic Education 44,3% (n=192). Terendah: Nursing 15,4% (n=766) dan Social Service 18,3% (n=355). Program kecil (Biofuel + Oral Hygiene) digabung karena n=98. |
| Jalur Masuk | Usia di atas 23 tahun 55,4% (n=785), pemegang pendidikan tinggi atau diploma lain 39,3% (n=387), transfer atau pindah 37,7% (n=448), jalur umum 23,9% (n=2.704). |
| Usia Saat Masuk | 17-19 tahun 21,0% (n=1.952), 20-22: 25,9% (n=1.095), 23-25: 43,4% (n=332), 26-30: 59,8% (n=383), 31 ke atas: 53,6% (n=662). |
| Nilai Penerimaan | Hanya kelompok di bawah 110 yang menonjol (48,3%, n=416); kelompok lain berkisar 28,7-33,7%. |
| Waktu Kuliah | Kelas malam 42,9% (n=483) vs kelas siang 30,8% (n=3.941). |
| Gender | Laki-laki 45,1% (n=1.556) vs perempuan 25,1% (n=2.868). |
| Status Pernikahan | Lajang 30,2% (n=3.919), menikah 47,2% (n=379), bercerai 46,2% (n=91), lainnya 45,7% (n=35). |

## Menjalankan Sistem Machine Learning

**Model:** Logistic Regression (`class_weight="balanced"`) di dalam `Pipeline` bersama preprocessing, memakai 12 fitur akademik dan administratif: mata kuliah lulus, diambil, dan diakui di semester 1 dan 2, nilai rata-rata semester 1 dan 2, status pembayaran, beasiswa, program studi, dan urutan pilihan program. Fitur demografis (gender, usia, status pernikahan, kebangsaan, latar belakang orang tua) sengaja tidak dipakai. Model dibandingkan dengan Random Forest dan dummy classifier menggunakan `StratifiedKFold` 5 lipatan dengan metrik F1, recall, dan average precision. Target prediksi adalah **Dropout vs bukan Dropout**.

**Performa pada data uji (885 mahasiswa, 284 dropout):**

| Metrik | Nilai |
|---|---|
| Recall (kelas Dropout) | 0,85 |
| Precision (kelas Dropout) | 0,79 |
| F1 (kelas Dropout) | 0,82 |
| ROC-AUC | 0,93 |
| Average precision | 0,90 |

**Menjalankan prototipe di lokal:**

```
pip install -r requirements.txt
streamlit run app.py
```

Buka `http://localhost:8501`. Pilih contoh data (opsional) atau isi formulir (mata kuliah, pembayaran, beasiswa, program studi), lalu klik **Hitung risiko dropout**. Aplikasi menampilkan probabilitas dropout, tingkat risiko (rendah, sedang, tinggi), faktor yang paling memengaruhi hasil, dan rekomendasi tindak lanjut. Jika berkas model tidak cocok dengan versi library, aplikasi melatih ulang model otomatis dari `data/data.csv`.

**Prototipe di Streamlit Community Cloud:** [TEMPEL LINK STREAMLIT COMMUNITY CLOUD DI SINI]

**Cara deploy ke Streamlit Community Cloud:**

1. Unggah seluruh folder proyek ke repositori GitHub publik (pastikan `app.py`, `requirements.txt`, `data/data.csv`, dan `model/dropout_model.joblib` ikut terunggah).
2. Masuk ke [share.streamlit.io](https://share.streamlit.io) dengan akun GitHub, klik **New app**, pilih repositori, branch, dan file utama `app.py`.
3. Pada **Advanced settings**, pilih **Python 3.10** (versi pustaka pada `requirements.txt` membutuhkan Python 3.9 sampai 3.11).
4. Klik **Deploy**, tunggu proses selesai, lalu salin tautan aplikasi ke README ini.

## Conclusion

Dari 4.424 mahasiswa, **32,1% dropout** (1.421), 49,9% lulus (2.209), dan 17,9% masih terdaftar (794). Jawaban untuk permasalahan bisnis:

**1. Faktor yang berkaitan dengan dropout**

- **Kondisi keuangan paling kuat.** Mahasiswa yang menunggak biaya kuliah dropout 86,6% (vs 24,7% yang tepat waktu), berutang 62,0%, dan yang bukan penerima beasiswa 38,7% (vs 12,2% penerima beasiswa). Kombinasi menunggak dan tanpa beasiswa mencapai 89,0%.
- **Performa akademik semester 1-2 adalah indikator utama.** Mahasiswa yang tidak meluluskan satu pun mata kuliah di semester 2 dropout 83,6%, sedangkan yang lulus 6 mata kuliah atau lebih hanya 7,4%. Jumlah mata kuliah lulus juga fitur terpenting pada model.
- **Jalur masuk dan program studi.** Jalur usia di atas 23 tahun (55,4%) dan program Equinculture, Informatics Engineering, serta Management kelas malam (di atas 50%) paling rentan. Nursing paling rendah (15,4%).
- **Profil mahasiswa.** Usia saat masuk di atas 23 tahun (43,4% hingga 59,8%), kelas malam (42,9%), laki-laki (45,1%), dan menikah (47,2%) memiliki dropout lebih tinggi. Faktor ini dipakai untuk memahami kelompok berisiko, tetapi tidak dimasukkan ke model individu.
- **Tidak berpengaruh:** kebangsaan, status internasional, kebutuhan khusus, tingkat pengangguran, dan inflasi.

**2. Monitoring.** Dashboard Looker Studio menampilkan KPI, performa akademik, faktor keuangan, serta faktor program dan profil dalam bentuk dropout rate per kategori (lengkap dengan jumlah mahasiswa), dengan enam filter interaktif.

**3. Deteksi dini.** Model Logistic Regression menangkap sekitar 85% mahasiswa yang akan dropout pada data uji (ROC-AUC 0,93), dan prototipe Streamlit memudahkan staf menghitung risiko setiap mahasiswa setelah data semester 2 tersedia. Mahasiswa yang masih terdaftar (Enrolled) cenderung berisiko sedang (rata-rata probabilitas 0,41), sehingga mereka menjadi target intervensi yang menarik.

**Keterbatasan:** (1) mahasiswa `Enrolled` dianggap bukan dropout padahal hasil akhirnya belum diketahui; (2) hubungan yang ditemukan adalah asosiasi, bukan sebab-akibat; (3) data berasal dari satu institusi; (4) model baru cocok dipakai setelah data semester 2 tersedia; (5) probabilitas model adalah perkiraan statistik yang harus diverifikasi staf.

### Rekomendasi Action Items

1. **Bangun sistem peringatan dini pembayaran.** Tindak lanjuti mahasiswa yang menunggak dalam dua minggu pertama: tawarkan cicilan, keringanan, atau bantuan keuangan. *Indikator:* dropout rate kelompok menunggak turun dari 86,6%.
2. **Perluas beasiswa dan bantuan keuangan** berbasis kebutuhan dan prestasi, terutama bagi mahasiswa yang menunggak. *Indikator:* jumlah penerima beasiswa dan dropout rate kelompok tanpa beasiswa (38,7%).
3. **Pantau kemajuan akademik di akhir semester 1 dan 2.** Mahasiswa yang lulus kurang dari 4 mata kuliah (dropout 61,9% hingga 83,6%) wajib mendapat bimbingan dosen wali, mentoring, atau penyesuaian beban studi. *Indikator:* persentase mahasiswa dengan 4 mata kuliah lulus atau lebih.
4. **Dukung mahasiswa dewasa dan kelas malam.** Sediakan jadwal fleksibel, kelas hybrid, dan layanan konseling untuk mahasiswa usia di atas 23 tahun (dropout 55,4%) dan kelas malam (42,9%).
5. **Tinjau program studi berisiko tinggi** (Equinculture, Informatics Engineering, Management kelas malam, Basic Education): kaji beban kuliah, mata kuliah penghambat, dan kebutuhan dukungan tambahan.
6. **Pendampingan khusus mahasiswa transfer dan pemegang pendidikan tinggi lain** (dropout 37,7% hingga 39,3%), misalnya program adaptasi di awal masuk.
7. **Jadikan prototipe Streamlit alat rutin** di akhir setiap semester 2 untuk menyusun daftar prioritas bimbingan, dengan verifikasi dosen wali. Sertakan mahasiswa Enrolled yang berisiko tinggi.
8. **Perbaiki data dan evaluasi dampak.** Catat hasil akhir mahasiswa Enrolled, ukur efektivitas intervensi, latih ulang model secara berkala, dan pantau agar model tidak merugikan kelompok tertentu.
