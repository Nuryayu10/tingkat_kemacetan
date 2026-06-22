import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Sistem Fuzzy Tingkat Kemacetan",
    page_icon="🚗"
)

st.title("🚗 Sistem Fuzzy Tingkat Kemacetan")

# Input jumlah kendaraan
jumlah_kendaraan = st.slider(
    "Jumlah Kendaraan",
    min_value=0,
    max_value=1000,
    value=500
)

# ==========================
# FUNGSI KEANGGOTAAN
# ==========================

def lancar(x):
    if x <= 300:
        return 1
    elif 300 < x < 500:
        return (500 - x) / 200
    else:
        return 0

def padat(x):
    if 300 <= x <= 500:
        return (x - 300) / 200
    elif 500 < x <= 700:
        return (700 - x) / 200
    else:
        return 0

def macet(x):
    if x <= 500:
        return 0
    elif 500 < x < 700:
        return (x - 500) / 200
    else:
        return 1

# ==========================
# FUZZIFIKASI
# ==========================

mu_lancar = lancar(jumlah_kendaraan)
mu_padat = padat(jumlah_kendaraan)
mu_macet = macet(jumlah_kendaraan)

st.subheader("Hasil Fuzzifikasi")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Lancar", f"{mu_lancar:.2f}")

with col2:
    st.metric("Padat", f"{mu_padat:.2f}")

with col3:
    st.metric("Macet", f"{mu_macet:.2f}")

# Menentukan kondisi dominan
hasil = {
    "Lancar": mu_lancar,
    "Padat": mu_padat,
    "Macet": mu_macet
}

kondisi = max(hasil, key=hasil.get)

st.success(f"Kategori Kemacetan: {kondisi}")

# ==========================
# DATA GRAFIK
# ==========================

x = np.arange(0, 1001, 1)

y_lancar = [lancar(i) for i in x]
y_padat = [padat(i) for i in x]
y_macet = [macet(i) for i in x]

# ==========================
# VISUALISASI MATPLOTLIB
# ==========================

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(x, y_lancar, linewidth=3, label="Lancar")
ax.plot(x, y_padat, linewidth=3, label="Padat")
ax.plot(x, y_macet, linewidth=3, label="Macet")

# Garis posisi input
ax.axvline(
    jumlah_kendaraan,
    linestyle="--",
    linewidth=2,
    label=f"Input = {jumlah_kendaraan}"
)

# Titik fuzzifikasi
ax.scatter(jumlah_kendaraan, mu_lancar, s=80)
ax.scatter(jumlah_kendaraan, mu_padat, s=80)
ax.scatter(jumlah_kendaraan, mu_macet, s=80)

ax.set_title("Grafik Fungsi Keanggotaan Tingkat Kemacetan")
ax.set_xlabel("Jumlah Kendaraan")
ax.set_ylabel("Derajat Keanggotaan μ(x)")
ax.set_xlim(0, 1000)
ax.set_ylim(0, 1.1)

ax.grid(True)
ax.legend()

st.pyplot(fig)

# ==========================
# RULE SEDERHANA
# ==========================

st.subheader("Interpretasi")

if kondisi == "Lancar":
    st.info("Lalu lintas relatif lancar.")
elif kondisi == "Padat":
    st.warning("Lalu lintas cukup padat.")
else:
    st.error("Lalu lintas mengalami kemacetan.")