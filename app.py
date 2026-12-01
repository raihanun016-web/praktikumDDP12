from pathlib import Path
import pandas as pd
import streamlit as st

st.title ("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan")

# Membaca dataset dan hitung omzet penjualan
data = pd.read_csv(
    Path(__file__).with_name("penjualan_kantin.csv"),
    encoding="utf-8-sig",
    sep=","
    )

data.columns = data.columns.str.strip().str.lower()
data["tanggal"] = pd.to_datetime(data["tanggal"])
data["omzet"] = data["harga_satuan"] * data["jumlah"]

# Filter di sidebar
periode = st.sidebar.date_input(
  "pilih periode tanggal",
  value=(data["tanggal"].min(), data["tanggal"].max())  
)

if len(periode) != 2:
    st.info("silahkan pilih periode tanggal yang valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("tidak ada data penjualan pada periode ini.")
    st.stop()

# Dua Metrik utama: Omzet dan Penjualan
kolom1, kolom2, = st.columns(2)
omzet = f"RP {data['omzet'].sum():,.0f}".replace(",", ".")

kolom1.metric("omzet penjualan", omzet)
kolom2.metric("jumlah penjualan", f"{data['jumlah'].sum()} unit")

# Grafik dan tabel penjualan
st.subheader("omzet per Hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)