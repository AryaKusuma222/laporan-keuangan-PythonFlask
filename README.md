# 💰 FinanceApp - Sistem Laporan Keuangan Pribadi

FinanceApp adalah aplikasi berbasis web fungsional yang dirancang untuk membantu pengguna mengelola catatan pemasukan dan pengeluaran secara terorganisir. Aplikasi ini dibangun dengan arsitektur **Full-Stack** menggunakan **Flask** untuk backend, **MySQL** untuk database, dan **Tailwind CSS** untuk antarmuka yang modern.

---

## 🚀 Fitur Utama

* **Autentikasi User**: Sistem pendaftaran dan login yang aman menggunakan enkripsi password Bcrypt.
* **Ringkasan Keuangan (Dashboard)**: Kartu statistik real-time untuk memantau Total Saldo, Pemasukan, dan Pengeluaran.
* **Grafik Interaktif**: Visualisasi persentase pengeluaran vs pemasukan menggunakan Doughnut Chart dari Chart.js.
* **Manajemen Transaksi (CRUD)**: Pengguna dapat menambah catatan transaksi baru dan menghapus riwayat yang ada dengan mudah.
* **Desain Responsif**: Antarmuka bersih dan profesional yang adaptif di berbagai ukuran layar (Desktop/Mobile).
* **Sistem Notifikasi**: Feedback instan melalui Flash Messages untuk setiap aksi pengguna (Login sukses, data tersimpan, dll).

---

## 🛠️ Teknologi yang Digunakan

* **Backend:** Python 3.x, Flask (Framework)
* **Database:** MySQL (SQLAlchemy ORM)
* **Frontend:** Tailwind CSS (Styling), Chart.js (Visualization)
* **Keamanan:** Flask-Login (Session Management), Flask-Bcrypt (Hashing)

---

## 📦 Panduan Instalasi & Penggunaan

Ikuti langkah-langkah di bawah ini untuk menjalankan proyek di komputer lokal Anda:

### 1. Persiapan Database
* Pastikan **XAMPP** (Apache & MySQL) sudah dalam keadaan **Start**.
* Buka `phpMyAdmin` (localhost/phpmyadmin) dan buat database baru dengan nama: `db_keuangan`.

### 2. Clone dan Instalasi
Buka terminal/CMD di folder proyek Anda:
```bash
# Clone repository ini (jika mengunduh dari GitHub)
git clone [https://github.com/username-kamu/laporan-keuangan-flask.git](https://github.com/username-kamu/laporan-keuangan-flask.git)
cd laporan-keuangan-flask

# Instal library yang dibutuhkan
pip install -r requirements.txt

#Buka file app.py dan pastikan konfigurasi database sudah sesuai dengan user MySQL Anda:
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/db_keuangan'

#Jalankan server Flask dengan perintah:
python app.py
Aplikasi akan berjalan di alamat: http://127.0.0.1:5000

📂 Struktur Proyek
LAPORAN-KEUANGAN-APP/
├── static/
│   ├── css/          # Custom styling
│   └── js/           # Logika Chart & UI
├── templates/        # File HTML (Jinja2)
├── app.py            # Logika utama Backend
├── requirements.txt  # Daftar library Python
└── README.md         # Dokumentasi proyek

🤝 Kontribusi
Jika Anda ingin mengembangkan aplikasi ini lebih lanjut (seperti menambah fitur ekspor PDF atau filter tanggal), silakan lakukan Fork repository ini dan ajukan Pull Request.


Dibuat dengan ❤️ oleh [ARYA KUSUMA]