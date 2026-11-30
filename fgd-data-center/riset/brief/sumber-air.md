# Verifikasi sumber angka air: Batam, AMDAL data center, Jatiluhur/Citarum

Riset per 30 Nov 2026. Status:
- **terkonfirmasi**: dokumen atau situs resmi, atau pernyataan pejabat yang dikutip verbatim di kanal resmi
- **pers**: parafrase media, atau media yang mengutip dokumen internal yang tidak dipublikasikan
- **belum terverifikasi**: tidak ditemukan sumbernya, atau sumbernya tidak bisa diakses

Catatan akses: bpbatam.go.id, ombudsman.go.id dan API publik Amdalnet (amdalnet.kemenlh.go.id) bisa diakses dan menjadi sumber utama di bawah. Yang tidak bisa diakses: jasatirta2.co.id (koneksi diputus), pengling.bpbatam.go.id (domain diblokir jaringan sesi ini), batamnews.co.id dan bisnis.com (403), serta kompas.id (berbayar). Portal lama amdalnet.menlhk.go.id mengembalikan 502.

---

## A. Neraca air Batam

### A1. "Surplus" sekitar 80 L/s, kebutuhan sekitar 3.700 L/s: TERKONFIRMASI (dengan koreksi definisi)

Sumbernya siaran pers resmi BP Batam, "Pantau Ketat Kondisi Waduk Nongsa, BP Batam Siapkan Langkah Antisipatif". Tertanggal 21 Sep 2026 dan tayang 22 Sep 2026. Isinya menyampaikan laporan tim kepada Kepala BP Batam Amsakar Achmad.
https://bpbatam.go.id/pantau-ketat-kondisi-waduk-nongsa-bp-batam-siapkan-langkah-antisipatif/

> "Dengan tingkat kehilangan air sekitar 16 persen, volume air yang efektif masuk ke sistem distribusi mencapai sekitar 3.780 Lps. Angka tersebut masih berada di atas kebutuhan rata-rata masyarakat yang mencapai sekitar 3.700 Lps. Dengan demikian, sistem saat ini masih memiliki margin sekitar 80 Lps di atas kebutuhan rata-rata."

Koreksi untuk brief:
- BP Batam menyebutnya **"margin" di atas kebutuhan *rata-rata***, bukan surplus. Angka itu juga sudah dihitung **setelah kehilangan air 16%**.
- Produksi bruto implisitnya sekitar 4.500 L/s (3.780 ÷ 0,84). Ini hitungan kami, bukan angka BP Batam.
- Margin ini dihitung terhadap rata-rata. Pada jam puncak tidak ada margin, dan secara spasial tidak merata: ada 18 *stress area*.

Rilis yang sama juga memuat angka-angka berikut (terkonfirmasi):
- TMA Waduk Nongsa 5,96 m.
- IPA baru Sei Ladi 50 L/s.
- Target jangka panjang "Batam Integrated Total Water Management": **SWRO 2.500 Lps, air daur ulang 500 Lps, embung/stormwater 500 Lps**. Opsi waduk laut dan sumber dari luar Batam totalnya 3.000 Lps.
- **Kebutuhan 2045 diproyeksikan 7.149 Lps** (Denny Tondano, Deputi Bidang Pengusahaan).

### A2. Produksi total sekitar 4.200–4.500 L/s: TERKONFIRMASI (sebagai rentang dari tiga sumber resmi)

| Nilai | Definisi | Sumber | Tanggal | Status |
|---|---|---|---|---|
| ~4.200 L/s | "total produksi" | Artikel Kepala Ombudsman RI Perwakilan Kepri, Lagat Parroha Patar Siadari, "Layanan Air SPAM Batam Masih Buruk": https://ombudsman.go.id/perwakilan/news/r/pwkinternal--layanan-air-spam-batam-masih-buruk | 29 Jan 2026 | terkonfirmasi |
| 4.429 → 4.710 L/s | "kapasitas suplai yang tersedia", naik setelah penguatan suplai hingga 850 L/s | BP Batam (PTSP), Direktur BU SPAM Iyus Rusmana: https://ptsp.bpbatam.go.id/en/atasi-persoalan-air-bp-batam-dan-pt-abh-tingkatkan-kapasitas-suplai-hingga-850-liter-per-detik/ | 11 Mar 2026 (rapat 9 Mar) | terkonfirmasi |
| ~4.500 L/s (implisit) | 3.780 L/s efektif ÷ (1 − 16%) | BP Batam, 21 Sep 2026 (lihat A1) | 21 Sep 2026 | turunan |
| 5.052 L/s | **kapasitas desain air baku** dari 8 waduk; 353.199 pelanggan | BP Batam, kunjungan DPD RI: https://bpbatam.go.id/bp-batam-dan-dpd-ri-perkuat-koordinasi-pemenuhan-kebutuhan-air-bersih-dan-listrik/ | 15 Okt 2026 | terkonfirmasi |

Catatan: Ombudsman menulis potensi air baku seluruh waduk "5.000 meter per detik". Ini jelas salah ketik untuk L/s, dan cocok dengan angka desain 5.052 L/s.

### A3. Duriangkang: produksi ~3.050 L/s dan volume 78,4 juta m³ ("BP Batam, Apr 2026"): PERS

- Satu-satunya sumber yang ditemukan adalah **Batam Pos, 22 Mei 2026**, "Antisipasi Krisis Air, BP Batam Siapkan Hujan Buatan Sebelum Musim Kemarau": https://metropolis.batampos.co.id/antisipasi-krisis-air-bp-batam-siapkan-hujan-buatan-sebelum-musim-kemarau/
  - Kapasitas air ±78,4 juta m³. Kemampuan produksi 3.050 L/s (±263.000 m³/hari).
  - Ketahanan air: Duriangkang ±298 hari, Sei Nongsa ±23 hari, Sei Harapan ±62 hari, Muka Kuning ±138 hari, Tembesi ±281 hari, Sei Ladi ±204 hari.
  - Rujukannya dokumen internal **"Laporan Ketahanan Air Waduk Kota Batam" tertanggal 27 April 2026**. Asal "Apr 2026" di brief kemungkinan dari sini. Dokumen ini tidak dipublikasikan di bpbatam.go.id.
- Data resmi pembanding, dikutip dari halaman portofolio BP Batam di pengling.bpbatam.go.id via cuplikan mesin pencari karena domainnya tidak bisa dibuka: **tampungan 100,7 juta m³**, air baku 3.000 L/s, kapasitas IPA 2.200 + 375 + 50 L/s (= 2.625 L/s). Status: belum terverifikasi langsung.
- Tafsiran: 78,4 juta m³ hampir pasti **volume aktual saat itu**, bukan kapasitas (sekitar 75–78% dari 100,7–106,7 juta m³). Angka 3.050 L/s melebihi kapasitas IPA terpasang yang dicantumkan BP Batam (2.625 L/s), meski penambahan IPA Duriangkang 5 (500 L/s, sedang *commissioning*) bisa menjelaskan selisihnya. **Brief sebaiknya menulis "menurut laporan internal BP Batam 27 April 2026 yang dikutip Batam Pos".**
- **Pembaruan** (Ulasan.co, 18 Nov 2026, mengutip data elevasi per 16 Nov 2026 dan Humas ABH Ginda Alamsyah): TMA Duriangkang 6,10 mdpl. Batas operasi minimum (MOL) 5,00 mdpl. Sisa tampungan di atas MOL **sekitar 21,29 juta m³**. https://ulasan.co/duriangkang-menyusut-akankah-menyusul-waduk-nongsa/ (pers)

### A4. IPA Nongsa turun ~90 → 10 L/s, berhenti 20 Okt 2026: TERKONFIRMASI DI PERS (kronologi operator), angka "90" berbeda antarsumber

- Batam Pos, 21 Okt 2026, "Produksi Air Bersih Waduk Nongsa Berhenti, Pasokan Dialihkan dari Duriangkang": https://batampos.jawapos.com/batam/2610210011/produksi-air-bersih-waduk-nongsa-berhenti-pasokan-dialihkan-dari-duriangkang
  - Kronologi produksi IPAM Nongsa menurut PT Air Batam Hilir (ABH): 65 L/s (12 Agu) → 60 (17 Agu) → 50 (24 Agu) → 45 (8 Sep) → 40 (18 Sep) → 30 (28 Sep) → **10 L/s (15 Okt) → 0 (20 Okt 2026)**. Suplai dialihkan dari Duriangkang. Status: pers, data operator.
- Kapasitas normal sebelum krisis berbeda antarsumber:
  - **90 L/s**: Denny Tondano (BP Batam) via iNews/BatamNow, menyebut turun ke 2,5 atau 25 L/s.
  - **80 L/s**: ABH via Mongabay, 10 Okt 2026.
  - **60 L/s** "optimal": Akar Bhumi via BatamNow.
  - Saran untuk brief: "dari kapasitas normal 80–90 L/s".
- Resmi BP Batam (terkonfirmasi):
  - TMA Waduk Nongsa 5,5 mdpl, turun sekitar 4,5 m dari kondisi normal sekitar 10 mdpl; puncaknya 12,7 mdpl. Amsakar, 5 Okt 2026: https://bpbatam.go.id/amsakar-achmad-respons-keluhan-warga-nongsa-bp-batam-percepat-pengerjaan-interkoneksi-untuk-perkuat-suplai-air/
  - Interkoneksi pipa 250 mm dari IPA Duriangkang ke Sambau. Denny Tondano, 25 Sep 2026: https://bpbatam.go.id/interkoneksi-pipa-bp-batam-lakukan-penguatan-suplai-air-untuk-wilayah-nongsa/
  - Pengaliran embung Kebun Raya Nongsa ke waduk. Ariastuty Sirait, 14 Okt 2026: https://bpbatam.go.id/optimalisasi-pasokan-air-bagi-warga-ini-langkah-bp-batam/
- Rilis resmi BP Batam **tidak** menyebut angka L/s produksi IPA Nongsa maupun tanggal berhentinya.

### A5. Temuan Ombudsman Kepri, Januari 2026: TERKONFIRMASI (situs ombudsman.go.id)

- **23 Jan 2026**, repost BatamStraits di situs Ombudsman. Kepala Perwakilan Lagat Siadari menyatakan produksi meningkat "tetapi peningkatan itu tidak linier dengan pertumbuhan kebutuhan air di Batam". Kebutuhan ideal tumbuh sekitar 20%/tahun. Stress area bertambah dari 14 (masa ATB) menjadi 18. Dari 9 waduk, baru 7 yang berfungsi optimal. Layanan non-24 jam dinilai sebagai kegagalan sistem menurut PP 122/2015. https://ombudsman.go.id/perwakilan/news/r/pwkmedia--air-bersih-belum-24-jam-ombudsman-sebut-ada-kegagalan-sistem-pengelolaan-di-batam
- **29 Jan 2026**, artikel kepala perwakilan:
  - Produksi sekitar 4.200 L/s dari 7 IPA aktif (Sei Harapan, Nongsa, Sei Ladi, Muka Kuning, Duriangkang, Tembesi, Rempang).
  - Masalah utamanya ada di **pipa distribusi primer, bukan kapasitas produksi**.
  - Ombudsman sudah resmi meminta kontrak SPAM BP Batam dengan PT ABH (produksi) dan PT ABHi (distribusi), tetapi **belum diberikan**. Ombudsman juga membuka opsi tender ulang.
  - https://ombudsman.go.id/perwakilan/news/r/pwkinternal--layanan-air-spam-batam-masih-buruk
- Lanjutan: siaran pers No. B/015/HM.04-05/IX/2026 (8 Sep 2026) tentang gangguan distribusi pasca-kerusakan pipa Batamindo 29 Agu. Air hanya mengalir pukul 01.00–05.00 di Tiban Baru. Ombudsman meminta ABH membuka kapasitas riilnya. https://ombudsman.go.id/perwakilan/news/r/pwksiaran--krisis-air-bersih-di-batam-memburuk-ombudsman-kepri-turun-ke-lapangan-desak-respons-cepat-spam-bp-batam

### A6. Proyeksi 9 data center KEK Nongsa sekitar 336 L/s pada 2032: ASAL ANGKA = DATA BP BATAM (via Katadata), status PERS

- Angka asalnya **29 juta liter/hari**, setara 335,6 L/s (konversi). Bukan "336 L/s" yang ditulis langsung.
- Katadata, "A Digital Boom in a Thirsty City" (Rezza Aji Pratama): "**Data from BP Batam show that by 2032, the nine planned data centers in Nongsa Digital Park** — with a combined IT load capacity of 285 megawatts — will require around 29 million liters of water per day". https://katadata.co.id/data-center-batam/en
  - Artikel yang sama: Irfan Syakir (Direktur Pengembangan KEK, BP Batam) menyatakan "Nine data centers are planned in Nongsa Digital Park, with four more coming soon".
  - Ditambah NeutraDC-Nxera Kabil (3 juta L/hari), totalnya 32 juta L/hari, yang menurut Katadata setara 8,4% total suplai Batam saat ini.
- Angka yang sama dimuat Global Voices (21 Apr 2026) dan Katadata (8 Okt 2026, tanpa atribusi). Kompas.id (7 Okt 2026, berbayar) menurut laporan sekunder juga memuatnya.
- **Dokumen BP Batam aslinya tidak ditemukan di bpbatam.go.id.** Untuk brief: tulis "data BP Batam sebagaimana dikutip Katadata". Ajukan permohonan informasi ke PPID BP Batam (Direktorat KEK) untuk dokumen proyeksinya.
- **Angka pembanding yang lebih tinggi** (penting, karena 336 L/s bisa *meremehkan* kebutuhan):

| Nilai | Klaim | Sumber | Tanggal | Status |
|---|---|---|---|---|
| ~1.000 L/s | total kebutuhan data center menurut BP Batam | Denny Tondano dalam **RDP Komisi VI DPR RI dengan BP Batam, 17 Sep 2026**: "Dan beberapa data center lainnya, jadi kami totalnya mencapai 1.000 liter per detik". Rinciannya DayOne sekitar 350 L/s dan Equator Gate System sekitar 400 L/s. Modul SWRO Nongsa pertama 400 L/s dari rencana 1.000 L/s. https://batamnow.com/dpr-ri-minta-swro-dibangun-dulu-tapi-data-center-di-kek-nongsa-disebut-gunakan-air-dua-waduk/ | 17 Sep 2026 | pers (kutipan verbatim; risalah DPR tidak ditemukan) |
| ~1.000 L/s | "dengan jumlah data center saat ini" | Lusy Novita, Wakil Direktur SPAM Hulu BP Batam, dalam FGD: https://mongabay.co.id/2026/10/04/proyek-data-center-batam-ancam-sumber-air/ | 4 Okt 2026 | pers |
| ~500 L/s, maks. 160 L/s | kebutuhan NDP hampir 500 L/s; alokasi BP Batam maksimal 160 L/s untuk semua data center di kawasan | Peter Vincen, MD NDP: https://gokepri.com/ndp-siapkan-swro-untuk-pasok-air-sembilan-pusat-data/ | 8 Okt 2026 | pers |
| 500 → 900 L/s | kebutuhan NDP kini dan proyeksinya | Nyoman Suwarjoni Astawa (NDP), "data awal", via Mongabay | 4 Okt 2026 | pers |
| 235 → 404 L/s | kebutuhan NDP 2027 → 2032 | Batamnews (halaman tidak bisa diakses, 403) | — | belum terverifikasi |

- **Klaim alokasi 160 L/s dari Duriangkang** dibantah BP Batam: BP Batam "membantah informasi adanya pasokan sebesar 160 LPS dari Waduk Duriangkang yang dialirkan khusus untuk kebutuhan data center di Nongsa". Denny Tondano juga menyebut "contoh Equator belum beroperasi". Kompas.com, 5 Okt 2026: https://regional.kompas.com/read/2026/10/05/211908278/respons-blokade-kawasan-data-center-batam-camat-nongsa-pastikan-distribusi (pers)
- **Pengakuan resmi soal Duriangkang**: Ariastuty Sirait (Katadata, 19 Okt 2026, mengutip pernyataan 16 Okt) menyatakan pasokan Duriangkang ke data center selama konstruksi "bersifat sementara dan sangat terbatas". https://katadata.co.id/digital/teknologi/6ad5ea584115d/bp-batam-wajibkan-pengembang-data-center-bangun-instalasi-air-sendiri (pers)
- **Sumber air resmi kawasan KIE/NDP**: rilis BP Batam 5 Nov 2026 menyatakan kebutuhan air Kabil Industrial Estate dan NDP "selama ini" didukung **embung mandiri di Kabil berkapasitas sekitar 5.200 m³/hari (60,2 lps)**. Citramas juga sedang membangun embung di NDP. https://bpbatam.go.id/groundbreaking-swro-kabil-investasi-rp-600-miliar-perkuat-pasokan-air-data-centre/ (terkonfirmasi)

### A7. Rencana sumber air baru (resmi)

| Proyek | Kapasitas | Waktu | Sumber | Status |
|---|---|---|---|---|
| SWRO wajib untuk data center (KEK Nongsa dan Kabil) | ±750 L/s tahap awal, naik ke ±1.000 L/s | 2–3 tahun | Siaran pers BP Batam 23 Sep 2026, Amsakar: "setiap investasi data centre wajib membangun instalasi SWRO". Disebut juga: dari 10 rencana data center, 1 sudah beroperasi. https://bpbatam.go.id/bp-batam-dorong-data-center-bangun-infrastruktur-swro-pasokan-air-masyarakat-terjaga-melalui-waduk/ | terkonfirmasi (dasar hukum kewajibannya tidak disebut) |
| SWRO Kabil (Citramas Group) | tahap 1: 300 lps; tahap 2: 400 lps; USD 32,8 juta (sekitar Rp600 miliar) | *groundbreaking* 5 Nov 2026 | https://bpbatam.go.id/groundbreaking-swro-kabil-investasi-rp-600-miliar-perkuat-pasokan-air-data-centre/ | terkonfirmasi |
| SWRO NDP/Nongsa | *intake* 1.000 L/s, modul pertama 400 L/s | belum ada | Denny Tondano dalam RDP DPR, 17 Sep 2026 (BatamNow) | pers |
| SWRO EGSB (Teluk Mata Ikan) | belum disebut | belum ada | Katadata, 28 Sep 2026 | pers |
| IPA Sei Ladi | 50 L/s | dibangun 2026 | Rilis BP Batam 8 Agu dan 21 Sep 2026 | terkonfirmasi |
| Target jangka panjang | SWRO 2.500 + daur ulang 500 + embung/stormwater 500 L/s; waduk laut dan sumber luar Batam 3.000 L/s | menuju 2045 (kebutuhan 7.149 Lps) | Rilis BP Batam 21 Sep 2026 | terkonfirmasi (rencana, belum ada tahapan atau anggaran) |
| Waduk baru | — | 5–7 tahun hingga bisa dipakai | Ariastuty Sirait, via Katadata 19 Okt 2026 | pers |
| Bendungan Sei Gong (BWS Sumatera IV) | air baku 400 L/s, tampungan 11,8 juta m³ | selesai dibangun sekitar 2019–2021; pemanfaatan 2026 tidak terkonfirmasi | CNBC 2022, Bisnis 2019 | pers (status 2026 belum terverifikasi) |
| Operasi Modifikasi Cuaca | — | Mei 2026; 24 Okt 2026 | Rilis BP Batam 16 Mei dan 24 Okt 2026 | terkonfirmasi |

Catatan: Waduk Tembesi sudah beroperasi (IPA Tembesi masuk daftar 7 IPA aktif versi Ombudsman). Rencana SWRO 2.600 L/s senilai sekitar Rp3 triliun (RRI) adalah versi lama dari target 2.500 L/s.

### A8. Parlemen
- **DPR RI Komisi VI**, RDP dengan BP Batam, 17 Sep 2026, Gedung Nusantara I.
  - Mufti Aimah Nurul Anam: "Jangan sampai mereka sudah bangun di situ kemudian SWRO-nya baru menyusul"; "air rakyat kami di sana bisa mengakses air hanya di antara jam 1 sampai 5 malam".
  - Sumbernya BatamNow (pers). **Risalah atau video resmi di dpr.go.id belum ditemukan.** Cek kanal TV Parlemen atau mintakan risalah ke Setjen DPR.
- **DPD RI** (Ria Saptarika) berkunjung ke BP Batam 15 Okt 2026 (rilis BP Batam, terkonfirmasi).
- **DPRD Kota Batam**: tidak ditemukan risalah RDP soal data center dan air.

### A9. Akses informasi izin (penting untuk argumen transparansi)
- Surat BP Batam No. **B-6855/A6.3/HM.07/11/2026** (23 Nov 2026) menjawab permohonan informasi GHLHI DPW Kepri. Isinya:
  - PT EGS (Nongsa) disebut memiliki PL, SKPT, SPPT, PKKPR, dan **SKKLH (persetujuan lingkungan)**.
  - Lahan Kabil disebut punya PKKPR.
  - BP Batam **menolak memberi salinan dan nomor dokumen** dengan dasar Keputusan Kepala BP Batam No. 307 Tahun 2026 tentang informasi yang dikecualikan.
  - Sumber: Mata Peristiwa, 24 Nov 2026: https://mata-peristiwa.id/jawab-permohonan-ghlhi-kepri-soal-proyek-data-centre-nongsa-dan-kabil-bp-batam-rahasiakan-nomor-dokumen-izin/ (pers, tetapi mengutip nomor surat). GHLHI dapat mengajukan sengketa ke KI Kepri.

---

## B. Dokumen AMDAL dan lingkungan untuk proyek data center

Metode: API publik Amdalnet (`/api/announcement-by-filter`). Semua pengumuman disaring untuk Kota Batam (239 entri), seluruh Kepri (404), Kab. Purwakarta (42), Kab. Karawang (104), Kab. Bekasi (82), dan Kota Bekasi (57), lalu dicari kata kunci data center, pusat data, hosting/KBLI 63112, nama operator, dan SWRO.

### B1. BDx CGK4, Jatiluhur, Purwakarta: ADA (AMDAL, Amdalnet)
- Entri Amdalnet: pengumuman ID 13109, proyek ID 2589571, No. Registrasi **6A33C6960A997**, No. Reg. PL AM3032141806260001.
- Pemrakarsa: **PT Starone Mitra Telekomunikasi**, entitas BDx Indonesia (email pemrakarsa bdxindonesia@bdxworld.com; disebut portofolio I Squared Capital).
- Judul "BDX Data Center CGK4". KBLI 63112 (aktivitas hosting dan ybdi). Jl. Lurah Kawi, Desa/Kec. Jatiluhur.
- **Luas lahan terbangun 8,58 ha**. Di Amdalnet skala tertulis "85800.00 ha", jelas salah satuan; iklan koran menyebut "Seluas 85.801,24 m²".
- **Kewenangan: Kabupaten** (DLH Kab. Purwakarta). Risiko OSS "Menengah Tinggi". Hasil penapisan otomatis tertanggal 18 Juni 2026.
- **Pengumuman koran: Tribun Jabar, Jumat 29 Mei 2026**, hlm. 2: "PENGUMUMAN STUDI AMDAL … RENCANA PEMBANGUNAN PERUSAHAAN DATA CENTER". Tanggapan dibuka 10 hari kerja sejak 29 Mei 2026, ke DLH Kab. Purwakarta. Bukti iklan ini terlampir di Amdalnet.
- **Konsultasi publik** menurut surat "Persetujuan Penetapan Wakil Masyarakat" yang diunggah ke Amdalnet: dilaksanakan **Jumat, 12 Juni 2026, di Aula Kantor Desa Jatiluhur**. Tiga wakil masyarakat ditetapkan, diketahui DLH, Kecamatan Jatiluhur, dan BDx/Starone.
- **Periode pengumuman di Amdalnet: 28 Agu – 11 Sep 2026.** Catatan "hasil konsultasi publik" di Amdalnet berisi event_date 11 Sep 2026, **participant: 0, location "-", ringkasan harapan dan kekhawatiran "-"**, dan tidak dipublikasikan (is_publish false). Rekaman konsultasi di sistem praktis kosong. Ini temuan yang layak dikonfirmasi ke DLH.
- Status alur kerja di sistem: dokumen ANDAL dan RKL-RPL tercatat ada (andal_document dan rkl_rpl_document = true). Draf SK diajukan. Penanda alur "amdal.skkl-publish", pembaruan terakhir 23 Okt 2026. **Ini tidak membuktikan SKKL sudah terbit.** Bupati Purwakarta pada 5 Okt 2026 menyatakan AMDAL "belum final" (Bisnis Bandung). Perlu dikonfirmasi ke DLH Purwakarta.
- **Air**: pengumuman tidak menyebut sumber air, volume, atau teknologi pendingin. Kolom "potential_impact" diisi "-".
- WALHI, sebagai anggota Komisi Penilai AMDAL, menyatakan tidak menerima informasi dan tidak dilibatkan (Mongabay, 19 Okt 2026, pers).
- URL API: https://amdalnet.kemenlh.go.id/api/announcement-by-filter?provName=JAWA%20BARAT&kotaName=KABUPATEN%20PURWAKARTA&page=1&limit=50&sort=DESC dan https://amdalnet.kemenlh.go.id/api/public-consultations?idProject=2589571

### B2. "Gedung Pusat Data (JKT O3)", Cibatu, Cikarang Selatan, Kab. Bekasi: ADA (AMDAL, Amdalnet)
- Pengumuman ID 13273. Pemrakarsa **PT Graha Teknologi Nusantara (GTN)**. Foto spanduk pengumuman memuat logo **GTN dan EdgeConneX**.
- **Pengumuman 4–18 Sep 2026.** Kewenangan Provinsi (Jawa Barat).
- Lahan ±40.000 m², bangunan ±18.476 m², 3 lantai, tinggi 30 m.
- **"sumber air bersih berasal dari PDAM"**. Volume dan teknologi pendingin tidak disebut.
- Dampak yang diidentifikasi: penurunan kualitas air permukaan dan air tanah, peningkatan limpasan, dan lain-lain. Data konsultasi publik di Amdalnet kosong.
- Bukan salah satu proyek yang disebut di brief, tetapi relevan sebagai contoh di koridor Bekasi.

### B3. Kawasan MM2100, Kab. Bekasi: Adendum ANDAL dan RKL-RPL tipe A (pengumuman 10–24 Mar 2025)
- Daftar tenant memuat **PT DCI Indonesia** (kavling GG-5-1,4) dan **PT NTT Global Data Centers Indonesia** (GG-3).
- Sumber air kawasan: **Saluran Tarum Barat B.Tb. 36 Kiri (WS Citarum)**. IWTP 1 berkapasitas 12.000 m³/hari, IWTP 2 dan 3 masing-masing 30.000 m³/hari. Ditambah IWTP 4 berbasis air hujan 5.000 m³/hari.
- Ini AMDAL kawasan, bukan AMDAL per data center. Relevan untuk DCI (kampus Cibitung berada di MM2100). Kaitannya dengan "DCI H2" perlu dicek.

### B4. Batam (KEK Nongsa / NDP dan Kabil): TIDAK ADA pengumuman AMDAL atau UKL-UPL data center di Amdalnet
- Tidak ada pengumuman untuk DayOne, Princeton Digital Group, NeutraDC, Gaw Capital/Sinar Primera, BW Digital, Firmus, maupun Equator Gate System/Range IDC di seluruh Kepri.
- Yang ada hanya:
  - UKL-UPL "Internet Service Provider" PT Solnet Indonesia (data center dan kantor, Batam Kota, 12–26 Apr 2026; status PKPLH terbit).
  - AMDAL **Kawasan Industri Horizon Kabil**, PT Citra Tritunas Prakarsa (Citramas group), 50 ha, Batu Besar, Nongsa. Pengumuman 15–29 Jul 2022, status SKKL terbit. Kemungkinan menjadi payung bagi tenant di Kabil, tetapi tidak menyebut data center.
- Kemungkinan penyebab:
  - Persetujuan lingkungan di wilayah BP Batam diproses lewat jalur BP Batam/DLH tanpa pengumuman Amdalnet yang terindeks. Amdalnet punya penanda "bp_batam".
  - Tenant tercakup AMDAL kawasan (KEK Nongsa/NDP, KI Kabil) yang lebih tua dari Amdalnet.
  - BP Batam mengklaim PT EGS memiliki SKKLH (lihat A9), tetapi nomornya dirahasiakan.
- Pers: nelayan HNSI Kepri menyatakan belum ada konsultasi publik untuk penggalian pesisir Nongsa terkait kabel data center (pers, belum terverifikasi).

### B5. Proyek lain di brief: tidak ditemukan di Amdalnet
- BDx CGK5 (Suryacipta, Karawang): tidak ada pengumuman. Ada adendum lama Kawasan Industri Suryacipta (ID 5453) tanpa rincian data center yang bisa dibaca.
- Digital Edge GAIA dan BDx di GIIC/Deltamas (Kab. Bekasi): tidak ada pengumuman.
- DCI H2: lihat B3.

---

## C. Jatiluhur / Citarum

### C1. Alokasi PJT II (resmi, dikutip verbatim)
- **Alokasi air baku untuk Purwakarta 3.000 L/s.** Dirut PJT II Imam Santoso: "Karena sudah dialokasikan, rencana alokasinya 3.000 liter per detik untuk Purwakarta, jadi tidak akan terkuras".
  - Pemakaian saat ini sekitar 300 L/s menurut Imam, atau sekitar 380 L/s (~11%) menurut Dirut PDAM Purwakarta Riana Afriadi. Dengan BDx, pemakaian menjadi 24–25% dari alokasi.
  - Sumber: Kumparan 4 Okt 2026 via Media Investigasi: https://www.media-investigasi.com/2026/10/rencana-pemenuhan-kebutuhan-air-data.html (pers, kutipan verbatim)
- **Neraca tahunan Jatiluhur** dari GM Wilayah IV PJT II, Anom Soal Herudjito (31 Agu 2026):
  - Ketersediaan sekitar 3,6 miliar m³ hingga 31 Des 2026 (tampungan efektif ~1,25 miliar, Citarum ~1,97 miliar, lokal ~374 juta).
  - Kebutuhan **irigasi 1,95 miliar m³**, **PDAM dan industri ~708 juta m³**.
  - Neraca "masih plus 976 juta meter kubik".
  - TMA 96,33 m.
  - https://radarkarawang.id/waduk-jatiluhur-siapkan-195-miliar-m3-air-irigasi-2026/ (pers, kutipan verbatim)
- **Irigasi D.I. Jatiluhur, Mei 2026**: realisasi 231,33 m³/s, rencana 185,52 m³/s, dipasok PJT II 177,35 m³/s (Imam Santoso, ANTARA 25 Jun 2026). https://www.antaranews.com/berita/5622735/pasokan-air-jadi-kunci-produksi-pangan-pjt-ii-atur-distribusinya (pers/kantor berita negara)
- Dokumen resmi PJT II (RKAP, laporan tahunan, Pola/RPSDA WS Citarum) **belum diperoleh** karena situs jasatirta2.co.id tidak bisa diakses dari sesi ini.

### C2. Pernyataan Gubernur Jabar (KDM) dan pemerintah pusat soal BDx
- Pemprov Jabar menghentikan sementara pembangunan. Kepala Diskominfo Jabar Adi Komar: "Betul [dihentikan sementara], sampai dengan perizinan dikeluarkan Pemkab Purwakarta" (CNBC, 30 Sep 2026).
- KDM: "Kalau ini kan ngambilnya tetap dari Jatiluhur, tapi masuk di PDAM" (CNBC, 30 Sep 2026); "Airnya cukup enggak? Mengganggu petani enggak?" (IDN Times, 29 Sep 2026); "kalau secara objektif Amdal lulus, ya saya tidak ada masalah untuk dilaksanakan" (Katadata, 8 Okt 2026).
- KDM meminta DLH Purwakarta membuka proses AMDAL, termasuk nama konsultan dan pakar, dan melibatkan pakar UI (Kompas Bandung, 3 Okt 2026).
- **Kementerian PU, 25 Nov 2026: tidak ada izin atau rekomendasi teknis pengambilan air Jatiluhur untuk BDx.**
  - ANTARA mengutip Dirjen SDA: "Sama sekali saya tidak keluarkan izin dan menurut saya tidak boleh" dan "Saya sampai sekarang saya tidak pernah keluarkan atau rekomendasi teknis untuk itu". https://antaranews.com/berita/5877051/kementerian-pu-belum-keluarkan-izin-pemanfaatan-air-untuk-bdx
  - Katadata (25 Nov 2026) mengutip Dirjen SDA: "Kalau memang belum ada izin, tidak boleh". https://katadata.co.id/berita/industri/6b068db9dc5d6/kementerian-pu-belum-izinkan-data-center-bdx-sedot-air-bendungan-jatiluhur
  - **Nama Dirjen SDA berbeda antarsumber**: ANTARA menulis Arnold Aristoteles Paplapna Ritiauw, Katadata menulis Dwi Purwantoro. Cek ke situs sda.pu.go.id sebelum dikutip.
  - Status: pers dengan kutipan verbatim pejabat.
- **Siaran pers resmi di jabarprov.go.id tidak ditemukan** lewat pencarian.

### C3. Asal angka "384 L/s" BDx: TIDAK ADA DOKUMEN PRIMER
- Pertama muncul **29–30 Sep 2026**, setelah sidak KDM 28 Sep. CNBC dan Selular menyebut angka 384 L/s (~0,4 m³/s) berasal dari **"penjelasan" yang diterima KDM** saat sidak, "ketika mencapai kapasitas tertentu". Kebutuhan tahap awal disebut **6.000 m³/hari** (~69 L/s). Kebutuhan 33.000 m³/hari adalah konversi media.
- PJT II dan PDAM menyebut kisaran **384–400 L/s** (Media Investigasi/Kumparan, 4 Okt 2026). Kompas Bandung menulis 380 L/s.
- Media belakangan mengatribusikan angka ini ke **WALHI** (Katadata, 25 Nov), **Data Trend Asia** (Mongabay, 19 Okt; juga 383 L/s), atau **IESR**. Ini atribusi sirkular. **Jangan dikutip sebagai "perhitungan WALHI"** kecuali WALHI memang punya kajian sendiri.
- Pengumuman AMDAL di Amdalnet dan di koran **tidak memuat angka air**.
- Rekomendasi: tulis "sekitar 384 L/s pada kapasitas penuh (angka yang disampaikan kepada Gubernur Jabar saat sidak 28 Sep 2026, dan dikonfirmasi kisarannya oleh PJT II/PDAM sebagai 384–400 L/s); kebutuhan tahap awal sekitar 6.000 m³/hari". Minta dokumen ANDAL CGK4 ke DLH Purwakarta untuk angka resminya.

---

## Ringkasan perbedaan dengan brief

| Klaim di brief | Temuan | Status |
|---|---|---|
| Surplus ~80 L/s | "Margin" 80 Lps di atas kebutuhan **rata-rata**, setelah kehilangan 16% (BP Batam, 21 Sep 2026) | terkonfirmasi, perlu koreksi istilah |
| Produksi 4.200–4.500 L/s | Ombudsman 4.200 (Jan 2026); BP Batam 4.429 → 4.710 kapasitas suplai (Mar 2026); ~4.500 implisit (Sep 2026) | terkonfirmasi |
| Kebutuhan ~3.700 L/s | 3.700 Lps rata-rata (BP Batam, 21 Sep 2026) | terkonfirmasi |
| Duriangkang 3.050 L/s, 78,4 juta m³ (BP Batam, Apr 2026) | Laporan internal 27 Apr 2026 via Batam Pos 22 Mei 2026; kapasitas resmi 100,7 juta m³ dan IPA 2.625 L/s; per 16 Nov 2026 sisa sekitar 21,29 juta m³ di atas MOL | pers; perlu pembaruan |
| IPA Nongsa 90 → 10 L/s, berhenti 20 Okt | Kronologi ABH 65 → 10 → 0 (20 Okt); kapasitas normal 80–90 | pers (operator) |
| 9 DC Nongsa 336 L/s (2032), "Kompas" | 29 juta L/hari = "data BP Batam" via Katadata; BP Batam di DPR menyebut total kebutuhan data center sekitar **1.000 L/s** | pers; angka resmi lain jauh lebih tinggi |
| BDx 384 L/s | Angka "penjelasan" yang diterima Gubernur; PJT II/PDAM 384–400; tidak ada dokumen | pers |

## Celah dan langkah lanjut
1. Ajukan permohonan informasi ke PPID BP Batam untuk:
   - "Laporan Ketahanan Air Waduk Kota Batam" (27 Apr 2026)
   - dokumen proyeksi kebutuhan air KEK Nongsa 2032
   - kontrak SPAM–ABH/ABHi (juga diminta Ombudsman)
   - nomor SKKLH dan AMDAL data center, sebagai sengketa lanjutan dari kasus GHLHI
2. Ajukan permohonan ke DLH Kab. Purwakarta untuk:
   - ANDAL/RKL-RPL BDx CGK4, untuk angka air dan teknologi pendingin
   - berita acara konsultasi publik 12 Jun 2026
   - status SKKL
3. Cari risalah RDP Komisi VI DPR, 17 Sep 2026 (Setjen DPR atau TV Parlemen).
4. Cari dokumen resmi PJT II: alokasi air baku per pengguna di WS Citarum, RKAP 2026. Situs jasatirta2.co.id tidak bisa diakses dari sini.
5. Cek LAKIP/Laporan Kinerja dan Renstra BP Batam 2025 untuk data produksi dan NRW resmi. Belum diperiksa.
6. Cek status pemanfaatan Bendungan Sei Gong 2026 ke BWS Sumatera IV (sda.pu.go.id/balai/bwssumatera4).
7. Akses tambahan: halaman pengling.bpbatam.go.id (data teknis waduk) perlu diizinkan di pengaturan jaringan sesi agar bisa diverifikasi langsung.
