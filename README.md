# Portofolio Praktikum Keamanan Perangkat Lunak — RPL 5C

Repositori portofolio semester untuk mata kuliah **Keamanan Perangkat Lunak**, Program Studi **D4 Rekayasa Perangkat Lunak**, Jurusan Teknik Informatika, **Politeknik Negeri Bengkalis** (Tahun Akademik 2026/2027).

---

## Identitas Kelompok & Informasi Mata Kuliah

| Atribut | Keterangan |
| :--- | :--- |
| **Mata Kuliah** | Keamanan Perangkat Lunak |
| **Dosen Pengampu** | Muhammad Asep Subandri, M.Kom |
| **Kelas** | RPL 5C |
| **Mahasiswa 1 (Ketua)** | **Muhamad Zahran Anugrah** — NIM `6304240079` |
| **Mahasiswa 2 (Anggota)** | **Muthohhirin Hakimi** — NIM `6304240061` |
| **Aplikasi Latihan Sasaran** | **OWASP Juice Shop v20.5.0** (`bkimminich/juice-shop` pada Docker lokal `http://127.0.0.1:3000` / `http://localhost:3000`) |
| **Perangkat Pengamatan** | Browser DevTools & **OWASP Zed Attack Proxy (ZAP) v2.17.0** |

---

## Ringkasan Tata Tertib Laboratorium (*Rules of Engagement*)

1. **Batas Sasaran Uji**: Seluruh kegiatan pengamatan dan pengujian keamanan **hanya** dilakukan terhadap instans **OWASP Juice Shop** yang berjalan secara lokal pada mesin sendiri (`127.0.0.1:3000` / `localhost:3000`).
2. **Larangan Pengujian Sistem Luar**: **Dilarang keras** mengarahkan alat pemindai atau melakukan percobaan eksploitasi terhadap Sistem Informasi Akademik kampus, portal jurnal kampus, maupun situs publik/pihak ketiga tanpa izin resmi tertulis.
3. **Kepatuhan Fase Pengamatan Pasif**: Pada Pertemuan 1 hingga Pertemuan 4, aktivitas dibatasi murni pada **pengamatan pasif** dan pemodelan arsitektur (tanpa pengiriman *payload* injeksi/XSS, tanpa pengubahan parameter ID pengguna lain, dan tanpa *active scan*).
4. **Keamanan Data & Etika Dokumentasi**: Seluruh skenario menggunakan akun dan data uji buatan (bukan data pribadi nyata), merahasiakan kredensial/token sesi mentah sebelum diunggah ke repositori, serta mencatat bukti (*evidence*) secara jujur dan dapat diverifikasi.

---

## Struktur Direktori Repositori

```text
KeamananRPL5C_6304240079/
├── README.md                                              # Identitas, tata tertib lab, indeks laporan & galeri bukti
├── docs/                                                  # Dokumentasi Markdown terstruktur & skrip bantu pasif
│   ├── Bab_2_Asset_dan_Risk_Register.md                   # Bab 2: Klasifikasi Aset (A-01..A-10), Threat, Risk (R-01..R-10) & CVSS
│   ├── Bab_3_Attack_Surface_dan_Threat_Modeling.md        # Bab 3: Attack Surface Map, DFD Level 1 & STRIDE Threat Model
│   ├── Bab_4_OWASP_Top10_2025_Vulnerability_Checklist.md  # Bab 4: OWASP Top 10:2025, Pemetaan CWE & Checklist (R-11..R-23)
│   ├── UTS_Eksplorasi_dan_Analisis_Kerentanan_JuiceShop.md # UTS: Eksplorasi Attack Surface, Analisis 7 Vektor OWASP Top 10 & Remediasi
│   └── scripts/
│       └── decode_jwt.py                                  # Skrip pembaca pasif header & payload JWT akun uji sendiri (Langkah 3c)
├── evidence/                                              # Bukti tangkapan layar (screenshots) per pertemuan
│   ├── p1/                                                # Bukti Pertemuan 1 (Docker, container Up, localhost:3000, DevTools)
│   ├── p3/                                                # Bukti Pertemuan 3 (Katalog, alur checkout, diagram DFD Level 1)
│   ├── p4/                                                # Bukti Pertemuan 4 (Stack trace A10/A03, Header A02, JWT A04, SRI A08)
│   └── uts/                                               # Bukti UTS (Antarmuka, Score Board, Swagger /api-docs, Arsitektur & CVSS)
└── reports/                                               # Berkas PDF & DOCX laporan siap kumpul tiap pertemuan
    ├── P1_RPL5C_6304240079_6304240061.pdf
    ├── 6304240079_Muhamad_Zahran_A_Bab2.pdf
    ├── 6304240079_Muhamad_Zahran_A_Bab3.pdf
    ├── Jobsheet3_LembarKerja_6304240079.pdf
    ├── 6304240079_Muhamad_Zahran_A_Bab4.pdf
    ├── Jobsheet4_LembarKerja_6304240079.pdf
    ├── 6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.pdf
    └── 6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.docx
```

---

## Indeks Laporan & Dokumentasi Praktikum

| Pertemuan | Topik Praktikum | Dokumentasi Markdown (`docs/`) | Laporan PDF (`reports/`) | Bukti (`evidence/`) |
| :---: | :--- | :--- | :--- | :--- |
| **P1** | Pengantar Konsep CIA & Penyiapan Lab Docker Juice Shop | Ringkasan pada `README.md` | [P1_RPL5C_6304240079_6304240061.pdf](reports/P1_RPL5C_6304240079_6304240061.pdf) | [`evidence/p1/`](evidence/p1/) |
| **P2** | Identifikasi Aset, Threat, Risk Register, CWE & Skor CVSS v3.1 | [Bab 2 — Asset & Risk Register](docs/Bab_2_Asset_dan_Risk_Register.md) | [6304240079_Muhamad_Zahran_A_Bab2.pdf](reports/6304240079_Muhamad_Zahran_A_Bab2.pdf) | — |
| **P3** | Secure SDLC, Attack Surface Map, DFD Level 1 & STRIDE Threat Modeling | [Bab 3 — Attack Surface & Threat Model](docs/Bab_3_Attack_Surface_dan_Threat_Modeling.md) | [6304240079_Muhamad_Zahran_A_Bab3.pdf](reports/6304240079_Muhamad_Zahran_A_Bab3.pdf)<br>[Jobsheet3_LembarKerja_6304240079.pdf](reports/Jobsheet3_LembarKerja_6304240079.pdf) | [`evidence/p3/`](evidence/p3/) |
| **P4** | OWASP Top 10:2025, Pemetaan CWE & Vulnerability Checklist (`R-11`–`R-23`) | [Bab 4 — OWASP Top 10:2025 Checklist](docs/Bab_4_OWASP_Top10_2025_Vulnerability_Checklist.md) | [6304240079_Muhamad_Zahran_A_Bab4.pdf](reports/6304240079_Muhamad_Zahran_A_Bab4.pdf)<br>[Jobsheet4_LembarKerja_6304240079.pdf](reports/Jobsheet4_LembarKerja_6304240079.pdf) | [`evidence/p4/`](evidence/p4/) |
| **UTS** | Eksplorasi Permukaan Serangan, Analisis 7 Vektor OWASP Top 10 & Remediasi Defensif | [UTS — Eksplorasi & Analisis Kerentanan](docs/UTS_Eksplorasi_dan_Analisis_Kerentanan_JuiceShop.md) | [6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.pdf](reports/6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.pdf)<br>[6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.docx](reports/6304240079_Muhamad_Zahran_Anugrah_Laporan_UTS_KPL.docx) | [`evidence/uts/`](evidence/uts/) |

---

## Galeri Bukti Pengamatan (*Screenshots Evidence*)

### 1. Pertemuan 1 — Penyiapan Lingkungan Docker & Inspeksi Jaringan Awal (`evidence/p1/`)

| `docker version` (Client & Server) | `docker ps` Berstatus Up di Port 3000 |
| :---: | :---: |
| ![Docker Version](evidence/p1/01_docker_version.png) | ![Docker PS](evidence/p1/02_docker_ps_up.png) |

| Laman Depan OWASP Juice Shop (`localhost:3000`) | Catatan Terminal Container Juice Shop |
| :---: | :---: |
| ![Laman Depan Juice Shop](evidence/p1/03_laman_depan_juiceshop_localhost.jpg) | ![Log Terminal Docker Run](evidence/p1/04_catatan_terminal_docker_run.png) |

| DevTools Network Headers (`GET /`) | DevTools Cookies (`token`, `language`, dll.) |
| :---: | :---: |
| ![DevTools Headers](evidence/p1/05_devtools_network_headers.png) | ![DevTools Cookies](evidence/p1/07_devtools_network_cookies.png) |

---

### 2. Pertemuan 3 (Jobsheet 3 / Bab 3) — Attack Surface & DFD Level 1 (`evidence/p3/`)

![DFD Level 1 dan Trust Boundary](evidence/p3/03_dfd_level1_trust_boundary.png)

| Katalog Awal `http://localhost:3000/#/` | Alur Checkout & Opsi Pembayaran (`/#/payment/shop`) |
| :---: | :---: |
| ![Katalog Awal](evidence/p3/01_katalog_awal_localhost3000.png) | ![Tahap Pembayaran Checkout](evidence/p3/02_alur_checkout_payment_options.png) |

---

### 3. Pertemuan 4 (Jobsheet 4 / Bab 4) — Pengamatan Pasif OWASP Top 10:2025 (`evidence/p4/`)

| A10 & A03: HTTP 500 Verbose Stack Trace (`Express ^4.22.1`) | A02: Pemeriksaan Response Header (`curl -sI`) |
| :---: | :---: |
| ![HTTP 500 Stack Trace](evidence/p4/01_a10_a03_http500_stacktrace_express.png) | ![Response Headers Check](evidence/p4/02_a02_http_response_headers_check.png) |

| A04: Decode JWT Akun Uji Sendiri (Hash MD5 32-Hex) | A08: Inspeksi Tag Resource HTML & Subresource Integrity |
| :---: | :---: |
| ![Decoded JWT Payload](evidence/p4/03_a04_decoded_jwt_payload_md5.png) | ![HTML Script Link SRI Check](evidence/p4/04_a08_html_script_link_sri_check.png) |

---

### 4. Ujian Tengah Semester (UTS) — Eksplorasi Permukaan Serangan, Analisis OWASP Top 10 & Remediasi (`evidence/uts/`)

![Peta Arsitektur Permukaan Serangan dan Trust Boundary](evidence/uts/11_arsitektur_trust_boundary.png)

![Profil Tingkat Keparahan Skor CVSS v3.1](evidence/uts/12_matriks_risiko_cvss.png)

| Halaman Tersembunyi Score Board (`/#/score-board`) | Dokumentasi Swagger UI `NextGen B2B API 2.0.0` (`/api-docs/`) |
| :---: | :---: |
| ![Score Board Juice Shop](evidence/uts/13_score_board.png) | ![Swagger UI API Docs](evidence/uts/06_swagger_api_docs.png) |

| Antarmuka Login (`/#/login`) | Antarmuka Registrasi & Pertanyaan Keamanan (`/#/register`) |
| :---: | :---: |
| ![Antarmuka Login](evidence/uts/02_login.png) | ![Antarmuka Registrasi](evidence/uts/03_register.png) |
