# BAB II — IDENTIFIKASI ASET, THREAT, RISK REGISTER, CWE, DAN SKOR CVSS

**Disusun Oleh:** Muhamad Zahran A (`6304240079`)  
**Dosen Pengampu:** Muhammad Asep Subandri, M.Kom  
**Laporan PDF:** [`../reports/6304240079_Muhamad_Zahran_A_Bab2.pdf`](../reports/6304240079_Muhamad_Zahran_A_Bab2.pdf)

---

## A. Deskripsi Sistem

OWASP Juice Shop adalah aplikasi *e-commerce* modern berbasis web yang sengaja dirancang dengan berbagai celah keamanan untuk tujuan pembelajaran keamanan perangkat lunak. Aplikasi ini menyimulasikan platform toko online yang menjual aneka ragam jus buah segar dan *merchandise* suvenir komersial.

Aktor utama di dalam sistem ini terbagi menjadi tiga komponen:
- **Pengunjung** (anonim yang menjelajah katalog produk).
- **Pelanggan** (pengguna teregistrasi yang melakukan transaksi pembelian).
- **Administrator** (pengelola konfigurasi backend dan manajemen toko).

Fitur utama meliputi pendaftaran akun, autentikasi login, pencarian barang, pengelolaan keranjang belanja (*basket*), dan proses *checkout*. Data sensitif mencakup kredensial pengguna (email dan hash password), token sesi aktif (*fruit cookies*), data transaksi belanja, serta konfigurasi database internal aplikasi.

---

## B. Aset dan Klasifikasi (`A-01` s.d. `A-10`)

| ID | Aset | Kategori | C | I | A | Nilai Aset |
| :--- | :--- | :--- | :-: | :-: | :-: | :--- |
| **A-01** | Data akun pengguna (Email & Hash Password) | Data | 3 | 3 | 2 | **3 (Tinggi)** |
| **A-02** | Token sesi/pelacakan pengguna (*Fruit Cookies*) | Data | 3 | 2 | 2 | **3 (Tinggi)** |
| **A-03** | File JavaScript sisi klien (*Frontend Source Code*) | Software | 2 | 1 | 2 | **2 (Sedang)** |
| **A-04** | Identifier Keranjang Belanja (*Basket ID*) | Data | 2 | 3 | 2 | **3 (Tinggi)** |
| **A-05** | Data Katalog Produk & Harga (Jus, Artwork, dll.) | Data | 1 | 3 | 3 | **3 (Tinggi)** |
| **A-06** | Modul Otentikasi & Registrasi Aplikasi | Software | 3 | 3 | 3 | **3 (Tinggi)** |
| **A-07** | Container Server Aplikasi (Docker / Node.js runtime) | Infrastruktur | 3 | 3 | 3 | **3 (Tinggi)** |
| **A-08** | Sesi/Kredensial Akun Administrator | Manusia | 3 | 3 | 3 | **3 (Tinggi)** |
| **A-09** | Reputasi Digital Brand OWASP Juice Shop | Reputasi | 1 | 3 | 3 | **3 (Tinggi)** |
| **A-10** | Log Aktivitas Pengguna & Transaksi Belanja | Data | 2 | 2 | 2 | **2 (Sedang)** |

---

## C. Threat (`T-01` s.d. `T-08`)

| ID | Threat | Aktor | Aset Terkait |
| :--- | :--- | :--- | :--- |
| **T-01** | Pengambilalihan akun melalui serangan *Brute Force / Credential Stuffing* | Penyerang Eksternal | `A-01` (Data Akun) |
| **T-02** | Pencurian token sesi aktif untuk membajak akun (*Session Hijacking*) | Penyerang Eksternal | `A-02` (Cookies) |
| **T-03** | Rekayasa balik kode frontend untuk menemukan endpoint API tersembunyi | Penyerang Eksternal | `A-03` (Source Code) |
| **T-04** | Manipulasi parameter URL untuk melihat keranjang belanja user lain | Pelanggan Berniat Jahat | `A-04` (Basket ID) |
| **T-05** | Perubahan harga produk komersial secara ilegal | Penyerang Eksternal | `A-05` (Katalog Produk) |
| **T-06** | Pendaftaran massal akun palsu yang memenuhi ruang penyimpanan basis data | Bot Otomatis | `A-06` (Modul Registrasi) |
| **T-07** | Serangan kebanjiran trafik (*Denial of Service*) yang mematikan toko online | Penyerang Eksternal | `A-07` (Server Container) |
| **T-08** | Kesalahan konfigurasi keamanan atau pembukaan port server yang tidak sengaja | Insider (Staf IT) | `A-07` (Server Container) |

---

## D. Risk Register dan CWE (`R-01` s.d. `R-10`)

| ID | Aset | Threat | Vulnerability | CWE | L | I | Skor | CVSS (bila ada) |
| :--- | :--- | :--- | :--- | :--- | :-: | :-: | :--- | :--- |
| **R-01** | `A-01` | `T-01` | Tidak ada pembatasan percobaan login salah atau fitur CAPTCHA | `CWE-307` | 4 | 4 | **16 (Kritis)** | **7.5 (Tinggi)** |
| **R-02** | `A-01` | `T-01` | Sistem menerima pendaftaran menggunakan kata sandi lemah (e.g., `"12345"`) | `CWE-521` | 5 | 3 | **15 (Kritis)** | **8.2 (Tinggi)** |
| **R-03** | `A-02` | `T-02` | Token sesi disimpan di browser tanpa flag proteksi `HttpOnly` | `CWE-1004` | 4 | 3 | **12 (Tinggi)** | **7.5 (Tinggi)** |
| **R-04** | `A-04` | `T-04` | Struktur identifier keranjang menggunakan penomoran urut yang dapat ditebak | `CWE-639` | 4 | 3 | **12 (Tinggi)** | **8.1 (Tinggi)** |
| **R-05** | `A-03` | `T-03` | File JavaScript klien memuat jalur navigasi (*routing*) internal secara terbuka | `CWE-200` | 4 | 2 | **8 (Sedang)** | **5.3 (Sedang)** |
| **R-06** | `A-07` | `T-08` | Pesan error sistem saat terjadi kegagalan menampilkan info *stack trace* | `CWE-209` | 3 | 2 | **6 (Sedang)** | **5.3 (Sedang)** |
| **R-07** | `A-07` | `T-07` | Ketiadaan konfigurasi header pengaman `Content-Security-Policy` (CSP) | `CWE-693` | 3 | 2 | **6 (Sedang)** | **5.3 (Sedang)** |
| **R-08** | `A-06` | `T-06` | Formulir registrasi tidak divalidasi dengan mekanisme anti-bot otomatis | `CWE-307` | 3 | 2 | **6 (Sedang)** | **6.8 (Sedang)** |
| **R-09** | `A-05` | `T-05` | Informasi diskon produk dan ketersediaan stok dikontrol langsung di sisi klien | `CWE-601` | 2 | 2 | **4 (Sedang)** | **4.3 (Sedang)** |
| **R-10** | `A-02` | `T-02` | Token sesi sensitif juga diduplikasi dan disimpan di dalam *Local Storage* browser | `CWE-922` | 3 | 2 | **6 (Sedang)** | **6.8 (Sedang)** |

---

## E. Skor CVSS v3.1

1. **Temuan `R-02`: Kebijakan Password Lemah (`CWE-521`)**
   - **Vector String:** `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N`
   - **Skor Keparahan Teknis:** **8.2 (Tinggi)**
2. **Temuan `R-01`: Tanpa Pembatasan Percobaan Login (`CWE-307`)**
   - **Vector String:** `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`
   - **Skor Keparahan Teknis:** **7.5 (Tinggi)**

---

## F. Refleksi

Skor CVSS mengukur tingkat keparahan teknis sebuah kerentanan secara objektif dan matematis berdasarkan karakteristik dasarnya, tanpa memedulikan lingkungan operasional spesifik tempat aplikasi tersebut di-*deploy*. Sebaliknya, nilai *Risk* (Risiko) merupakan hasil kalkulasi kontekstual bisnis yang memperhitungkan probabilitas ancaman terjadi (*Likelihood*) dan besarnya kerugian pada aset organisasi (*Impact*). Oleh karena itu, suatu temuan keamanan dengan nilai CVSS yang sangat tinggi atau kritis belum tentu dikategorikan sebagai *Risk* tertinggi apabila celah tersebut hanya berdampak pada aset internal yang tidak kritikal, dilindungi oleh kontrol keamanan berlapis di luar sistem, atau berada dalam jaringan lokal terisolasi yang tidak memiliki akses ke internet luar. Sebaliknya, kerentanan dengan keparahan teknis sedang (CVSS rendah) bisa berubah menjadi risiko kritis jika menyerang komponen inti data finansial yang memengaruhi jalannya operasional bisnis utama perusahaan.
