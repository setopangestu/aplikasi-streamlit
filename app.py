import streamlit as st

st.set_page_config(page_title="Gaming PC Analyzer", page_icon="🎮", layout="wide")

# ================= DATA SIMULASI =================
# Harga dan angka performa hanya simulasi, bukan harga pasar

KONFIGURASI = {
    "A - Hemat": {
        "CPU": "AMD Ryzen 5 5600", "Arsitektur": "x86-64 (Zen 3)",
        "Core": 6, "Thread": 12, "Clock": "3,5 - 4,4 GHz",
        "L1": "384 KB", "L2": "3 MB", "L3": "32 MB",
        "GPU": "NVIDIA RTX 4060", "VRAM": 8,
        "RAM": 16, "Jenis RAM": "DDR4-3200",
        "Storage": 512, "Jenis Storage": "SSD NVMe PCIe 3.0",
        "Kecepatan": "Baca 3500 / Tulis 3000 MB/s",
        "Harga": 12500000,
    },
    "B - Seimbang": {
        "CPU": "AMD Ryzen 5 7600", "Arsitektur": "x86-64 (Zen 4)",
        "Core": 6, "Thread": 12, "Clock": "3,8 - 5,1 GHz",
        "L1": "384 KB", "L2": "6 MB", "L3": "32 MB",
        "GPU": "NVIDIA RTX 5060 Ti", "VRAM": 16,
        "RAM": 32, "Jenis RAM": "DDR5-6000",
        "Storage": 1000, "Jenis Storage": "SSD NVMe PCIe 4.0",
        "Kecepatan": "Baca 5000 / Tulis 4500 MB/s",
        "Harga": 17500000,
    },
    "C - Performa Tinggi": {
        "CPU": "AMD Ryzen 7 7800X3D", "Arsitektur": "x86-64 (Zen 4)",
        "Core": 8, "Thread": 16, "Clock": "4,2 - 5,0 GHz",
        "L1": "512 KB", "L2": "8 MB", "L3": "96 MB",
        "GPU": "NVIDIA RTX 5070 Ti", "VRAM": 16,
        "RAM": 32, "Jenis RAM": "DDR5-6000",
        "Storage": 2000, "Jenis Storage": "SSD NVMe PCIe 4.0",
        "Kecepatan": "Baca 7000 / Tulis 6000 MB/s",
        "Harga": 30000000,
    },
}

WORKLOAD = {
    "Game Esports 1080p": {"Core": 6, "RAM": 16, "Storage": 500, "VRAM": 8},
    "Game AAA 1080p": {"Core": 6, "RAM": 16, "Storage": 1000, "VRAM": 8},
    "Game AAA 1440p": {"Core": 6, "RAM": 32, "Storage": 1000, "VRAM": 12},
}

SKENARIO = {
    "Ringan": {"CPU": 20, "GPU": 35, "RAM": 30, "Storage I/O": 15},
    "Sedang": {"CPU": 65, "GPU": 70, "RAM": 75, "Storage I/O": 50},
    "Berat": {"CPU": 95, "GPU": 98, "RAM": 90, "Storage I/O": 88},
}

# Penyebab, dampak, dan saran kalau pemakaian komponen tinggi
PENJELASAN = {
    "CPU": ("Logika game, fisika, dan aplikasi latar belakang terlalu berat",
            "FPS tidak stabil dan game patah-patah",
            "Tutup aplikasi lain atau upgrade CPU"),
    "GPU": ("Resolusi atau pengaturan grafis terlalu tinggi",
            "FPS turun",
            "Turunkan grafis atau upgrade GPU"),
    "RAM": ("Game dan aplikasi lain memakai banyak memori",
            "Stutter karena data dipindah ke storage (paging)",
            "Tutup aplikasi lain atau tambah RAM"),
    "Storage I/O": ("Banyak data dibaca atau ditulis bersamaan",
                    "Loading lama dan tekstur telat muncul",
                    "Hentikan unduhan atau gunakan SSD lebih cepat"),
}


# ================= FUNGSI =================
def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def status(persen):
    if persen >= 85:
        return "Critical"
    elif persen >= 70:
        return "Warning"
    else:
        return "Normal"


def tampilkan_status(nama, persen):
    teks = f"{nama}: {persen}% - {status(persen)}"
    if status(persen) == "Critical":
        st.error(teks)
    elif status(persen) == "Warning":
        st.warning(teks)
    else:
        st.success(teks)


# ================= SIDEBAR =================
st.sidebar.title("🎮 GAMING ANALYZER")

st.sidebar.subheader("Identitas Mahasiswa")
nama = st.sidebar.text_input("Nama")
nim = st.sidebar.text_input("NIM")
kelas = st.sidebar.text_input("Kelas")
anggota = st.sidebar.text_input("Anggota kelompok", value="- (mandiri)")

menu = st.sidebar.radio("Menu", [
    "Dashboard", "Kebutuhan Sistem", "Spesifikasi Hardware",
    "I/O dan Interconnection", "Analisis Performa", "Bottleneck",
    "Alternatif Arsitektur", "Rekomendasi",
])

st.sidebar.divider()
st.sidebar.subheader("Kebutuhan Sistem")
jenis = st.sidebar.selectbox("Jenis workload", list(WORKLOAD))
anggaran = st.sidebar.number_input("Anggaran (Rp)", min_value=0, value=18000000, step=500000)
minimum = WORKLOAD[jenis]

st.sidebar.divider()
st.sidebar.subheader("Simulasi Performa")
skenario = st.sidebar.selectbox("Skenario pengujian", list(SKENARIO), index=1)
performa = {}
for komponen, nilai in SKENARIO[skenario].items():
    # key memakai nama skenario supaya slider ikut berubah saat skenario diganti
    performa[komponen] = st.sidebar.slider(
        f"{komponen} (%)", 0, 100, nilai, key=f"{skenario}-{komponen}")

# ================= ANALISIS =================
kritis = [k for k, v in performa.items() if status(v) == "Critical"]

# Konfigurasi A adalah spesifikasi awal yang diuji
awal = KONFIGURASI["A - Hemat"]


def memenuhi(k):
    return (k["Core"] >= minimum["Core"] and k["RAM"] >= minimum["RAM"]
            and k["Storage"] >= minimum["Storage"] and k["VRAM"] >= minimum["VRAM"])


perlu_upgrade = "CPU" in kritis or "GPU" in kritis or "RAM" in kritis or "Storage I/O" in kritis

pilihan = None
# Urutan KONFIGURASI dari termurah, jadi yang pertama cocok adalah yang paling hemat
for nama_konfig, k in KONFIGURASI.items():
    if perlu_upgrade and nama_konfig == "A - Hemat":
        continue
    if memenuhi(k) and k["Harga"] <= anggaran:
        pilihan = nama_konfig
        break

# ================= HALAMAN =================
st.title("🎮 Gaming PC Architecture Analyzer")
st.caption("Project Akhir Arsitektur dan Organisasi Komputer | Studi Kasus: Komputer Gaming")
st.info("Seluruh angka performa dan harga adalah data simulasi.")

if menu == "Dashboard":
    st.subheader(f"{nama or 'Nama belum diisi'} | {nim or 'NIM'} | {kelas or 'Kelas'}")
    st.write(f"Anggota kelompok: {anggota}")
    st.write(f"Workload: **{jenis}** | Anggaran: **{rupiah(anggaran)}** | Skenario: **{skenario}**")
    kolom = st.columns(4)
    for kol, (komponen, nilai) in zip(kolom, performa.items()):
        kol.metric(komponen, f"{nilai}%")
        kol.progress(nilai / 100)
        kol.caption(status(nilai))
    st.bar_chart({"Komponen": list(performa), "Pemakaian (%)": list(performa.values())},
                 x="Komponen", y="Pemakaian (%)")

elif menu == "Kebutuhan Sistem":
    st.subheader("Identifikasi Kebutuhan Sistem")
    st.table([
        {"Parameter": "Studi kasus", "Kebutuhan": "Komputer Gaming"},
        {"Parameter": "Workload", "Kebutuhan": jenis},
        {"Parameter": "Anggaran", "Kebutuhan": rupiah(anggaran)},
        {"Parameter": "Core minimum", "Kebutuhan": f"{minimum['Core']} core"},
        {"Parameter": "RAM minimum", "Kebutuhan": f"{minimum['RAM']} GB"},
        {"Parameter": "Storage minimum", "Kebutuhan": f"{minimum['Storage']} GB"},
        {"Parameter": "VRAM minimum", "Kebutuhan": f"{minimum['VRAM']} GB"},
    ])
    st.write("CPU mengolah logika game, GPU menggambar tampilan, RAM menampung data "
             "yang sedang dipakai, dan SSD mempercepat loading.")

elif menu == "Spesifikasi Hardware":
    st.subheader("Spesifikasi Hardware")
    dipilih = st.selectbox("Lihat konfigurasi", list(KONFIGURASI))
    k = KONFIGURASI[dipilih]
    st.write("**CPU**")
    st.table([{"Bagian": b, "Nilai": str(k[b])} for b in
              ["CPU", "Arsitektur", "Core", "Thread", "Clock"]])
    st.write("**Memory dan Cache**")
    st.table([
        {"Bagian": "RAM", "Nilai": f"{k['RAM']} GB {k['Jenis RAM']}"},
        {"Bagian": "Cache L1 (total)", "Nilai": k["L1"]},
        {"Bagian": "Cache L2 (total)", "Nilai": k["L2"]},
        {"Bagian": "Cache L3", "Nilai": k["L3"]},
    ])
    st.write("**Storage dan GPU**")
    st.table([
        {"Bagian": "Jenis storage", "Nilai": k["Jenis Storage"]},
        {"Bagian": "Kapasitas", "Nilai": f"{k['Storage']} GB"},
        {"Bagian": "Kecepatan (simulasi)", "Nilai": k["Kecepatan"]},
        {"Bagian": "GPU", "Nilai": f"{k['GPU']} {k['VRAM']} GB"},
    ])
    st.caption("L1 paling cepat dan paling kecil, L2 lebih besar, L3 dipakai bersama antar core.")

elif menu == "I/O dan Interconnection":
    st.subheader("Hubungan Antar Komponen")
    st.graphviz_chart("""
    digraph {
        CPU -> RAM [label="Memory bus", dir=both]
        CPU -> GPU [label="PCIe", dir=both]
        CPU -> SSD_NVMe [label="PCIe", dir=both]
        CPU -> Chipset [dir=both]
        Chipset -> SATA [dir=both]
        Chipset -> USB [dir=both]
    }
    """)
    st.table([
        {"Jalur": "Memory bus", "Fungsi": "Menghubungkan CPU dan RAM"},
        {"Jalur": "PCIe", "Fungsi": "Jalur cepat untuk GPU dan SSD NVMe"},
        {"Jalur": "SATA", "Fungsi": "SSD SATA atau HDD, lebih lambat dari NVMe"},
        {"Jalur": "USB", "Fungsi": "Mouse, keyboard, headset, controller"},
    ])
    st.caption("Diagram konsep. Susunan sebenarnya tergantung motherboard.")

elif menu == "Analisis Performa":
    st.subheader(f"Analisis Performa - Skenario {skenario}")
    st.caption("Ubah angka lewat slider di sidebar.")
    st.bar_chart({"Komponen": list(performa), "Pemakaian (%)": list(performa.values())},
                 x="Komponen", y="Pemakaian (%)")
    st.subheader("Perbandingan Tiga Skenario")
    grafik = {"Komponen": list(performa)}
    for nama_skenario, data in SKENARIO.items():
        grafik[nama_skenario] = list(data.values())
    st.line_chart(grafik, x="Komponen", y=list(SKENARIO))
    st.subheader("Hasil Tiga Skenario Pengujian")
    for nama_skenario, data in SKENARIO.items():
        st.write(f"**Skenario {nama_skenario}**")
        baris = []
        for komponen, nilai in data.items():
            if nilai >= 70:
                sebab, dampak, saran = PENJELASAN[komponen]
            else:
                sebab = "Beban masih di bawah kapasitas"
                dampak = "Tidak ada gangguan berarti"
                saran = "Pantau saja"
            baris.append({"Komponen": komponen, "Pemakaian": f"{nilai}%", "Status": status(nilai),
                          "Penyebab": sebab, "Dampak": dampak, "Rekomendasi": saran})
        st.table(baris)

elif menu == "Bottleneck":
    st.subheader("Deteksi Potensi Bottleneck")
    for komponen, nilai in performa.items():
        tampilkan_status(komponen, nilai)
        if nilai >= 70:
            sebab, dampak, saran = PENJELASAN[komponen]
            st.write(f"Penyebab: {sebab}. Dampak: {dampak}. Saran: {saran}.")
    st.caption("0-69% Normal, 70-84% Warning, 85-100% Critical. "
               "Ini indikasi simulasi, bukan bukti pasti bottleneck.")

elif menu == "Alternatif Arsitektur":
    st.subheader("Perbandingan Alternatif")
    st.table([{"Nama": n, "CPU": k["CPU"], "GPU": k["GPU"], "RAM": f"{k['RAM']} GB",
               "Storage": f"{k['Storage']} GB", "Harga": rupiah(k["Harga"]),
               "Anggaran": "Cukup" if k["Harga"] <= anggaran else "Kurang",
               "Kebutuhan": "Memenuhi" if memenuhi(k) else "Belum memenuhi"}
              for n, k in KONFIGURASI.items()])
    st.bar_chart({"Nama": list(KONFIGURASI), "Harga (Rp)": [k["Harga"] for k in KONFIGURASI.values()]},
                 x="Nama", y="Harga (Rp)")

elif menu == "Rekomendasi":
    st.subheader("Rekomendasi Solusi")
    if kritis:
        st.error("Komponen Critical: " + ", ".join(kritis))
        for komponen in kritis:
            st.write(f"- {komponen}: {PENJELASAN[komponen][2]}")
    else:
        st.success("Tidak ada komponen berstatus Critical.")

    if pilihan:
        k = KONFIGURASI[pilihan]
        st.success(f"Konfigurasi terpilih: {pilihan}")
        st.write(f"CPU: {k['CPU']} | GPU: {k['GPU']} | RAM: {k['RAM']} GB | Storage: {k['Storage']} GB")
        st.write(f"Total: {rupiah(k['Harga'])} | Sisa anggaran: {rupiah(anggaran - k['Harga'])}")
        if perlu_upgrade:
            st.write(f"Alasan: spesifikasi awal ({awal['CPU']}, {awal['GPU']}) terindikasi kewalahan, "
                     "jadi dipilih upgrade termurah yang memenuhi kebutuhan dan anggaran.")
        else:
            st.write("Alasan: konfigurasi termurah yang memenuhi kebutuhan dan anggaran.")
    else:
        st.warning("Belum ada konfigurasi yang sesuai. Naikkan anggaran atau turunkan target workload.")

st.divider()
st.caption(f"Developed by {nama or '-'} | {nim or '-'} | Python & Streamlit")