# 🔑 TUGAS MANDIRI 4: ADA BRUTE FORCE (PASSWORD CRACKER)

Aplikasi ini dibuat untuk memenuhi Tugas Mandiri 4 mata kuliah Analisis Desain Algoritma Pemrograman (ADA). Sistem ini mendemonstrasikan algoritma **Brute Force** untuk memecahkan password numerik berdasarkan kombinasi format tanggal lahir (DDMMYYYY).

<div align="center">
  <img src="https://drive.google.com/uc?export=view&id=1z3j7PMmnljf-4vuft-p7nfW4mKnruzS2" alt="Brute Force Animation" width="600"/>
</div>

## 👥 IDENTITAS
- **Nama**: Muhammad Arif Wicaksono
- **NPM**: 2410631170034
- **Kelas**: 4A Informatika

## 🚀 FITUR PROYEK
Aplikasi ini diadaptasi dari versi CLI menjadi versi Web Interaktif berbasis Streamlit.
- **Visualisasi Animasi (Real-time Logs)**: Menampilkan proses penebakan brute force dari tanggal 01 sampai 31 dan bulan 01 sampai 12 secara real-time.
- **Parameter Kustom**: Anda dapat mengganti **Target Password** dan **Tahun** secara langsung melalui Sidebar untuk melihat bagaimana Brute Force menyesuaikan jumlah percobaannya.
- **Penyesuaian Delay**: Pengguna bisa mengatur kecepatan animasi dari sangat cepat hingga lambat untuk memantau prosesnya.

## 🛠️ PANDUAN INSTALASI LOKAL

**Prasyarat**
Pastikan Anda sudah menginstal Python 3.8 - 3.11 di komputer Anda.

1️⃣ **Clone Repository**
```bash
git clone https://github.com/Rif340/TugasMandiri4_ADA_BruteForce.git
cd TugasMandiri4_ADA_BruteForce
```

2️⃣ **Install Dependensi**
Instal pustaka-pustaka Python yang dibutuhkan:
```bash
pip install -r requirements.txt
```

3️⃣ **Jalankan Aplikasi**
Mulai server lokal Streamlit Anda dengan perintah:
```bash
streamlit run app.py
```
Aplikasi akan otomatis terbuka di browser Anda pada alamat `http://localhost:8501`.

## 💻 TECH STACK
- Python 3 (Logika & Algoritma Utama)
- Streamlit (Framework Web UI)
