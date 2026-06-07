import streamlit as st
import time
from bf import brute_force_password

st.set_page_config(page_title="Brute Force Password Cracker", layout="wide")

st.title("Tugas Mandiri 4: Analisis Desain Algoritma Pemrograman")
st.markdown("### Simulasi Algoritma Brute Force untuk Pemecahan Password")

st.sidebar.header("Pengaturan Parameter")
st.sidebar.info("Anda dapat mengubah Target Password dan Tahun untuk melihat bagaimana algoritma Brute Force bekerja secara visual.")
target = st.sidebar.text_input("Target Password (Format DDMMYYYY)", value="01122005")
tahun = st.sidebar.text_input("Tahun (Format YYYY)", value="2005")
delay_slider = st.sidebar.slider("Kecepatan Animasi (Detik/Percobaan)", min_value=0.0, max_value=0.5, value=0.05, step=0.01)

st.write(f"Mencari password **{target}** dengan awalan pencarian di tahun **{tahun}** menggunakan algoritma Brute Force.")

start_btn = st.button("Mulai Brute Force", type="primary")

if start_btn:
    status_placeholder = st.empty()
    st.markdown("**Log Aktivitas (10 Percobaan Terakhir):**")
    log_box = st.empty()
    
    logs = []
    generator = brute_force_password(target, tahun, delay=delay_slider)
    
    for state in generator:
        logs.append(state["message"])
        if len(logs) > 10:
            logs.pop(0)
            
        log_box.code("\n".join(logs), language="plaintext")
        
        if state["status"] == "GAGAL":
            status_placeholder.info(f"Percobaan ke-{state['coba_ke']}: Sedang mencoba kombinasi **{state['password']}**...")
        elif state["status"] == "BERHASIL":
            status_placeholder.success(f"🎉 **BERHASIL!** {state['message']}")
            st.balloons()
        elif state["status"] == "TIDAK DITEMUKAN":
            status_placeholder.error(f"❌ **GAGAL.** {state['message']}")
