import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
sns.set(style='dark')


day_df = pd.read_csv("https://github.com/malfoycoco/Bike-sharing-kaggle/raw/refs/heads/main/day.csv")
df = day_df  


hari_mapping = {
    0: "Minggu", 1: "Senin", 2: "Selasa", 3: "Rabu",
    4: "Kamis", 5: "Jumat", 6: "Sabtu"
}
df["hari"] = df["weekday"].map(hari_mapping)


st.sidebar.header("Filter Data")
opsi_hari = ["Seminggu"] + list(df["hari"].unique())  
pilih_hari = st.sidebar.selectbox("Pilih Hari", opsi_hari)


if pilih_hari == "Seminggu":
    filtered_df = df  
else:
    filtered_df = df[df["hari"] == pilih_hari]  

st.title("Dashboard Penyewaan Sepeda")

# Visualisasi 1 - Bar Chart Penyewaan Sepeda per Hari
st.subheader(f"Jumlah Penyewaan Sepeda {'Pada Seminggu' if pilih_hari == 'Seminggu' else f'Pada Hari {pilih_hari}'}")
fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=filtered_df, x="hari", y="cnt", palette="viridis", ax=ax)
plt.xlabel("Hari dalam Seminggu")
plt.ylabel("Jumlah Penyewaan Sepeda")
plt.xticks(rotation=45)
st.pyplot(fig)

# Visualisasi 2 - Scatter Plot Suhu & Kecepatan Angin 
st.subheader(f"Pengaruh Suhu dan Kecepatan Angin terhadap Penyewaan Sepeda {'Pada Seminggu' if pilih_hari == 'Seminggu' else f'Pada Hari {pilih_hari}'}")
fig, ax = plt.subplots(figsize=(8, 5))
sns.scatterplot(data=filtered_df, x="atemp", y="cnt", hue="windspeed", palette="viridis", ax=ax)
plt.xlabel("Suhu (atemp)")
plt.ylabel("Jumlah Penyewaan Sepeda")
st.pyplot(fig)


st.subheader(f"Tabel Data Penyewaan Sepeda {'Pada Seminggu' if pilih_hari == 'Seminggu' else f'Pada Hari {pilih_hari}'}")
st.write(filtered_df.head())
