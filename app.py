import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(page_title="AI Credit Scoring Engine", layout="wide")
st.title("🛡️ AI-Driven Credit Risk Dashboard")
st.markdown("---")

st.sidebar.header("📋 Input Data Calon Nasabah")

def user_input_features():
    req_amount = st.sidebar.number_input("Jumlah Pinjaman (Rp)", min_value=1000000, value=20000000, step=1000000)
    income = st.sidebar.number_input("Pendapatan Bulanan (Rp)", min_value=0, value=12000000)
    expense = st.sidebar.number_input("Pengeluaran Bulanan (Rp)", min_value=0, value=4000000)
    defaults = st.sidebar.slider("Riwayat Gagal Bayar (Kali)", 0, 5, 0)
    
    net_savings = income - expense
    
    data = {
        'requested_amount': req_amount,
        'total_income': income,
        'total_expense': expense,
        'net_savings': net_savings,
        'past_default_cases': defaults
    }
    return pd.DataFrame(data, index=[0])

df_input = user_input_features()

st.subheader("🔍 Ringkasan Data Nasabah")
col1, col2, col3 = st.columns(3)
col1.metric("Pinjaman Diminta", f"Rp {df_input['requested_amount'][0]:,.0f}")
col2.metric("Sisa Tabungan", f"Rp {df_input['net_savings'][0]:,.0f}")
col3.metric("Riwayat Default", f"{df_input['past_default_cases'][0]} Kali")

st.markdown("---")
st.subheader("🤖 Analisis AI & Keputusan")

if st.button("Jalankan Prediksi Risiko"):
    try:
        model = joblib.load('model_kredit_xgb_pintar.pkl')
        prediction = model.predict(df_input)
        
        if prediction[0] == 1:
            st.success("✅ **STATUS: APPROVED**")
            st.balloons()
            st.write("Nasabah dinilai memiliki risiko rendah dan layak mendapatkan pinjaman.")
        else:
            st.error("🚨 **STATUS: REJECTED**")
            st.warning("Peringatan: Nasabah memiliki risiko gagal bayar yang tinggi berdasarkan pola data historis.")
            
    except:
        st.info("⚠️ Model AI belum terdeteksi. Pastikan file 'model_kredit_xgb_pintar.pkl' sudah ada.")

st.markdown("---")
st.caption("Developed by Hangger | Portfolio Project: End-to-End Credit Scoring System")
