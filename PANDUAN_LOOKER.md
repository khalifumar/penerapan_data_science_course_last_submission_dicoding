# Panduan Dashboard Looker Studio (Dropout Mahasiswa - Jaya Jaya Institut)

Sumber data: `students_dashboard.csv` (4.424 mahasiswa: 2.209 Graduate, 1.421 Dropout, 794 Enrolled).
Kolom `dropout` bernilai 1 (Dropout) atau 0 (tidak dropout: Graduate/Enrolled), sehingga **rata-rata `dropout` = dropout rate**.

## 1. Data source
1. Unggah `students_dashboard.csv` ke Google Drive, buka dengan Google Sheets.
2. Looker Studio > Create > Report > konektor **Google Sheets** > pilih sheet-nya (centang "Use first row as headers").
3. Pastikan tipe data kolom sudah sesuai:
   - **Number**: `student_no`, `dropout`, `usia_saat_masuk`, `nilai_penerimaan`, `mk_lulus_sem1`, `mk_lulus_sem2`.
   - **Text**: `status`, `program_studi`, `jalur_masuk`, `waktu_kuliah`, `gender`, `status_pernikahan`, `kelompok_usia`, `nilai_penerimaan_group`, `status_pembayaran`, `beasiswa`, `debitur`, `mk_lulus_sem1_group`, `mk_lulus_sem2_group`, `nilai_sem1_group`, `nilai_sem2_group`.
4. Ganti nama tampilan field (Edit data source) supaya rapi dan tidak mentah:
   - `program_studi` jadi **Program Studi**
   - `jalur_masuk` jadi **Jalur Masuk**
   - `waktu_kuliah` jadi **Waktu Kuliah**
   - `gender` jadi **Gender**
   - `status_pernikahan` jadi **Status Pernikahan**
   - `kelompok_usia` jadi **Kelompok Usia**
   - `nilai_penerimaan_group` jadi **Nilai Penerimaan**
   - `status_pembayaran` jadi **Status Pembayaran**
   - `beasiswa` jadi **Beasiswa**
   - `debitur` jadi **Status Utang**
   - `mk_lulus_sem1_group` jadi **MK Lulus Sem 1**
   - `mk_lulus_sem2_group` jadi **MK Lulus Sem 2**
   - `nilai_sem1_group` jadi **Nilai Sem 1**
   - `nilai_sem2_group` jadi **Nilai Sem 2**

## 2. Calculated field
| Nama | Rumus | Format |
|---|---|---|
| Dropout Rate | `AVG(dropout)` | Percent, 1 desimal |
| Mahasiswa Dropout | `SUM(dropout)` | Number |
| Total Mahasiswa | `COUNT(student_no)` | Number |

## 3. Cara mengurutkan kategori dengan benar
Label kelompok pada `students_dashboard.csv` sudah dibuat sedemikian rupa sehingga **urutan alfabet = urutan logis** (misalnya `17-19`, `20-22`, ..., `31+`; `095-109`, `110-119`, ..., `160+`; `0 unit`, `1-3 unit`, `4-5 unit`, `6+ unit`; `00 tanpa nilai`, `01-11.9`, `12-13.9`, `14+`). Tidak perlu awalan nomor tambahan. Yang perlu kamu atur adalah pengurutan chart:

- Untuk **kategori berurutan** (kelompok usia, nilai penerimaan, MK lulus semester 1 & 2, nilai semester 1 & 2): di panel Setup chart, bagian **Sort**, pilih **field dimensinya sendiri** (bukan Dropout Rate), lalu **Ascending**.
- Untuk **kategori tanpa urutan** (status pembayaran, status utang, beasiswa, program studi, jalur masuk, waktu kuliah, gender, status pernikahan): pilih **Dropout Rate**, **Descending**, agar kelompok paling berisiko berada di atas.
- Pastikan **Secondary sort** kosong.

Urutan yang tampak acak biasanya terjadi karena chart berurutan (seperti usia atau nilai) ikut diurutkan berdasarkan metrik (Dropout Rate), bukan berdasarkan dimensinya.

## 4. Susunan dashboard
Judul: **Dashboard Monitoring Dropout Mahasiswa Jaya Jaya Institut**.

**Filter (dropdown):** Program Studi, Jalur Masuk, Waktu Kuliah, Gender, Status Pembayaran, Beasiswa. Jangan membuat filter `status` (Dropout/Graduate/Enrolled), karena hasilnya selalu 0% atau 100%.

**Baris KPI (scorecard):**
- Total Mahasiswa (4.424)
- Mahasiswa Dropout (1.421)
- Dropout Rate (32,1%)

Tambahkan kotak teks kecil di bawah KPI: *"Dihitung dari 4.424 mahasiswa Jaya Jaya Institut (2.209 Graduate, 1.421 Dropout, 794 Enrolled). Mahasiswa berstatus Enrolled dihitung sebagai tidak/belum dropout."*

**Chart (semua metric: Dropout Rate, tampilkan data label 1 desimal):**

| No | Judul chart | Dimensi | Jenis | Sort |
|---|---|---|---|---|
| 1 | Dropout Rate Berdasarkan Status Pembayaran | Status Pembayaran | Bar | Dropout Rate, desc |
| 2 | Dropout Rate Berdasarkan Status Utang | Status Utang | Bar | Dropout Rate, desc |
| 3 | Dropout Rate Berdasarkan Beasiswa | Beasiswa | Bar | Dropout Rate, desc |
| 4 | Dropout Rate Berdasarkan Program Studi | Program Studi | Bar horizontal | Dropout Rate, desc |
| 5 | Dropout Rate Berdasarkan Jalur Masuk | Jalur Masuk | Bar horizontal | Dropout Rate, desc |
| 6 | Dropout Rate Berdasarkan Waktu Kuliah | Waktu Kuliah | Bar | Dropout Rate, desc |
| 7 | Dropout Rate Berdasarkan Gender | Gender | Bar | Dropout Rate, desc |
| 8 | Dropout Rate Berdasarkan Status Pernikahan | Status Pernikahan | Bar | Dropout Rate, desc |
| 9 | Dropout Rate Berdasarkan Kelompok Usia | Kelompok Usia | Bar | dimensi, asc |
| 10 | Dropout Rate Berdasarkan Nilai Penerimaan | Nilai Penerimaan | Bar | dimensi, asc |
| 11 | Dropout Rate Berdasarkan MK Lulus Sem 1 | MK Lulus Sem 1 | Bar | dimensi, asc |
| 12 | Dropout Rate Berdasarkan MK Lulus Sem 2 | MK Lulus Sem 2 | Bar | dimensi, asc |
| 13 | Dropout Rate Berdasarkan Nilai Sem 1 | Nilai Sem 1 | Bar | dimensi, asc |
| 14 | Dropout Rate Berdasarkan Nilai Sem 2 | Nilai Sem 2 | Bar | dimensi, asc |
| 15 | Dropout Rate: Status Pembayaran x Beasiswa | Baris: Status Pembayaran, Kolom: Beasiswa | Pivot table + heatmap | - |

## 5. Memperbaiki label yang tidak lengkap atau terpotong
- **Program Studi (17 batang)**: perbesar tinggi chart (sekitar 2-3 kali tinggi chart lain), perkecil ukuran font sumbu (Style > Axis font size 8-9), dan pastikan **Number of bars** diatur ke 20 (minimal 17) agar seluruh program studi tampil.
- **Jalur Masuk (5 batang)**: gunakan **Bar horizontal** supaya label yang panjang (seperti `Pemegang pendidikan tinggi/diploma lain`) terbaca utuh dan tidak terpotong.
- **Judul terpotong**: perlebar kotak chart atau perpendek judul.
- **Heatmap**: setelah field diganti namanya (langkah 1.4), header akan tampil sebagai "Status Pembayaran" dan "Beasiswa". Format metric ke Percent 1 desimal.
- **Kategori `00 tanpa nilai` pada Nilai Sem 1 & 2**: artinya mahasiswa tidak memiliki nilai tercatat pada semester tersebut (skala nilai 0-20). Kamu bisa menambahkan keterangan singkat di bawah chart atau di judul jika diperlukan.

## 6. Akses untuk reviewer
1. Share > Manage access > **Anyone with the link** > Viewer.
2. Buka link di jendela Incognito untuk memastikan data tampil tanpa login.
3. Resource > Manage added data sources > Data credentials: gunakan **Owner's credentials**.
4. Ambil screenshot dashboard, simpan di folder `submission` (misalnya `dashboard.png`), lalu cantumkan link Looker Studio dan gambarnya di `README.md`.
