"""Prototipe Streamlit: prediksi risiko dropout mahasiswa Jaya Jaya Institut.

Jalankan secara lokal:
    streamlit run app.py
"""
import warnings
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

MODEL_PATH = Path("model/dropout_model.joblib")
DATA_PATH = Path("data.csv")
RANDOM_STATE = 42

# Konfigurasi model akhir dari notebook (dipakai jika model tersimpan tidak dapat dimuat)
DEFAULT_FEATURES = [
    "Curricular_units_2nd_sem_approved", "Curricular_units_1st_sem_approved", "Tuition_fees_up_to_date",
    "Curricular_units_2nd_sem_enrolled", "Curricular_units_2nd_sem_credited", "Course",
    "Curricular_units_1st_sem_enrolled", "Curricular_units_2nd_sem_grade", "Curricular_units_1st_sem_grade",
    "Scholarship_holder", "Application_order", "Curricular_units_1st_sem_credited",
]
DEFAULT_THRESHOLD = 0.5
BEST_C = 1.0
CAT_CODE_COLS = ["Marital_status", "Application_mode", "Course", "Previous_qualification", "Nacionality",
                 "Mothers_qualification", "Fathers_qualification", "Mothers_occupation", "Fathers_occupation"]

COURSE_NAMES = {
    33: "Biofuel Production Technologies", 171: "Animation and Multimedia Design",
    8014: "Social Service (evening)", 9003: "Agronomy", 9070: "Communication Design",
    9085: "Veterinary Nursing", 9119: "Informatics Engineering", 9130: "Equinculture",
    9147: "Management", 9238: "Social Service", 9254: "Tourism", 9500: "Nursing",
    9556: "Oral Hygiene", 9670: "Advertising and Marketing Management",
    9773: "Journalism and Communication", 9853: "Basic Education", 9991: "Management (evening)",
}
APP_MODE_NAMES = {
    1: "1st phase - general contingent", 2: "Ordinance No. 612/93", 5: "1st phase - special contingent (Azores)",
    7: "Holders of other higher courses", 10: "Ordinance No. 854-B/99", 15: "International student (bachelor)",
    16: "1st phase - special contingent (Madeira)", 17: "2nd phase - general contingent",
    18: "3rd phase - general contingent", 26: "Ordinance No. 533-A/99, item b2", 27: "Ordinance No. 533-A/99, item b3",
    39: "Over 23 years old", 42: "Transfer", 43: "Change of course", 44: "Technological specialization diploma holders",
    51: "Change of institution/course", 53: "Short cycle diploma holders", 57: "Change of institution/course (international)",
}

# Spesifikasi formulir: (label, kelompok, jenis, bantuan)
SPECS = {
    "Curricular_units_1st_sem_credited": ("Mata kuliah diakui (credited)", "Semester 1", "int", "Jumlah mata kuliah yang diakui (transfer kredit) pada semester 1."),
    "Curricular_units_1st_sem_enrolled": ("Mata kuliah diambil", "Semester 1", "int", "Jumlah mata kuliah yang diambil pada semester 1."),
    "Curricular_units_1st_sem_evaluations": ("Jumlah evaluasi", "Semester 1", "int", "Jumlah evaluasi (ujian/tugas) pada semester 1."),
    "Curricular_units_1st_sem_approved": ("Mata kuliah lulus", "Semester 1", "int", "Jumlah mata kuliah yang dinyatakan lulus pada semester 1."),
    "Curricular_units_1st_sem_grade": ("Nilai rata-rata (0-20)", "Semester 1", "float20", "Nilai rata-rata semester 1. Isi 0 jika belum ada nilai."),
    "Curricular_units_1st_sem_without_evaluations": ("Mata kuliah tanpa evaluasi", "Semester 1", "int", "Mata kuliah yang tidak dievaluasi pada semester 1."),
    "Curricular_units_2nd_sem_credited": ("Mata kuliah diakui (credited)", "Semester 2", "int", "Jumlah mata kuliah yang diakui pada semester 2."),
    "Curricular_units_2nd_sem_enrolled": ("Mata kuliah diambil", "Semester 2", "int", "Jumlah mata kuliah yang diambil pada semester 2."),
    "Curricular_units_2nd_sem_evaluations": ("Jumlah evaluasi", "Semester 2", "int", "Jumlah evaluasi pada semester 2."),
    "Curricular_units_2nd_sem_approved": ("Mata kuliah lulus", "Semester 2", "int", "Jumlah mata kuliah yang dinyatakan lulus pada semester 2."),
    "Curricular_units_2nd_sem_grade": ("Nilai rata-rata (0-20)", "Semester 2", "float20", "Nilai rata-rata semester 2. Isi 0 jika belum ada nilai."),
    "Curricular_units_2nd_sem_without_evaluations": ("Mata kuliah tanpa evaluasi", "Semester 2", "int", "Mata kuliah yang tidak dievaluasi pada semester 2."),
    "Tuition_fees_up_to_date": ("Pembayaran biaya kuliah", "Administrasi", "binary:Tepat waktu|Menunggak", "Apakah biaya kuliah dibayar tepat waktu."),
    "Scholarship_holder": ("Status beasiswa", "Administrasi", "binary:Penerima beasiswa|Bukan penerima", "Apakah mahasiswa menerima beasiswa."),
    "Debtor": ("Utang ke institusi", "Administrasi", "binary:Memiliki utang|Tidak ada utang", "Apakah mahasiswa memiliki utang ke institusi."),
    "Daytime_evening_attendance": ("Waktu kuliah", "Program", "binary:Kelas siang|Kelas malam", "Kelas siang atau malam."),
    "Course": ("Program studi", "Program", "course", "Program studi yang diikuti."),
    "Application_mode": ("Jalur masuk", "Program", "appmode", "Jalur pendaftaran mahasiswa."),
    "Application_order": ("Urutan pilihan program (0 = pilihan pertama)", "Program", "order", "0 berarti program ini adalah pilihan pertama, 9 pilihan terakhir."),
    "Previous_qualification": ("Kualifikasi sebelumnya (kode)", "Program", "code", "Kode kualifikasi pendidikan sebelumnya."),
    "Previous_qualification_grade": ("Nilai kualifikasi sebelumnya (0-200)", "Program", "float200", "Nilai kualifikasi sebelumnya."),
    "Admission_grade": ("Nilai penerimaan (0-200)", "Program", "float200", "Nilai penerimaan mahasiswa."),
}
GROUP_ORDER = ["Semester 1", "Semester 2", "Administrasi", "Program"]

PRESETS = {
    "Isi manual": {},
    "Contoh: risiko rendah": {
        "Curricular_units_1st_sem_approved": 6, "Curricular_units_2nd_sem_approved": 6,
        "Curricular_units_1st_sem_enrolled": 6, "Curricular_units_2nd_sem_enrolled": 6,
        "Curricular_units_1st_sem_grade": 13.5, "Curricular_units_2nd_sem_grade": 13.5,
        "Tuition_fees_up_to_date": 1, "Scholarship_holder": 1},
    "Contoh: risiko sedang": {
        "Curricular_units_1st_sem_approved": 4, "Curricular_units_2nd_sem_approved": 3,
        "Curricular_units_1st_sem_enrolled": 6, "Curricular_units_2nd_sem_enrolled": 6,
        "Curricular_units_1st_sem_grade": 11.0, "Curricular_units_2nd_sem_grade": 10.5,
        "Tuition_fees_up_to_date": 1, "Scholarship_holder": 0},
    "Contoh: risiko tinggi": {
        "Curricular_units_1st_sem_approved": 1, "Curricular_units_2nd_sem_approved": 0,
        "Curricular_units_1st_sem_enrolled": 6, "Curricular_units_2nd_sem_enrolled": 6,
        "Curricular_units_1st_sem_grade": 8.0, "Curricular_units_2nd_sem_grade": 0.0,
        "Tuition_fees_up_to_date": 0, "Scholarship_holder": 0},
}


# ---------------------------------------------------------------- model
def load_data():
    return pd.read_csv(DATA_PATH, sep=";", encoding="utf-8-sig")


def make_pipeline(features):
    num = [f for f in features if f not in CAT_CODE_COLS]
    cat = [f for f in features if f in CAT_CODE_COLS]
    prep = ColumnTransformer([("num", StandardScaler(), num),
                              ("cat", OneHotEncoder(handle_unknown="ignore"), cat)])
    return Pipeline([("prep", prep),
                     ("clf", LogisticRegression(C=BEST_C, max_iter=3000, class_weight="balanced"))])


def build_ui_meta(data, features):
    meta = {}
    for f in features:
        if f in CAT_CODE_COLS:
            meta[f] = {"values": sorted(int(v) for v in data[f].unique())}
        else:
            meta[f] = {"min": float(data[f].min()), "max": float(data[f].max()), "median": float(data[f].median())}
    return meta


def train_bundle():
    """Melatih ulang model dengan konfigurasi yang sama seperti di notebook."""
    data = load_data()
    y = (data["Status"] == "Dropout").astype(int)
    X = data[DEFAULT_FEATURES]
    X_train, _, y_train, _ = train_test_split(X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE)
    model = make_pipeline(DEFAULT_FEATURES).fit(X_train, y_train)
    return {"model": model, "threshold": DEFAULT_THRESHOLD, "features": DEFAULT_FEATURES,
            "ui_meta": build_ui_meta(data, DEFAULT_FEATURES)}


@st.cache_resource
def load_bundle():
    """Memuat model tersimpan. Jika versi library tidak cocok, model dilatih ulang otomatis."""
    if MODEL_PATH.exists():
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("error")
                return joblib.load(MODEL_PATH), False
        except Exception:  # noqa: BLE001
            pass
    return train_bundle(), True


def contributions(model, X):
    """Kontribusi log-odds tiap fitur asli (koefisien x nilai terstandarisasi)."""
    prep, clf = model.named_steps["prep"], model.named_steps["clf"]
    if not hasattr(clf, "coef_"):
        return None
    Xt = prep.transform(X)
    Xt = Xt.toarray() if hasattr(Xt, "toarray") else np.asarray(Xt)
    names = prep.get_feature_names_out()
    parts = Xt * clf.coef_[0]
    out = {}
    for j, name in enumerate(names):
        kind, rest = name.split("__", 1)
        if kind == "num":
            feat = rest
        else:
            feat = next(f for f in CAT_CODE_COLS if rest.startswith(f + "_"))
        out[feat] = out.get(feat, 0) + parts[:, j]
    return pd.DataFrame(out)


@st.cache_resource
def baseline_contributions(_bundle_id):
    bundle = load_bundle()[0]
    data = load_data()
    c = contributions(bundle["model"], data[bundle["features"]])
    return None if c is None else c.mean()


def risk_level(p, thr):
    if p >= thr:
        return "Tinggi", "#D9534F"
    if p >= thr * 0.6:
        return "Sedang", "#F0AD4E"
    return "Rendah", "#4C9F70"


def recommendations(v, level):
    tips = []
    if v.get("Tuition_fees_up_to_date") == 0:
        tips.append("Biaya kuliah menunggak: hubungi mahasiswa untuk skema cicilan atau keringanan, dan cek kelayakan beasiswa.")
    for sem in ["1st", "2nd"]:
        approved = v.get(f"Curricular_units_{sem}_sem_approved")
        if approved is not None and approved <= 3:
            tips.append(f"Mata kuliah lulus semester {sem[0]} rendah ({approved}): jadwalkan bimbingan akademik dan mentoring.")
    enrolled, approved2 = v.get("Curricular_units_2nd_sem_enrolled"), v.get("Curricular_units_2nd_sem_approved")
    if enrolled is not None and approved2 is not None and enrolled - approved2 >= 3:
        tips.append("Banyak mata kuliah semester 2 yang belum lulus: pertimbangkan penyesuaian beban studi semester berikutnya.")
    if v.get("Scholarship_holder") == 0 and level != "Rendah":
        tips.append("Belum menerima beasiswa: tinjau peluang beasiswa atau bantuan keuangan.")
    if not tips and level == "Rendah":
        tips.append("Kondisi baik. Pertahankan dan pantau kembali setelah semester berikutnya.")
    if not tips:
        tips.append("Pantau perkembangan mahasiswa dan lakukan percakapan singkat dengan dosen wali.")
    return tips


# ---------------------------------------------------------------- UI helpers
def widget_for(feature, meta, key):
    label, _, kind, helptext = SPECS[feature]
    if kind == "int":
        return st.number_input(label, min_value=0, max_value=int(meta["max"]) + 10, step=1, key=key, help=helptext)
    if kind == "order":
        return st.number_input(label, min_value=0, max_value=9, step=1, key=key, help=helptext)
    if kind in ("float20", "float200"):
        top = 20.0 if kind == "float20" else 200.0
        return st.slider(label, min_value=0.0, max_value=top, step=0.1, key=key, help=helptext)
    if kind.startswith("binary:"):
        yes, no = kind.split(":")[1].split("|")
        return st.radio(label, [1, 0], format_func=lambda x: yes if x == 1 else no, horizontal=True, key=key, help=helptext)
    if kind == "course":
        return st.selectbox(label, meta["values"], format_func=lambda c: COURSE_NAMES.get(c, str(c)), key=key, help=helptext)
    if kind == "appmode":
        return st.selectbox(label, meta["values"], format_func=lambda c: APP_MODE_NAMES.get(c, str(c)), key=key, help=helptext)
    return st.selectbox(label, meta["values"], key=key, help=helptext)


def default_value(feature, meta):
    kind = SPECS[feature][2]
    if kind in ("int", "order"):
        return int(round(meta["median"]))
    if kind in ("float20", "float200"):
        return float(round(meta["median"], 1))
    if kind.startswith("binary:"):
        return int(round(meta["median"]))
    return meta["values"][0]


def apply_preset():
    values = PRESETS[st.session_state["preset"]]
    for feature, val in values.items():
        key = f"in_{feature}"
        if key in st.session_state:
            st.session_state[key] = val


# ---------------------------------------------------------------- halaman
st.set_page_config(page_title="Prediksi Risiko Dropout - Jaya Jaya Institut", page_icon="🎓", layout="wide")
st.markdown(
    """
    <style>
      .hero {background: linear-gradient(90deg, #1f3a5f, #2e75b6); padding: 22px 28px; border-radius: 12px; color: white;}
      .hero h1 {margin: 0; font-size: 1.9rem; color: white;}
      .hero p {margin: 6px 0 0 0; opacity: 0.9;}
      .badge {display: inline-block; padding: 6px 18px; border-radius: 20px; color: white; font-weight: 700; font-size: 1.25rem;}
    </style>
    <div class="hero">
      <h1>🎓 Prediksi Risiko Dropout Mahasiswa</h1>
      <p>Jaya Jaya Institut · alat bantu bagi bagian akademik untuk mengenali mahasiswa yang membutuhkan pendampingan</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")

bundle, retrained = load_bundle()
model, features, threshold, ui_meta = bundle["model"], bundle["features"], bundle["threshold"], bundle["ui_meta"]
if retrained:
    st.caption("Catatan: model dilatih ulang otomatis dari data/data.csv karena berkas model tidak dapat dimuat di environment ini.")

for f in features:
    st.session_state.setdefault(f"in_{f}", default_value(f, ui_meta[f]))

tab_pred, tab_about = st.tabs(["Prediksi", "Tentang model"])

with tab_pred:
    st.selectbox("Muat contoh data (opsional)", list(PRESETS), key="preset", on_change=apply_preset)
    values = {}
    with st.form("form_mahasiswa"):
        for group in GROUP_ORDER:
            group_features = [f for f in features if SPECS[f][1] == group]
            if not group_features:
                continue
            st.subheader(group)
            cols = st.columns(3)
            for i, f in enumerate(group_features):
                with cols[i % 3]:
                    values[f] = widget_for(f, ui_meta[f], f"in_{f}")
        submitted = st.form_submit_button("Hitung risiko dropout")

    if submitted:
        row = pd.DataFrame([values])[features]
        proba = float(model.predict_proba(row)[0, 1])
        level, color = risk_level(proba, threshold)

        st.write("")
        c1, c2, c3 = st.columns([1, 1, 2])
        c1.metric("Probabilitas dropout", f"{proba:.0%}")
        c2.markdown(f"**Tingkat risiko**<br><span class='badge' style='background:{color}'>{level}</span>",
                    unsafe_allow_html=True)
        c3.markdown("**Skala risiko**")
        c3.progress(int(round(proba * 100)))
        st.caption(f"Ambang peringatan model: {threshold:.0%}. Di atas ambang berarti mahasiswa ditandai berisiko dropout.")

        left, right = st.columns(2)
        with left:
            st.subheader("Faktor yang memengaruhi hasil")
            contrib = contributions(model, row)
            base = baseline_contributions(id(model) if False else "bundle")
            if contrib is not None and base is not None:
                diff = (contrib.iloc[0] - base).sort_values()
                show = pd.concat([diff.head(3), diff.tail(3)]).drop_duplicates()
                show = show[show.abs() > 1e-6].sort_values()
                fig, ax = plt.subplots(figsize=(5.5, 3.4))
                ax.barh([SPECS[i][0] + f" ({SPECS[i][1]})" if SPECS[i][1].startswith("Semester") else SPECS[i][0] for i in show.index],
                        show.values, color=["#4C9F70" if v < 0 else "#D9534F" for v in show.values])
                ax.axvline(0, color="black", lw=0.8)
                ax.set_xlabel("Pengaruh terhadap risiko (merah naik, hijau turun)")
                plt.tight_layout()
                st.pyplot(fig)
                st.caption("Dibandingkan dengan rata-rata mahasiswa pada data latih.")
            else:
                st.info("Penjelasan faktor tidak tersedia untuk model ini.")
        with right:
            st.subheader("Rekomendasi tindak lanjut")
            for tip in recommendations(values, level):
                st.markdown(f"- {tip}")
            st.info("Hasil ini adalah perkiraan statistik, bukan keputusan. Mohon verifikasi dengan dosen wali sebelum mengambil tindakan.")

with tab_about:
    st.subheader("Tentang model")
    st.markdown(
        """
        - **Tujuan:** memperkirakan peluang mahasiswa dropout berdasarkan data akademik dan administratif setelah semester 2.
        - **Model:** Logistic Regression dengan 12 fitur terpilih, dilatih pada data 4.424 mahasiswa Jaya Jaya Institut.
        - **Kinerja pada data uji (885 mahasiswa):** recall 0,85, precision 0,79, F1 0,82, ROC-AUC 0,93 (lihat notebook).
        - **Fitur yang dipakai:** mata kuliah lulus, diambil, dan diakui di semester 1 dan 2, nilai rata-rata semester 1 dan 2, status pembayaran, beasiswa, program studi, dan urutan pilihan program.
        - **Tidak dipakai:** gender, usia, status pernikahan, kebangsaan, dan latar belakang orang tua, agar keputusan tidak bersifat diskriminatif.
        - **Keterbatasan:** mahasiswa berstatus *Enrolled* dihitung sebagai bukan dropout. Model hanya cocok dipakai setelah data semester 2 tersedia, dan hanya menunjukkan hubungan statistik, bukan sebab-akibat.
        """
    )
    st.write("Fitur yang diminta pada formulir:", ", ".join(SPECS[f][0] + (f" (sem. {f.split('_')[2][0]})" if "Curricular" in f else "") for f in features))
