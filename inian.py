
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Computer Security Analyzer",
    page_icon="🛡️",
    layout="centered"
)

# Judul aplikasi
st.title("🛡️ Computer Security Analyzer")
st.subheader("Analisis Risiko Keamanan Arsitektur Komputer")
st.write("Mata Kuliah Arsitektur dan Organisasi Komputer")

st.divider()

# Data komponen dan jenis ancaman
data_ancaman = {
    "CPU": [
        "Spectre",
        "Meltdown",
        "Side-Channel Attack"
    ],
    "RAM": [
        "Buffer Overflow",
        "Rowhammer",
        "Cold Boot Attack"
    ],
    "Cache": [
        "Side-Channel Attack"
    ],
    "SSD/HDD": [
        "Ransomware",
        "Data Theft"
    ],
    "BIOS/UEFI": [
        "Firmware Attack"
    ],
    "USB": [
        "Malware",
        "Unauthorized Access"
    ],
    "Operating System": [
        "Privilege Escalation",
        "Rootkit"
    ]
}

# Memilih komponen komputer
komponen = st.selectbox(
    "Pilih Komponen Komputer",
    list(data_ancaman.keys())
)

# Memilih jenis ancaman
ancaman = st.selectbox(
    "Pilih Jenis Ancaman",
    data_ancaman[komponen]
)

# Input nilai kemungkinan
likelihood = st.slider(
    "Likelihood (Kemungkinan Terjadi)",
    1, 5, 3
)

# Input nilai dampak
impact = st.slider(
    "Impact (Dampak Ancaman)",
    1, 5, 3
)

# Tombol analisis
if st.button("Analisis Risiko", use_container_width=True):

    # Menghitung risiko
    risk = likelihood * impact

    st.divider()
    st.subheader("Hasil Analisis Risiko")

    # Menampilkan hasil
    st.write("Komponen :", komponen)
    st.write("Jenis Ancaman :", ancaman)

    st.metric("Risk Score", risk)

    st.progress(risk / 25)

    # Menentukan kategori risiko
    if risk >= 20:
        st.error("Kategori: KRITIS")
        st.write("Lakukan penanganan segera.")

    elif risk >= 10:
        st.warning("Kategori: TINGGI")
        st.write("Prioritaskan perbaikan keamanan.")

    elif risk >= 5:
        st.info("Kategori: SEDANG")
        st.write("Lakukan monitoring dan mitigasi.")

    else:
        st.success("Kategori: RENDAH")
        st.write("Lakukan pemantauan berkala.")

    # Rekomendasi berdasarkan komponen
    st.subheader("Rekomendasi Keamanan")

    if komponen == "CPU":
        st.write("Perbarui microcode CPU dan sistem operasi.")

    elif komponen == "RAM":
        st.write("Terapkan perlindungan memori sesuai ancaman.")

    elif komponen == "Cache":
        st.write("Terapkan mitigasi side-channel.")

    elif komponen == "SSD/HDD":
        st.write("Gunakan enkripsi dan backup data.")

    elif komponen == "BIOS/UEFI":
        st.write("Aktifkan Secure Boot dan update firmware.")

    elif komponen == "USB":
        st.write("Batasi akses perangkat eksternal.")

    elif komponen == "Operating System":
        st.write("Lakukan security patch dan pembatasan hak akses.")

st.divider()

st.caption("Praktikum Arsitektur dan Organisasi Komputer")
