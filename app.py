import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import zipfile

# ==========================================
# 1. KONFIGURASI HALAMAN DASHBOARD
# ==========================================
st.set_page_config(
    page_title="AI Impact on Jobs 2030 Dashboard",
    page_icon="🤖",
    layout="wide"
)

# Mengatur tema visualisasi agar rapi dan seragam
sns.set_theme(style="whitegrid")

# ==========================================
# 2. LOAD & CLEANING DATA (MENGGUNAKAN CACHE)
# ==========================================
@st.cache_data
def load_and_clean_data():
    # Membaca dari file ZIP sesuai dengan struktur dataset kamu
    zip_file_name = "AI Impact on Jobs 2030.zip"
    with zipfile.ZipFile(zip_file_name, 'r') as z:
        csv_file = [f for f in z.namelist() if f.endswith('.csv')][0]
        df = pd.read_csv(z.open(csv_file))
    
    # Proses Pembersihan Data (Defensive & Formatting)
    df_clean = df.copy()
    df_clean.drop_duplicates(inplace=True)
    
    text_columns = ['Job_Title', 'Education_Level', 'Risk_Category']
    for col in text_columns:
        df_clean[col] = df_clean[col].str.strip()
        
    return df_clean

# Memanggil data yang telah dibersihkan
df_clean = load_and_clean_data()

# ==========================================
# 3. SIDEBAR / FILTER INTERAKTIF
# ==========================================
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2103/2103832.png", width=100)
st.sidebar.title("Navigasi & Filter")
st.sidebar.markdown("Gunakan kontrol di bawah untuk memfilter data pada dashboard.")

# Filter Berdasarkan Tingkat Pendidikan
categories = ["Semua"] + list(df_clean['Education_Level'].unique())
selected_education = st.sidebar.selectbox("Pilih Tingkat Pendidikan Minimum:", categories)

# Mengaplikasikan Filter ke Dataset
if selected_education != "Semua":
    filtered_df = df_clean[df_clean['Education_Level'] == selected_education]
else:
    filtered_df = df_clean

# ==========================================
# 4. HEADER UTAMA DASHBOARD
# ==========================================
st.title("🤖 AI Impact on Jobs 2030 Dashboard")
st.markdown("""
Dashboard interaktif ini menyajikan analisis mendalam mengenai prediksi dampak kecerdasan buatan (AI) terhadap berbagai profesi menjelang tahun 2030. 
Data diekstrak langsung dari kompetisi Kaggle.
""")
st.markdown("---")

# Menampilkan Ringkasan Metrik Utama (KPIs)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Profesi Teranalisis", f"{len(filtered_df)} Pekerjaan")
with col2:
    st.metric("Rata-Rata Gaji Tahunan", f"${filtered_df['Average_Salary'].mean():,.0f}")
with col3:
    st.metric("Rata-Rata Paparan AI", f"{filtered_df['AI_Exposure_Index'].mean() * 100:.1f}%")

st.markdown("---")

# ==========================================
# 5. VISUALISASI PERTANYAAN BISNIS 1
# ==========================================
st.header("📊 Pertanyaan 1: Strategi Reskilling & Ketahanan Tenaga Kerja")
st.subheader("Top 10 Profesi dengan Probabilitas Otomatisasi Tertinggi di Tahun 2030")

top_high_risk = filtered_df.groupby('Job_Title')['Automation_Probability_2030'].mean().sort_values(ascending=False).head(10).reset_index()

fig1, ax1 = plt.subplots(figsize=(10, 4))
sns.barplot(x='Automation_Probability_2030', y='Job_Title', data=top_high_risk, palette='Reds_r', ax=ax1)
ax1.set_xlabel('Probabilitas Otomatisasi (0 - 1)')
ax1.set_ylabel('Nama Profesi')
st.pyplot(fig1)

with st.expander("💡 Lihat Hasil Analisis & Insight Bisnis (Pertanyaan 1)"):
    st.write("""
    * **Interpretasi Grafik:** Menampilkan daftar pekerjaan yang paling rentan digantikan oleh otomatisasi AI berdasarkan filter pendidikan yang dipilih.
    * **Rekomendasi Bisnis:** HR harus segera mengintervensi lini pekerjaan ini dengan pelatihan ulang (*reskilling*) yang berfokus pada kapabilitas non-repetitif atau manajemen sistem bertenaga AI.
    """)

st.markdown("---")

# ==========================================
# 6. VISUALISASI PERTANYAAN BISNIS 2
# ==========================================
st.header("📊 Pertanyaan 2: Optimasi Anggaran Kompensasi Talenta Siap-AI")
st.subheader("Analisis Korelasi: AI Exposure Index vs Rata-Rata Gaji Karyawan")

fig2, ax2 = plt.subplots(figsize=(10, 4))
sns.regplot(x='AI_Exposure_Index', y='Average_Salary', data=filtered_df, 
            scatter_kws={'alpha':0.4, 'color': '#1f77b4'}, line_kws={'color': 'red', 'linewidth': 2}, ax=ax2)
ax2.set_xlabel('AI Exposure Index (Tingkat Keterlibatan AI)')
ax2.set_ylabel('Rata-Rata Gaji (USD)')
st.pyplot(fig2)

with st.expander("💡 Lihat Hasil Analisis & Insight Bisnis (Pertanyaan 2)"):
    st.write("""
    * **Interpretasi Grafik:** Garis regresi merah memperlihatkan arah hubungan antara seberapa sering suatu profesi bersinggungan dengan AI terhadap nilai gajinya di pasar.
    * **Rekomendasi Bisnis:** Jika pola berkorelasi positif, perusahaan wajib menaikkan standar anggaran rekrutmen sekitar 10-15% agar mampu memenangkan persaingan talenta yang melek AI (*AI-ready*).
    """)

st.markdown("---")

# ==========================================
# 7. VISUALISASI PERTANYAAN BISNIS 3
# ==========================================
st.header("📊 Pertanyaan 3: Perencanaan Investasi Pendidikan Korporat")
st.subheader("Distribusi Risiko Otomatisasi Berdasarkan Tingkat Pendidikan Minimum")

fig3, ax3 = plt.subplots(figsize=(10, 4))
sns.boxplot(x='Education_Level', y='Automation_Probability_2030', data=df_clean, palette='Set2',
            order=["High School", "Bachelor's", "Master's", "PhD"], ax=ax3)
ax3.set_xlabel('Tingkat Pendidikan')
ax3.set_ylabel('Probabilitas Otomatisasi 2030')
st.pyplot(fig3)

with st.expander("💡 Lihat Hasil Analisis & Insight Bisnis (Pertanyaan 3)"):
    st.write("""
    * **Interpretasi Grafik:** Analisis boxplot menunjukkan sebaran risiko otomatisasi global. Latar belakang akademis yang lebih tinggi (*Master's* dan *PhD*) terbukti memiliki kotak distribusi risiko yang jauh lebih rendah dan aman.
    * **Rekomendasi Bisnis:** Alokasi anggaran beasiswa pendidikan korporat jangka panjang sebaiknya difokuskan pada tingkat sertifikasi spesialis tinggi atau jenjang pascasarjana demi ROI (*Return on Investment*) talenta yang aman dari disrupsi.
    """)

# Footer Aplikasi
st.sidebar.markdown("---")
st.sidebar.caption("Dibuat untuk Solusi Proyek Data Science Korporat © 2026")