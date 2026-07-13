import streamlit as st
import pandas as pd
import numpy as np
from src.evaluator import DataGenerator, ABTestEvaluator

st.set_page_config(page_title="A/B Testing Simulator", layout="wide")

st.title("📊 A/B Testing & Business Experimentation Simulator")
st.write("Platform simulator interaktif untuk membuktikan signifikansi perubahan fitur/promo secara ilmiah menggunakan ilmu statistik.")

evaluator = ABTestEvaluator(alpha=0.05)

# Navigasi Kasus Bisnis
tab1, tab2 = st.tabs(["🛒 Skenario 1: Conversion Rate (Tombol Hijau vs Abu)", "💰 Skenario 2: Average Revenue (Gratis Ongkir vs Diskon)"])

with tab1:
    st.header("Optimasi Konversi Pembelian (Z-Test Proportions)")
    st.write("Menguji apakah pengubahan warna tombol checkout ke warna hijau terang sukses menaikkan rasio transaksi.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Grup A (Kontrol - Tombol Abu)")
        sample_a = st.slider("Jumlah Sampel Pengunjung A", 1000, 50000, 10000, step=1000, key="sample_a")
        base_rate_a = st.slider("Baseline CR Kontrol (%)", 1.0, 20.0, 5.0, step=0.5, key="rate_a") / 100
        
    with col2:
        st.subheader("Grup B (Treatment - Tombol Hijau)")
        sample_b = st.slider("Jumlah Sampel Pengunjung B", 1000, 50000, 10500, step=1000, key="sample_b")
        target_rate_b = st.slider("Ekspektasi CR Treatment (%)", 1.0, 20.0, 5.8, step=0.5, key="rate_b") / 100

    if st.button("Jalankan Simulasi & Z-Test", key="btn_z"):
        # 1. Generate data secara interaktif di memori
        np.random.seed(42)
        data_a = DataGenerator.generate_binomial_data(sample_a, base_rate_a)
        data_b = DataGenerator.generate_binomial_data(sample_b, target_rate_b)
        
        # 2. Hitung statistik inferensial via engine OOP
        res = evaluator.analyze_proportion(data_a, data_b)
        
        # 3. Tampilkan metrik utama
        m1, m2, m3 = st.columns(3)
        m1.metric("Conversion Rate Kontrol", f"{res['control_metric']}%")
        m2.metric("Conversion Rate Treatment", f"{res['treatment_metric']}%")
        m3.metric("Uplift Efektivitas", f"{res['uplift']}%")
        
        st.write("---")
        st.write(f"**P-Value Hasil Simulasi:** `{res['p_value']}` | **Z-Statistic:** `{res['statistic_value']}`")
        
        if res['is_significant']:
            # Cek apakah arahnya positif atau negatif
            if res['uplift'] > 0:
                st.success("🎉 **SIGNIFIKAN SECARA STATISTIK!** Desain baru terbukti memberikan dampak positif nyata. Direkomendasikan untuk rilis penuh (*Rollout 100%*).")
            else:
                st.error("📉 **SIGNIFIKAN TAPI NEGATIF!** Desain baru secara signifikan justru **menurunkan** konversi. Segera batalkan perubahan dan kembali ke desain lama (*Rollback*).")
        else:
            st.warning("⚠️ **TIDAK SIGNIFIKAN.** Perbedaan hasil kemungkinan besar hanya karena faktor kebetulan (*noise*). Jangan buru-buru menerapkan desain baru.")

with tab2:
    st.header("Optimasi Nilai Keranjang Belanja (Welch's t-Test)")
    st.write("Menguji apakah skema promo 'Gratis Ongkir' memicu pelanggan membelanjakan nominal uang lebih banyak dibanding 'Diskon Flat'.")
    
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Grup A (Kontrol - Diskon Flat Rp10rb)")
        sample_c = st.slider("Jumlah Transaksi A", 500, 10000, 2000, step=500, key="sample_c")
        mean_a = st.number_input("Rata-rata Belanja Kontrol (IDR)", value=150000, step=5000)
        
    with col4:
        st.subheader("Grup B (Treatment - Gratis Ongkir)")
        sample_d = st.slider("Jumlah Transaksi B", 500, 10000, 2000, step=500, key="sample_d")
        mean_b = st.number_input("Rata-rata Belanja Treatment (IDR)", value=156000, step=5000)

    if st.button("Jalankan Simulasi & t-Test", key="btn_t"):
        # 1. Generate data kontinu secara interaktif di memori
        np.random.seed(42)
        data_c = DataGenerator.generate_normal_data(sample_c, mean_a, std_dev=25000)
        data_d = DataGenerator.generate_normal_data(sample_d, mean_b, std_dev=28000)
        
        # 2. Hitung statistik inferensial via engine OOP
        res_t = evaluator.analyze_means(data_c, data_d)
        
        # 3. Tampilkan metrik utama
        m4, m5, m6 = st.columns(3)
        m4.metric("Rata-rata Belanja Kontrol", f"Rp {res_t['control_metric']:,}")
        m5.metric("Rata-rata Belanja Treatment", f"Rp {res_t['treatment_metric']:,}")
        m6.metric("Uplift Nilai Belanja", f"{res_t['uplift']}%")
        
        st.write("---")
        st.write(f"**P-Value Hasil Simulasi:** `{res_t['p_value']}` | **t-Statistic:** `{res_t['statistic_value']}`")
        
        if res_t['is_significant']:
            # Cek apakah nilai belanja naik atau malah turun
            if res_t['uplift'] > 0:
                st.success("🎉 **SIGNIFIKAN SECARA STATISTIK!** Strategi promo Gratis Ongkir terbukti secara ilmiah sukses membuat pelanggan belanja lebih banyak. Layak diimplementasikan untuk mendongkrak omzet.")
            else:
                st.error("📉 **SIGNIFIKAN TAPI MERUGIKAN!** Promo Gratis Ongkir secara signifikan justru membuat rata-rata nilai belanja pelanggan **anjlok**. Skema Diskon Flat masih jauh lebih menguntungkan. Jangan di-rollout!")
        else:
            st.warning("⚠️ **TIDAK SIGNIFIKAN.** Kenaikan/perubahan rata-rata belanja terlalu lemah dan rentan bias. Kedua promo tidak memberikan perbedaan perilaku belanja yang masif.")