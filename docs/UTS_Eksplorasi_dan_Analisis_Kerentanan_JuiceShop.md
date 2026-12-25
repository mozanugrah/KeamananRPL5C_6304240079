# UJIAN TENGAH SEMESTER (UTS) — EKSPLORASI PERMUKAAN SERANGAN, ANALISIS KERENTANAN OWASP TOP 10, DAN REMEDIASI DEFENSIF

**Mata Kuliah:** Keamanan Perangkat Lunak  
**Disusun Oleh:** Muhamad Zahran Anugrah (`6304240079`) — Kelas `RPL 5C`  
**Dosen Pengampu:** Muhammad Asep Subandri, M.Kom  
**Laporan PDF:** [`../reports/6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.pdf`](../reports/6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.pdf)  
**Dokumen Word:** [`../reports/6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.docx`](../reports/6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.docx)

---

## 1. Lingkungan Evaluasi & Kepatuhan *Rules of Engagement*

| Komponen Lingkungan | Spesifikasi & Konfigurasi Laboratorium |
| :--- | :--- |
| **Aplikasi Sasaran** | **OWASP Juice Shop v20.5.0** (`bkimminich/juice-shop` pada Docker lokal) |
| **Alamat & Isolasi Host** | Loopback lokal `http://127.0.0.1:3000` / `http://localhost:3000/#/` |
| **Arsitektur Teknologi** | Frontend Angular SPA · Backend Node.js & `Express ^4.22.1` · SQLite (Sequelize ORM) & MarsDB |
| **Instrumen Pemeriksaan** | Browser Developer Tools, **OWASP ZAP v2.17.0** (mode pasif), pemeriksa header HTTP, dan pembaca struktur Base64URL JWT lokal |
| **Kepatuhan RoE** | Isolasi penuh pada `127.0.0.1:3000`, pendekatan observasi pasif & analisis arsitektural defensif, serta penyamaran (*redaction*) seluruh token sesi dan hash kata sandi |

---

## 2. Eksplorasi Antarmuka, *Score Board* & Arsitektur *Trust Boundary*

![Peta Arsitektur Permukaan Serangan dan Trust Boundary](../evidence/uts/11_arsitektur_trust_boundary.png)

| Katalog Utama (`http://localhost:3000/#/`) | Halaman Tersembunyi Score Board (`/#/score-board`) |
| :---: | :---: |
| ![Katalog Utama](../evidence/uts/01_catalog.png) | ![Score Board](../evidence/uts/13_score_board.png) |

| Antarmuka Login (`/#/login`) | Antarmuka Registrasi & Pertanyaan Keamanan (`/#/register`) |
| :---: | :---: |
| ![Halaman Login](../evidence/uts/02_login.png) | ![Halaman Registrasi](../evidence/uts/03_register.png) |

| Antarmuka Customer Feedback (`/#/contact`) | Tahap Pembayaran Checkout (`/#/payment/shop`) |
| :---: | :---: |
| ![Customer Feedback](../evidence/uts/04_contact.png) | ![Payment Checkout](../evidence/uts/07_payment_checkout.png) |

---

## 3. Matriks Ringkasan 7 Vektor Kerentanan Utama (OWASP Top 10 & CVSS v3.1)

![Profil Tingkat Keparahan CVSS v3.1](../evidence/uts/12_matriks_risiko_cvss.png)

| ID | Vektor Kerentanan | Kategori OWASP Top 10 | CWE | Skor CVSS v3.1 | Komponen Terdampak |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **V-01** | SQL Injection pada Autentikasi Login & Pencarian Katalog | A05:2025 / A03:2021 Injection | `CWE-89` | **9.8 (Kritis)** | `POST /rest/user/login`, `GET /rest/products/search?q=` |
| **V-02** | Tanpa Pembatas Brute Force Login, Sandi Lemah & Mass Assignment | A07:2025 Auth Failures & A08 Integrity | `CWE-307`, `CWE-521`, `CWE-915` | **9.8 (Kritis)** | `POST /rest/user/login`, `POST /api/Users/` |
| **V-03** | Broken Access Control: IDOR Keranjang, Rute Admin & Eksposur API/FTP | A01:2025 Broken Access Control | `CWE-639`, `CWE-284`, `CWE-200` | **8.1 (Tinggi)** | `GET /rest/basket/:id`, `/api-docs/`, `/ftp` |
| **V-04** | Kegagalan Kriptografi: Hash MD5 & Atribut Sensitif di Payload JWT | A04:2025 Cryptographic Failures | `CWE-327`, `CWE-312` | **7.5 (Tinggi)** | Payload JWT `POST /rest/user/login` & `localStorage` |
| **V-05** | Security Misconfiguration: Tanpa Header CSP, CORS Wildcard & Tanpa SRI | A02:2025 Security Misconfiguration | `CWE-16`, `CWE-614`, `CWE-829` | **6.5 (Sedang)** | Header HTTP global `http://127.0.0.1:3000` & tag HTML |
| **V-06** | DOM-Based Cross-Site Scripting (XSS) pada Fitur Pencarian Produk | A05:2025 / A03:2021 Injection (XSS) | `CWE-79` | **6.1 (Sedang)** | Rute klien Angular `/#/search?q=` & sink DOM |
| **V-07** | Penanganan Eksepsi Buruk: Kebocoran Verbose Stack Trace Express 500 | A10:2025 Exceptional Conditions | `CWE-209` | **5.3 (Sedang)** | Middleware error Express pada rute tak terdaftar |

### Bukti Observasi Teknis Utama

| V-03: Swagger UI `NextGen B2B API 2.0.0` Terbuka (`/api-docs/`) | V-07: Verbose Stack Trace `Express ^4.22.1` (`HTTP 500`) |
| :---: | :---: |
| ![Swagger API Docs](../evidence/uts/06_swagger_api_docs.png) | ![Verbose Stack Trace](../evidence/uts/08_http500_stacktrace.png) |

| V-05: Pemeriksaan Pasif HTTP Response Headers | V-04: Decode Pasif Payload JWT Akun Uji Sendiri (Diredaksi) |
| :---: | :---: |
| ![HTTP Response Headers](../evidence/uts/09_http_headers_check.png) | ![Decoded JWT MD5](../evidence/uts/10_decoded_jwt_md5.png) |

---

## 4. Ringkasan Remediasi Defensif (*Secure Coding* TypeScript / Express)

1. **Pencegahan SQL Injection (`V-01`):** Mengganti seluruh interpolasi string SQL mentah pada `sequelize.query()` dengan *named bind parameters* (`replacements: { kw: ... }`) serta memisahkan verifikasi kata sandi menggunakan `bcrypt.compare()` / `argon2`.
2. **Penguatan Autentikasi, Skema DTO & Sesi JWT (`V-02`, `V-04`):** Memasang `express-rate-limit` pada endpoint login, menerapkan skema validasi daftar putih ketat (`zod.object(...).strict()`) untuk menolak atribut internal `role` (*anti-Mass Assignment*), menghapus atribut sensitif dari payload JWT, menambahkan klaim `exp`, dan menyimpan sesi pada cookie `HttpOnly; Secure; SameSite=Strict`.
3. **Otorisasi Kepemilikan Objek & Pembatasan Rute Internal (`V-03`):** Memverifikasi `basket.UserId === req.auth.userId` di sisi server pada setiap operasi keranjang/alamat (mencegah IDOR `CWE-639`) serta membatasi akses `/api-docs` dan dokumen internal di lingkungan produksi.
4. **Header Proteksi Peramban, Sanitasi DOM & Penanganan Eksepsi (`V-05`, `V-06`, `V-07`):** Menghapus pemanggilan `bypassSecurityTrustHtml()` pada komponen pencarian Angular, mengaktifkan `helmet()` Content-Security-Policy serta pembatasan origin CORS eksplisit, dan menerapkan *centralized fail-closed error handler* yang tidak membocorkan *stack trace* ke pengguna.
