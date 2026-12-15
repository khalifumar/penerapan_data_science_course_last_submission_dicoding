# Panduan Dashboard Looker Studio: Monitoring Dropout Mahasiswa Jaya Jaya Institut

Sumber data: `data/students_dashboard.csv` (4.424 mahasiswa). Dokumen ini adalah acuan tunggal untuk dashboard. Isi README.md mengacu pada susunan di bawah ini.

## 1. Menyiapkan data source
1. Unggah `students_dashboard.csv` ke Google Drive, lalu buka dengan Google Sheets.
2. Looker Studio > Create > Report > konektor **Google Sheets** > pilih sheet-nya (centang "Use first row as headers").
3. Atur tipe data (Edit data source): `student_no`, `dropout`, `enrolled`, `graduate` bertipe **Number**; semua kolom lain bertipe **Text**.

**Dua jenis kolom pada berkas data:**
- Kolom **tanpa akhiran** (misalnya `program_studi`, `gender`) dipakai untuk **filter**.
- Kolom berakhiran **`_n`** (misalnya `program_studi_n`) dipakai sebagai **sumbu chart**. Labelnya memuat jumlah mahasiswa, misalnya `Nursing (n=766)`, sehingga ukuran kelompok terlihat pada setiap bar. Angka n adalah jumlah seluruh mahasiswa pada kategori itu dan tidak berubah saat filter dipakai.

**Ganti nama tampilan field** agar tidak ada label mentah:

| Nama kolom | Nama tampilan |
|---|---|
| `program_studi` | Program Studi |
| `waktu_kuliah` | Waktu Kuliah |
| `jalur_masuk` | Jalur Masuk |
| `gender` | Gender |
| `status_pembayaran` | Status Pembayaran |
| `beasiswa` | Beasiswa |
| `status_pernikahan` | Status Pernikahan |

## 2. Format angka dan bahasa (agar dashboard daring sama dengan screenshot)
1. **File > Report settings**: atur **Locale** ke **Indonesia** (opsi bisa sedikit berbeda di akun-mu). Dengan begitu angka tampil sebagai `4.424` dan `32,1%`, sama dengan angka di README.
2. Ambil screenshot dari **tautan yang dibagikan (mode View)**, bukan dari editor, dan jangan mengubah dashboard setelah screenshot diambil.

## 3. Calculated field
Edit data source > Add a field:

| Nama | Rumus | Tipe |
|---|---|---|
| Dropout Rate | `AVG(dropout)` | Number > **Percent** (1 desimal) |
| Total Mahasiswa | `COUNT(student_no)` | Number |
| Mahasiswa Dropout | `SUM(dropout)` | Number |
| Mahasiswa Enrolled | `SUM(enrolled)` | Number |
| Mahasiswa Lulus | `SUM(graduate)` | Number |

**Penting:** gunakan field **Dropout Rate** pada semua chart. Jangan memakai agregasi bawaan kolom `dropout`, karena tampil sebagai desimal (0,28), bukan persen.

## 4. Susunan dashboard
**Judul:** Dashboard Monitoring Retensi dan Dropout Mahasiswa - Jaya Jaya Institut

**Filter (6 dropdown, memakai kolom tanpa akhiran `_n`):** Program Studi, Waktu Kuliah, Jalur Masuk, Gender, Status Pembayaran, Beasiswa.

**Baris KPI (scorecard):** Total Mahasiswa (4.424), Mahasiswa Dropout (1.421), Mahasiswa Enrolled (794), Mahasiswa Lulus (2.209), Dropout Rate (32,1%).

**Chart.** Semua chart memakai metric **Dropout Rate**, kecuali nomor 1 dan 9.

| No | Judul chart | Dimensi | Jenis | Urutan (Sort) |
|---|---|---|---|---|
| 1 | Proporsi Status Mahasiswa | `status` | Donut, metric Total Mahasiswa, tampilkan persentase | - |
| 2 | Dropout Rate: MK Lulus Sem. 1 | `mk_lulus_sem1_group_n` | Bar | dimensi, Ascending |
| 3 | Dropout Rate: MK Lulus Sem. 2 | `mk_lulus_sem2_group_n` | Bar | dimensi, Ascending |
| 4 | Dropout Rate: Nilai Sem. 1 | `nilai_sem1_group_n` | Bar | dimensi, Ascending |
| 5 | Dropout Rate: Nilai Sem. 2 | `nilai_sem2_group_n` | Bar | dimensi, Ascending |
| 6 | Dropout Rate: Pembayaran | `status_pembayaran_n` | Bar | Dropout Rate, Descending |
| 7 | Dropout Rate: Beasiswa | `beasiswa_n` | Bar | Dropout Rate, Descending |
| 8 | Dropout Rate: Status Utang | `debitur_n` | Bar | Dropout Rate, Descending |
| 9 | Dropout Rate: Pembayaran x Beasiswa | Baris `status_pembayaran`, kolom `beasiswa` | Pivot table + heatmap | - |
| 10 | Dropout Rate: Program Studi | `program_studi_n` | Bar horizontal | Dropout Rate, Descending |
| 11 | Dropout Rate: Jalur Masuk | `jalur_masuk_n` | Bar horizontal | Dropout Rate, Descending |
| 12 | Dropout Rate: Usia Saat Masuk | `kelompok_usia_n` | Bar | dimensi, Ascending |
| 13 | Dropout Rate: Nilai Penerimaan | `nilai_penerimaan_group_n` | Bar | dimensi, Ascending |
| 14 | Dropout Rate: Waktu Kuliah | `waktu_kuliah_n` | Bar | Dropout Rate, Descending |
| 15 | Dropout Rate: Gender | `gender_n` | Bar | Dropout Rate, Descending |
| 16 | Dropout Rate: Status Pernikahan | `status_pernikahan_n` | Bar | Dropout Rate, Descending |

**Mengatur urutan:** di panel Setup chart, bagian **Sort**, pilih field dimensinya sendiri (untuk kelompok berurutan) lalu Ascending, atau **Dropout Rate** lalu Descending (untuk kategori tanpa urutan). Urutan alfabet label sudah sama dengan urutan logis (`0 unit`, `1-3 unit`, `4-5 unit`, `6+ unit`), jadi tidak perlu awalan nomor. Kosongkan **Secondary sort**.

## 5. Mencegah kategori hilang, terpotong, atau tampil sebagai "Others"
- **Kategori "Others/Lainnya":** pada panel Style setiap bar chart, naikkan **Number of bars** ke minimal 20 agar semua kategori tampil (Program Studi memiliki 16 kategori). Matikan pengelompokan sisa menjadi "Others" bila ada opsinya.
- **Judul terpotong:** pakai judul pendek seperti pada tabel di atas, dan perlebar kotak chart bila perlu. Pada chart Gender dan Waktu Kuliah, pastikan lebar chart cukup agar label "Perempuan (n=2.868)" tidak terpotong (atau kecilkan font sumbu ke 8-9).
- **Chart Program Studi dan Jalur Masuk:** gunakan bar horizontal dan buat kotaknya cukup tinggi agar seluruh label muncul.
- **Data label:** aktifkan "Show data labels" pada semua chart. Format metric Dropout Rate sebagai persen 1 desimal.

## 6. Daftar periksa sebelum mengambil screenshot
- [ ] KPI sama dengan README: 4.424, 1.421, 794, 2.209, 32,1%.
- [ ] Semua chart memakai Dropout Rate berformat persen (tidak ada 0,28 atau 0.28).
- [ ] Tidak ada label mentah (`gender`, `status_pembayaran`, `over_time`) pada filter, header tabel, maupun heatmap.
- [ ] Judul tiap chart sesuai isinya: chart "MK Lulus" berisi `0 unit, 1-3 unit, 4-5 unit, 6+ unit`, dan chart "Nilai" berisi `00 tanpa nilai, 01-11.9, 12-13.9, 14+`.
- [ ] Kelompok usia, nilai penerimaan, MK lulus, dan nilai tampil berurutan; tidak ada kategori "Others/Lainnya" yang menyembunyikan kategori.
- [ ] Setiap bar memuat n pada labelnya, dan tidak ada kategori dengan n kurang dari 30.
- [ ] Ada 6 filter: Program Studi, Waktu Kuliah, Jalur Masuk, Gender, Status Pembayaran, Beasiswa.

## 7. Berbagi dan menyimpan
1. Share > Manage access > **Anyone with the link** > Viewer.
2. Buka tautan di jendela Incognito untuk memastikan data tampil tanpa login.
3. Resource > Manage added data sources > Data credentials: gunakan **Owner's credentials**.
4. Ambil screenshot seluruh dashboard dari tampilan View, simpan sebagai `khalifumar_dicoding-dashboard.png` di folder utama (sejajar dengan README.md).
5. Tempel tautan dashboard ke README.md pada bagian Business Dashboard.
