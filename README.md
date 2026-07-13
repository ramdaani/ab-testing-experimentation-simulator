# 📊 A/B Testing & Business Experimentation Simulator

Platform simulator interaktif berbasis Python dan Streamlit untuk melakukan uji signifikansi statistik secara otomatis pada eksperimen produk, fitur aplikasi, dan strategi promosi bisnis retail/e-commerce.

---

## 💡 Mengenal A/B Testing

### Apa itu A/B Testing?
**A/B Testing** (atau *Split Testing*) adalah metode ilmiah yang digunakan untuk membandingkan dua versi dari satu variabel (Versi A vs Versi B) guna menentukan versi mana yang memberikan performa atau dampak bisnis paling maksimal. 

Dalam skala industri, pengguna aplikasi atau konsumen akan dibagi menjadi dua kelompok secara acak dalam waktu yang bersamaan:
* **Grup Kontrol (A):** Kelompok pengguna yang tetap melihat sistem lama / tanpa perubahan.
* **Grup Treatment (B):** Kelompok pengguna yang melihat sistem baru / strategi promosi baru.



---

## 🎯 Mengapa Proyek Ini Dibuat? (Latar Belakang & Tujuan)

### 1. Masalah di Industri
Banyak tim bisnis atau manajemen mengambil keputusan berdasarkan intuisi, tren sesaat, atau sekadar tebak-tebakan (*guesswork*). Saat terjadi kenaikan penjualan setelah fitur baru dirilis, mereka sering kali langsung mengeklaim bahwa fitur itulah penyebabnya. Padahal, bisa jadi kenaikan tersebut didorong oleh faktor luar (*noise*) seperti tanggal gajian, efek musiman (*seasonal effect*), atau kampanye iklan kompetitor yang sedang mati.

Menerapkan perubahan ke 100% pengguna tanpa pengujian yang valid sangat berisiko tinggi secara finansial (*high risk*). Jika ternyata konsumen tidak menyukai perubahan tersebut, omzet perusahaan bisa anjlok dalam sekejap.

### 2. Tujuan Proyek
Proyek ini dibangun untuk menyelesaikan masalah tersebut dengan menyediakan alat bantu keputusan (*decision-support tool*) yang bertujuan untuk:
* **Membuktikan Kausalitas (Sebab-Akibat):** Mengisolasi faktor luar dan membuktikan secara ilmiah menggunakan ilmu statistik inferensial apakah variasi baru benar-benar membawa dampak nyata atau hanya kebetulan acak (*noise*).
* **Mitigasi Risiko Finansial:** Membantu manajer produk atau jajaran direksi memvalidasi hasil eksperimen skala kecil sebelum fitur dilepas secara permanen ke seluruh pasar (*Rollout 100%*).
* **Otomatisasi Analisis Bisnis:** Mengintegrasikan rumus statistik kompleks (`Z-test` dan `Welch's t-test`) ke dalam *dashboard* interaktif yang ramah pengguna, sehingga pengambil keputusan tidak perlu menulis kode manual dari awal.

---

## 📦 Objek & Metrik yang Diuji

Simulator ini menangani dua skenario pengujian riil yang paling krusial di dunia retail dan e-commerce:

### Skenario 1: Optimasi Rasio Konversi (Data Diskret / Proporsi)
* **Kasus Bisnis:** Menguji efektivitas perubahan warna tombol *checkout* aplikasi (Tombol Abu-abu Lama vs Tombol Hijau Baru).
* **Metrik Utama:** *Conversion Rate (CR)* atau *Click-Through Rate (CTR)*.
* **Metode Statistik:** **Z-Test for Two Independent Proportions**.

### Skenario 2: Optimasi Nilai Transaksi (Data Kontinu / Rata-rata)
* **Kasus Bisnis:** Menguji skema promosi akhir bulan untuk mendongkrak nilai keranjang belanja pelanggan (Promo Diskon Flat Rp10rb vs Promo Gratis Ongkir min. belanja Rp150rb).
* **Metrik Utama:** *Average Order Value (AOV)* atau *Average Revenue per User (ARPU)*.
* **Metode Statistik:** **Two-Sample Independent t-Test (Welch's t-test)**.

---

## ⚙️ Alur Kerja Sistem (Workflow)

1.  **Input Parameter:** Pengguna memasukkan data ringkasan hasil lapangan (ukuran sampel, rata-rata historis, atau target performa) melalui panel kontrol Streamlit.
2.  **Simulasi Data Mentah (`NumPy`):** Sistem bertindak sebagai pabrik data yang mereka ulang ribuan baris data transaksi acak di dalam memori menggunakan distribusi matematika (**Binomial** untuk konversi dan **Normal/Gaussian** untuk nilai uang).
3.  **Evaluasi Statistik (`SciPy`):** *Engine* berbasis OOP menghitung nilai *uplift* performa, nilai statistik ($Z$ atau $t$), serta nilai signifikansi (**p-value**).
4.  **Rekomendasi Cerdas:** Sistem mendeteksi arah tren data. Jika hasil signifikan secara statistik tetapi arahnya negatif (merugikan bisnis), sistem secara otomatis akan mengeluarkan instruksi tegas untuk membatalkan rilis (*Rollback*).

---

## 🛠️ Arsitektur Folder Proyek

```text
📦 ab-testing-experimentation-simulator
 ┣ 📂 assets
 ┃ ┗ 📜 dashboard_preview.png
 ┣ 📂 src
 ┃ ┣ 📜 __init__.py          # Penanda modul Python
 ┃ ┗ 📜 evaluator.py         # OOP Core Logic: Class DataGenerator & ABTestEvaluator
 ┣ 📜 app.py                # Dashboard Antarmuka (Streamlit UI)
 ┗ 📜 requirements.txt      # Dependency Library
 ```

## 🚀 Cara Menjalankan Proyek

1. Clone Repositori

```Bash
git clone [https://github.com/ramdaani/ab-testing-experimentation-simulator.git](https://github.com/ramdaani/ab-testing-experimentation-simulator.git)
cd ab-testing-experimentation-simulator
```

2. Instal Dependency
Pastikan Anda sudah menginstal Python, kemudian jalankan perintah berikut:

```Bash
pip install -r requirements.txt
```

3. Jalankan Dashboard
Eksekusi perintah berikut di terminal untuk membuka aplikasi interaktif di browser lokal Anda:

```Bash
streamlit run app.py
```

## 📊 Contoh Output Dashboard

Berikut adalah tampilan antarmuka *dashboard* simulator saat melakukan pengujian signifikansi strategi promosi bisnis:

![Dashboard Preview](assets/dashboard_preview.png)