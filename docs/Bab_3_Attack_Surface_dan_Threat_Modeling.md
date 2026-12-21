# BAB III — SECURE SDLC, ATTACK SURFACE, DAN THREAT MODELING

**Mata Kuliah:** Keamanan Perangkat Lunak (Jobsheet 3)  
**Disusun Oleh:** Muhamad Zahran A (`6304240079`)  
**Dosen Pengampu:** Muhammad Asep Subandri, M.Kom  
**Laporan PDF:** [`../reports/6304240079_Muhamad_Zahran_A_Bab3.pdf`](../reports/6304240079_Muhamad_Zahran_A_Bab3.pdf)

---

## 1. Cakupan Sistem

Analisis arsitektur keamanan pada praktikum Bab 3 ini berfokus pada alur autentikasi pengguna (pendaftaran akun baru, pemilihan pertanyaan keamanan, dan login sesi) hingga rangkaian transaksi pemesanan atau *checkout* (pencarian katalog, penambahan produk ke keranjang belanja, pemeriksaan isi keranjang, pengisian dan pemilihan alamat pengiriman, pemilihan metode ekspedisi kurir, serta penyiapan pembayaran kartu/dompet digital dan kupon) pada aplikasi OWASP Juice Shop (`http://localhost:3000`). Aktor yang terlibat dalam cakupan ini meliputi Pengunjung anonim yang mengakses antarmuka publik sebelum terautentikasi serta Pelanggan teregistrasi (diuji menggunakan akun data uji `uji.js3@praktikum.local` dengan `UserId: 26` dan peran `customer`) yang berinteraksi melalui browser klien terhadap server aplikasi. Seluruh alur tersebut memproses data kredensial login beserta jawaban pemulihan akun yang merujuk pada aset **A-01** (Data Akun Pengguna: Email & Hash Password) melalui **A-06** (Modul Otentikasi & Registrasi Aplikasi), token sesi JWT dan penanda identitas aktif pada browser yaitu **A-02** (Token Sesi / *Fruit Cookies*), kode antarmuka Angular pada browser yakni **A-03** (File JavaScript Sisi Klien), pengenal keranjang belanja pengguna (`bid: 6`) yakni **A-04** (Identifier Keranjang Belanja / *Basket ID*), informasi harga dan stok barang yakni **A-05** (Data Katalog Produk & Harga), pemrosesan API di dalam **A-07** (Container Server Aplikasi Docker / Node.js runtime), serta data alamat, ekspedisi, pembayaran, dan jejak pesanan pada **A-10** (Log Aktivitas Pengguna & Transaksi Belanja), yang apabila disalahgunakan dapat mengancam **A-08** (Sesi/Kredensial Akun Administrator) dan merusak **A-09** (Reputasi Digital Brand OWASP Juice Shop).

---

## 2. Attack Surface Map (Lampiran A)

| ID | Entry point (URL / form) | Metode | Data masuk | Perlu login | Catatan / bukti |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AS-01** | `/api/Users/` (Form `/#/register`) | `POST` | JSON body: `email`, `password`, `passwordRepeat`, `securityQuestion` | Tidak | Teramati `201 Created` saat registrasi akun uji `uji.js3@praktikum.local` (respons mengembalikan `id: 26`, `role: "customer"`). |
| **AS-02** | `/api/SecurityAnswers/` (Form `/#/register`) | `POST` | JSON body: `UserId`, `SecurityQuestionId`, `answer` | Tidak | Teramati `201 Created` menyimpan jawaban pertanyaan keamanan (`UserId: 26`, `SecurityQuestionId: 1`) langsung setelah registrasi tanpa token. |
| **AS-03** | `/rest/user/login` (Form `/#/login`) | `POST` | JSON body & field form: `email`, `password` | Tidak | Teramati `200 OK`; respons mengembalikan objek `authentication` berisi JWT `token`, `bid: 6`, dan `umail`. |
| **AS-04** | `/rest/user/whoami?fields=email` | `GET` | Query param `fields` pada URL & header token sesi (bila ada) | Tidak (opsional token) | Teramati `200 OK`; mengembalikan `{"user":{}}` saat anonim dan `{"user":{"id":26,"email":"uji.js3@praktikum.local"}}` setelah login. |
| **AS-05** | `/rest/products/search?q=` & rute `/#/search?q=Apple` | `GET` | Query param `q` pada URL & kotak input pencarian produk di bilah atas | Tidak | Teramati `200 OK` memuat seluruh katalog (46 produk); input kata kunci `Apple` memicu pemfilteran pada rute klien `/#/search?q=Apple`. |
| **AS-06** | `/rest/admin/application-configuration` | `GET` | Request HTTP tanpa parameter ke endpoint konfigurasi aplikasi | Tidak | Teramati `200 OK` diakses terbuka tanpa autentikasi ketika halaman `/#/login` dan `/#/payment/shop` dimuat. |
| **AS-07** | `/api/BasketItems/` (Tombol *Add to Basket*) | `POST` | JSON body: `ProductId`, `BasketId`, `quantity` | Ya (Bearer JWT) | Teramati `200 OK` saat menambahkan *Apple Juice (1000ml)* (`ProductId: 1`, `BasketId: "6"`, `quantity: 1`; menghasilkan item `id: 9`). |
| **AS-08** | `/rest/basket/6` (Halaman `/#/basket`) | `GET` | Path parameter `<id>` keranjang (`6`) pada URL | Ya (Bearer JWT) | Teramati `200 OK` memuat detail keranjang `id: 6` milik `UserId: 26` beserta array `Products` dan `coupon`; memakai ID numerik urut. |
| **AS-09** | `/api/Products/1?d=...` | `GET` | Path parameter `<id>` produk (`1`) & query timestamp `d` | Tidak / Sesi aktif | Teramati `200 OK` (`?d=Mon%20Dec%2021%202026`) mengambil metadata produk setelah item dimasukkan ke keranjang. |
| **AS-10** | `/api/Addresss/` (Form `/#/address/create`) | `POST` | JSON body: `country`, `fullName`, `mobileNum`, `zipCode`, `streetAddress`, `city`, `state` | Ya (Bearer JWT) | Teramati `201 Created` menyimpan data alamat pengiriman uji (`id: 7`, `UserId: 26`, kota `Bengkalis`, kode pos `28711`). |
| **AS-11** | `/api/Addresss/7` (Rute `/#/delivery-method`) | `GET` | Path parameter `<id>` alamat (`7`) pada URL | Ya (Bearer JWT) | Teramati `200 OK` mengambil rincian alamat pengiriman terpilih (`id: 7`); menggunakan penomoran ID urut pada path URL. |
| **AS-12** | `/api/Deliverys` & `/api/Deliverys/3` (Form `/#/delivery-method`) | `GET` | Path parameter `<id>` kurir (`3`) & pilihan radio metode pengiriman | Ya (Bearer JWT) | Teramati `200 OK` memuat opsi tarif kurir (*One Day* `0.99¤`, *Fast* `0.50¤`, *Standard* `0.00¤`) serta detail kurir `id: 3`. |
| **AS-13** | `/api/Cards` & Form *Add new card* (`/#/payment/shop`) | `GET` / `POST` | Header token (`GET /api/Cards`); field form `Name`, `Card Number` (16 digit), `Expiry Month/Year` | Ya (Bearer JWT) | Teramati `GET /api/Cards` (`200 OK`, `data: []`) dan panel form input kartu debit/kredit pada halaman `/#/payment/shop`. |
| **AS-14** | `/rest/wallet/balance` & Form *Checkout / Coupon* (`/#/payment/shop` → `/rest/basket/<id>/checkout`) | `GET` / `POST` | Header token, input kode kupon diskon, opsi bayar *wallet*, & path `<id>` keranjang saat penyelesaian pesanan | Ya (Bearer JWT) | Teramati `GET /rest/wallet/balance` (`200 OK`, `data: 0`), akordeon input kupon diskon, tombol bayar *Wallet*, dan tombol konfirmasi pesanan. |

### Bukti Tangkapan Layar Pengamatan (`evidence/p3/`)

| Katalog Awal `http://localhost:3000/#/` | Alur Checkout & Opsi Pembayaran (`/#/payment/shop`) |
| :---: | :---: |
| ![Katalog Awal](../evidence/p3/01_katalog_awal_localhost3000.png) | ![Tahap Pembayaran Checkout](../evidence/p3/02_alur_checkout_payment_options.png) |

---

## 3. Data Flow Diagram (DFD) Level 1 dan Elemen DFD (Lampiran B)

![Diagram DFD Level 1 dan Trust Boundary](../evidence/p3/03_dfd_level1_trust_boundary.png)

### Kode Sumber Mermaid DFD Level 1

```mermaid
flowchart LR
  subgraph TB_CLIENT["Zona Tidak Tepercaya - Browser Klien"]
    E1["E1: Pengunjung / Pelanggan (Browser)"]
    D1[("D1: Penyimpanan Sesi Klien - Cookies & LocalStorage")]
    E1 <-->|"F3: Simpan & baca JWT token / bid"| D1
  end

  subgraph TB_SERVER["Trust Boundary 1: Zona Server Aplikasi - Node.js / Express"]
    P1(("P1: Registrasi & Autentikasi Login"))
    P2(("P2: Katalog & Pencarian Produk"))
    P3(("P3: Manajemen Keranjang Belanja"))
    P4(("P4: Checkout, Alamat, Kurir & Pembayaran"))

    subgraph TB_DB["Trust Boundary 2: Zona Penyimpanan Basis Data - SQLite"]
      D2[("D2: Data Akun & Jawaban Keamanan")]
      D3[("D3: Data Katalog Produk & Stok")]
      D4[("D4: Data Keranjang & Item Belanja")]
      D5[("D5: Data Alamat, Kurir, Kartu, Wallet & Pesanan")]
    end
  end

  E1 -->|"F1 [Lintas TB1]: Kredensial login & data registrasi"| P1
  P1 -->|"F2 [Lintas TB1]: JWT token, BasketId (bid), profil user"| E1
  P1 <-->|"F4 [Lintas TB2]: Query & simpan akun / hash sandi"| D2

  E1 -->|"F5 [Lintas TB1]: Query pencarian produk (?q=) & konfigurasi"| P2
  P2 -->|"F6 [Lintas TB1]: Daftar produk, harga & metadata"| E1
  P2 -->|"F7 [Lintas TB2]: Baca katalog produk & kuantitas"| D3

  E1 -->|"F8 [Lintas TB1]: Tambah/baca item keranjang (BasketId, qty) + JWT"| P3
  P3 -->|"F9 [Lintas TB1]: Rincian isi keranjang & subtotal"| E1
  P3 <-->|"F10 [Lintas TB2]: Baca & perbarui tabel keranjang"| D4

  E1 -->|"F11 [Lintas TB1]: Input alamat, kurir, kartu/kupon & checkout + JWT"| P4
  P4 -->|"F12 [Lintas TB1]: Opsi kurir, saldo wallet & konfirmasi pesanan"| E1
  P4 <-->|"F13 [Lintas TB2]: Simpan alamat, metode bayar & log transaksi"| D5
```

### Lampiran B. Tabel Elemen DFD

| ID | Tipe | Nama elemen | Trust zone |
| :--- | :--- | :--- | :--- |
| **E1** | External entity | Pengunjung / Pelanggan (Browser Klien Angular) | Tidak tepercaya (Sisi Klien) |
| **P1** | Process | Layanan Registrasi, Jawaban Keamanan & Autentikasi Login (`/api/Users`, `/api/SecurityAnswers`, `/rest/user/login`, `/rest/user/whoami`) | Zona Server Aplikasi |
| **P2** | Process | Layanan Katalog, Pencarian Produk & Konfigurasi (`/rest/products/search`, `/api/Products`, `/rest/admin/application-configuration`) | Zona Server Aplikasi |
| **P3** | Process | Layanan Manajemen Keranjang Belanja (`/api/BasketItems`, `/rest/basket/<id>`) | Zona Server Aplikasi |
| **P4** | Process | Layanan Checkout, Alamat, Pengiriman & Pembayaran (`/api/Addresss`, `/api/Deliverys`, `/api/Cards`, `/rest/wallet/balance`, Checkout) | Zona Server Aplikasi |
| **D1** | Data store | Penyimpanan Sesi Klien (Browser *Cookies* & *LocalStorage*) | Tidak tepercaya (Sisi Klien) |
| **D2** | Data store | Tabel Akun Pengguna & Jawaban Keamanan (`Users`, `SecurityAnswers` — SQLite) | Zona Penyimpanan Basis Data |
| **D3** | Data store | Tabel Katalog Produk & Ketersediaan Stok (`Products`, `Quantities` — SQLite) | Zona Penyimpanan Basis Data |
| **D4** | Data store | Tabel Keranjang & Item Belanja (`Baskets`, `BasketItems` — SQLite) | Zona Penyimpanan Basis Data |
| **D5** | Data store | Tabel Alamat, Ekspedisi, Kartu, Wallet & Log Pesanan (`Addresses`, `Deliveries`, `Cards`, `Wallets`, `Orders` — SQLite) | Zona Penyimpanan Basis Data |
| **F1** | Data flow | Pengiriman data registrasi, jawaban keamanan & kredensial login (`E1 → P1`) — **[Lintas Trust Boundary 1]** | Tidak tepercaya → Server |
| **F2** | Data flow | Pengiriman respons JWT `token`, `bid`, dan identitas `umail` (`P1 → E1`) — **[Lintas Trust Boundary 1]** | Server → Tidak tepercaya |
| **F3** | Data flow | Pembacaan dan penulisan token sesi JWT serta `bid` di browser (`E1 ↔ D1`) | Tidak tepercaya (Internal Klien) |
| **F4** | Data flow | Verifikasi kredensial serta penyimpanan akun dan hash password (`P1 ↔ D2`) — **[Lintas Trust Boundary 2]** | Server ↔ Basis Data |
| **F5** | Data flow | Permintaan katalog produk, query pencarian `?q=`, dan konfigurasi UI (`E1 → P2`) — **[Lintas Trust Boundary 1]** | Tidak tepercaya → Server |
| **F6** | Data flow | Pengiriman daftar katalog produk, harga, stok, dan konfigurasi (`P2 → E1`) — **[Lintas Trust Boundary 1]** | Server → Tidak tepercaya |
| **F7** | Data flow | Pembacaan rekaman katalog produk dan kuantitas stok (`P2 → D3`) — **[Lintas Trust Boundary 2]** | Server → Basis Data |
| **F8** | Data flow | Permintaan tambah/ambil item keranjang (`BasketId`, `ProductId`, `quantity`) beserta Bearer JWT (`E1 → P3`) — **[Lintas Trust Boundary 1]** | Tidak tepercaya → Server |
| **F9** | Data flow | Pengiriman detail isi keranjang belanja dan total harga sementara (`P3 → E1`) — **[Lintas Trust Boundary 1]** | Server → Tidak tepercaya |
| **F10** | Data flow | Pembacaan dan pembaruan item keranjang belanja pelanggan (`P3 ↔ D4`) — **[Lintas Trust Boundary 2]** | Server ↔ Basis Data |
| **F11** | Data flow | Pengiriman form alamat, ID kurir, data kartu/kupon/wallet & perintah checkout beserta Bearer JWT (`E1 → P4`) — **[Lintas Trust Boundary 1]** | Tidak tepercaya → Server |
| **F12** | Data flow | Pengiriman daftar alamat, tarif kurir, saldo wallet & ringkasan/resi pesanan (`P4 → E1`) — **[Lintas Trust Boundary 1]** | Server → Tidak tepercaya |
| **F13** | Data flow | Penyimpanan alamat, metode bayar, pemotongan saldo & pencatatan log pesanan (`P4 ↔ D5`) — **[Lintas Trust Boundary 2]** | Server ↔ Basis Data |

---

## 4. Threat Model STRIDE dan Penilaian Risiko (Lampiran C)

| ID | Elemen | STRIDE | Threat | Aset / R-xx | L | I | Skor | Respons dan mitigasi |
| :--- | :--- | :---: | :--- | :--- | :-: | :-: | :--- | :--- |
| **TM-01** | `P1` (`F1`) | **S** | Penyerang eksternal mengirim percobaan login massal (*brute force* / *credential stuffing*) ke proses autentikasi `P1` (`POST /rest/user/login`) untuk mengambil alih akun pelanggan atau admin karena tidak ada pembatasan percobaan gagal. | `A-01`, `A-08` / `R-01` | 4 | 4 | **16 (Kritis)** | **Mitigate**: Terapkan *rate limiting* per IP/akun, *account lockout* bertahap (*exponential backoff*), serta *Multi-Factor Authentication* (MFA). |
| **TM-02** | `P1` (`F1`) | **S** | Penyerang eksternal menebak kata sandi akun pengguna sah dan menyamar sebagai korban pada proses `P1` karena endpoint registrasi (`POST /api/Users/`) mengizinkan pembuatan sandi lemah dan jawaban keamanan mudah ditebak. | `A-01`, `A-06` / `R-02` | 5 | 3 | **15 (Kritis)** | **Mitigate**: Wajibkan standar kompleksitas sandi kuat (min. 12 karakter, blokir daftar sandi umum bocor sesuai NIST SP 800-63B) dan ganti pemulihan pertanyaan statis dengan token reset sekali pakai. |
| **TM-03** | `P3` (`F8`) | **T** | Pelanggan berniat jahat memodifikasi atribut `BasketId`, `ProductId`, atau kuantitas pada body request ke proses keranjang `P3` (`POST /api/BasketItems/`) untuk memanipulasi isi keranjang milik pengguna lain atau perhitungan belanja. | `A-04`, `A-05` / `R-04`, `R-09` | 3 | 4 | **12 (Tinggi)** | **Mitigate**: Abaikan nilai `BasketId` dari input klien (ikat keranjang langsung dari klaim `userId` di sesi server) dan validasi ulang harga serta stok di sisi server. |
| **TM-04** | `P3` | **E** | Pelanggan terautentikasi melakukan eskalasi hak akses horizontal (IDOR / *Broken Object Level Authorization*) pada proses `P3` dengan mengubah ID numerik urut pada `GET /rest/basket/6` untuk membuka keranjang pelanggan lain. | `A-04` / `R-04` | 4 | 3 | **12 (Tinggi)** | **Mitigate**: Terapkan pemeriksaan kepemilikan objek (`basket.UserId === session.userId`) pada *middleware* otorisasi dan ganti ID integer urut menjadi UUIDv4 acak. |
| **TM-05** | `D1` | **I** | Skrip berbahaya di browser membaca token JWT aktif dari penyimpanan sesi klien `D1` (*Cookies* tanpa flag `HttpOnly` dan duplikasi pada *LocalStorage*) untuk membajak sesi pelanggan tanpa perlu kata sandi. | `A-02` / `R-03`, `R-10` | 4 | 3 | **12 (Tinggi)** | **Mitigate**: Hentikan penyimpanan token di *LocalStorage*, simpan sesi hanya pada *cookie* dengan flag `HttpOnly`, `Secure`, `SameSite=Strict`, dan pasang header `Content-Security-Policy` (`R-07`). |
| **TM-06** | `P4` (`P1`) | **E** | Pelanggan biasa memanipulasi field `role` saat pendaftaran pada `P1` (*mass assignment*) atau mengakses detail alamat pengguna lain melalui ID urut `GET /api/Addresss/7` pada proses `P4` melampaui otorisasinya. | `A-06`, `A-08` / `R-04` | 3 | 4 | **12 (Tinggi)** | **Mitigate**: Terapkan *schema allowlist* ketat pada DTO input (tolak atribut `role`/`UserId` dari klien) dan periksa kepemilikan `UserId` pada seluruh objek alamat serta kartu di `P4`. |
| **TM-07** | `F1`, `F2` | **I** | Penyerang di jalur jaringan menyadap aliran data lintas *trust boundary* `F1` dan `F2` yang berjalan di atas HTTP tanpa enkripsi TLS untuk mencuri kredensial `email`/`password` serta token JWT dalam teks jelas (*plaintext*). | `A-01`, `A-02` / `R-03` | 2 | 5 | **10 (Tinggi)** | **Mitigate**: Wajibkan enkripsi TLS 1.2/1.3 (HTTPS) untuk seluruh lalu lintas klien-server, blokir port HTTP terbuka, dan aktifkan header HSTS. |
| **TM-08** | `P4` (`F11`) | **T** | Pelanggan berniat jahat memanipulasi parameter `DeliveryId`, kode kupon diskon, atau nominal pembayaran pada aliran checkout `F11` menuju proses `P4` agar membayar pesanan lebih rendah dari tarif resmi. | `A-05`, `A-09` / `R-09` | 3 | 3 | **9 (Sedang)** | **Mitigate**: Hitung total tagihan, validasi masa berlaku kupon, tarif kurir (`Deliverys`), dan kecukupan saldo `Wallet` secara atomik di server sebelum pesanan diterbitkan. |
| **TM-09** | `E1` / `P4` | **R** | Pelanggan (`E1`) menyangkal telah menyetujui transaksi pesanan atau perubahan alamat pengiriman pada proses checkout `P4` karena sistem tidak menyimpan *audit log* transaksi yang kedap ubah (*tamper-evident*). | `A-10`, `A-09` / — | 3 | 3 | **9 (Sedang)** | **Mitigate**: Rekam *append-only audit trail* untuk setiap aksi login (`P1`) dan pembayaran (`P4`) yang mencatat `UserId`, *timestamp* UTC, IP sumber, `orderId`, dan *hash* integritas log. |
| **TM-10** | `P2` | **I** | Penyerang eksternal mengakses endpoint terbuka `GET /rest/admin/application-configuration` pada `P2` dan menelaah bundel JavaScript klien untuk membongkar rute internal, parameter fitur, serta struktur konfigurasi toko tanpa login. | `A-03`, `A-07` / `R-05` | 4 | 2 | **8 (Sedang)** | **Mitigate**: Pisahkan konfigurasi internal server dari *endpoint* publik, batasi respons hanya pada atribut tampilan esensial, dan proteksi *endpoint* administrasi dengan RBAC. |
| **TM-11** | `P1` | **D** | Bot otomatis membanjiri proses registrasi `P1` (`POST /api/Users/` dan `POST /api/SecurityAnswers/`) dengan pembuatan ribuan akun palsu beruntun hingga membebani basis data `D2` dan menghambat pengguna sah. | `A-06`, `A-07` / `R-08` | 3 | 2 | **6 (Sedang)** | **Mitigate**: Pasang *rate limiting* per subnet IP pada endpoint registrasi, terapkan verifikasi email sebelum akun aktif, dan batasi ukuran payload JSON di *reverse proxy*. |
| **TM-12** | `P2` | **I** | Penyerang mengirimkan parameter tidak terduga pada query pencarian atau detail produk di proses `P2` (`/rest/products/search?q=`, `/api/Products/<id>`) untuk memicu pesan kegagalan yang membocorkan *stack trace* backend. | `A-07` / `R-06` | 3 | 2 | **6 (Sedang)** | **Mitigate**: Nonaktifkan pengiriman *stack trace* ke klien pada mode produksi, terapkan *centralized exception handler* dengan kode error generik, dan simpan detail diagnostik di log internal. |
| **TM-13** | `D2`, `D5` | **T** | Penyerang memanfaatkan celah kurangnya sanitasi query dari proses hulu untuk memodifikasi rekaman sensitif di penyimpanan `D2` (data akun) atau `D5` (alamat, kartu, dan pesanan) melintasi *Trust Boundary 2*. | `A-01`, `A-10` / — | 2 | 3 | **6 (Sedang)** | **Mitigate**: Gunakan *parameterized queries* / prepared statements pada seluruh akses ORM/SQLite, validasi tipe input ketat, dan batasi hak tulis koneksi database (*least privilege*). |
| **TM-14** | `P2` (`F5`) | **D** | Pihak eksternal memanggil endpoint daftar katalog penuh `GET /rest/products/search?q=` secara berulang dalam frekuensi tinggi pada `P2` untuk menguras siklus CPU serialisasi JSON container aplikasi. | `A-05`, `A-07` / — | 2 | 2 | **4 (Rendah)** | **Accept** (dengan kontrol pemantauan ringan): Dataset katalog saat ini kecil (46 item) sehingga risiko dapat diterima sementara, sembari menyiapkan header *HTTP caching* (`ETag`) dan paginasi server. |

---

## 5. Refleksi

Threat modeling pada fase desain mampu mengungkap cacat arsitektural mendasar—seperti penempatan *trust boundary* yang keliru, ketiadaan desain otorisasi kepemilikan objek pada *endpoint* keranjang dan alamat, pola penyimpanan token sesi yang tidak aman di browser, serta absennya mekanisme *audit log* untuk mencegah penyangkalan transaksi (*repudiation*)—jauh sebelum kode aplikasi mulai ditulis. Kelemahan tingkat rancangan semacam ini sangat sulit ditemukan setelah kode selesai karena pemindai otomatis pada tahap pengujian (seperti SAST atau DAST) umumnya hanya mengenali pola kesalahan sintaksis atau kerentanan teknis umum, bukan cacat logika bisnis dan alur kepercayaan antar-komponen. Selain itu, apabila kode telanjur selesai dibangun di atas desain yang keliru, perbaikan skema autentikasi, struktur identifier objek, maupun kontrak aliran data API akan menuntut *refactoring* lintas modul yang memakan biaya jauh lebih besar serta berisiko merusak fungsionalitas yang sudah berjalan. Oleh karena itu, penerapan *threat modeling* sebagai wujud prinsip *shift-left* dalam *Secure SDLC* memastikan kontrol keamanan tertanam menyatu sejak awal perancangan arsitektur, bukan sekadar tambalan reaktif menjelang rilis.
