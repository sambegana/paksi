# Celah tekanan lewat jalur keuangan: aturan & standar untuk kampanye data center (air & listrik)

Disusun 30 Nov 2026 untuk kampanye WALHI (Batam, Jabodetabek, Jatiluhur). Isinya kerangka aturan, bukan daftar transaksi. Transaksi hanya disebut sebagai konteks.

**Label status**
- **terkonfirmasi**: dibaca langsung dari teks primer (PDF resmi, situs regulator atau lembaga). Nomor pasal, ayat dan halaman dikutip dari teks itu.
- **pers**: dari pemberitaan atau sumber sekunder. Teks primernya belum dibaca.
- **belum terverifikasi**: indikasi awal, perlu dicek.
- **tidak ditemukan**: sudah dicari tetapi tidak ada.

Salinan semua PDF primer yang dipakai ada di `/tmp/claude-0/-home-user-paksi/fc24dd4d-2ac7-5d69-a615-eaa8dd749dee/scratchpad/dl-uang/` (folder kerja, bisa terhapus).

---

## 0. Ringkasan untuk perencana kampanye

**Lima celah tekanan terkuat untuk kampanye berfokus air**
1. **Panduan Equator Principles khusus data center (Mei 2026).** Di Tabel 2, ciri proyek **Kategori A** antara lain: pendinginan boros air di wilayah kelangkaan atau cekaman air musiman, ketergantungan pada grid beremisi tinggi, dan fasilitas penunjang air/listrik yang luas. EPFI diminta mengkategorikan dengan pendekatan "risk-averse" sejak awal. DBS, UOB, OCBC, MUFG, SMBC, Mizuho, StanChart dan HSBC semuanya EPFI.
2. **IFC PS1 dan PS3 (dirujuk EP4 untuk Indonesia sebagai *Non-Designated Country*).** PS3 ¶9 mewajibkan proyek pengguna air signifikan memastikan konsumsinya "does not have significant adverse impacts on others", termasuk mengevaluasi lokasi alternatif. Catatan kaki 16 PS1 secara eksplisit menyebut dampak kumulatif "reduction of water flows in a watershed due to multiple withdrawals". Ini cocok untuk klaster Citarum–Jatiluhur dan Batam.
3. **TKBI v3 (OJK, Feb 2026).** Taksonomi Indonesia kini punya kriteria data center (KBLI 63111/63112) dengan **WUE ≤ 2,0 m³/MWh (Hijau)** dan **≤ 2,3 (Transisi)**, ditambah DNSH yang dinyatakan "Relevant" dan aspek sosial yang mensyaratkan **FPIC**. Bank yang melabeli kredit data center sebagai "hijau/transisi" bisa ditantang dengan angka ini. Revisi POJK 51 yang sedang disusun (pers) akan mewajibkan TKBI untuk klasifikasi portofolio.
4. **POJK 51/2017, Lampiran II.** Emiten (DCII, TLKM) dan bank wajib melaporkan "penggunaan energi (antara lain listrik dan air)" dengan perbandingan 3 tahun, serta "mekanisme pengaduan masyarakat serta jumlah pengaduan masyarakat yang diterima dan ditindaklanjuti". Laporan keberlanjutan menjadi alat audit publik. Kelemahannya: sanksinya hanya teguran tertulis (Pasal 13).
5. **ADB ESS3 ¶13 (ESF berlaku sejak 1 Jan 2026).** Standar air paling ketat di antara bank pembangunan: studi neraca air (*water balance*), laporan pemakaian air tahunan, benchmarking, dan offset hanya "as a last resort". Bisa dipakai sebagai patokan "good practice" untuk bank komersial. Mekanisme pengaduan ADB/IFC hanya berlaku jika ada pendanaan ADB/IFC. Untuk data center di Indonesia **belum ditemukan**; di Thailand dan Malaysia sudah ada.

**Celah terbesar**
- Tidak ada taksonomi yang memberi batas air **absolut** atau larangan di DAS yang tertekan. WUE adalah rasio per MWh, jadi fasilitas raksasa tetap lolos. Taksonomi Singapura edisi 2 (Nov 2026) malah **melonggarkan PUE** untuk fasilitas yang hemat air. Narasi TKBI menyebut WUE 2,0 "for data centers in water-stressed areas", tetapi teks TSC-nya berlaku umum tanpa peta atau definisi wilayah cekaman air.
- Tidak ada satu pun dari 12 bank yang ditanya punya **kriteria pembiayaan khusus data center** atau **kebijakan risiko air** yang mengikat. StanChart hanya memasukkan data center ke cakupan pernyataan sikap infrastrukturnya, tanpa kriteria air.
- Bank Indonesia (BCA, Mandiri, BNI, BRI) tidak ditemukan sebagai penanda tangan EP, dan tidak ditemukan punya kebijakan sektor data center. BNI terang-terangan menyebut kredit data center dinilai dari "kelayakan proyek" dan kontrak tenant saja (pers, Kontan 1 Okt 2026).
- **Equator Principles tidak punya mekanisme pengaduan pihak ketiga.** Yang tersedia hanya mekanisme pengaduan di tingkat proyek (Prinsip 6) dan kanal masing-masing bank.
- Belum ditemukan laporan *follow-the-money* khusus pembiayaan data center dari BankTrack, Profundo, Market Forces, TuK atau Fair Finance. Ini peluang untuk mengisi kekosongan.

---

## 1. Taksonomi

### 1.1 Taksonomi untuk Keuangan Berkelanjutan Indonesia (TKBI) Versi 3, OJK
- **Sumber:** *Indonesia Taxonomy for Sustainable Finance (TKBI) Versi 3* (versi Inggris). Halaman OJK: https://ojk.go.id/id/Publikasi/Roadmap-dan-Pedoman/Sektor-Jasa-Keuangan/Keuangan-Berkelanjutan/Pages/TKBI-Versi-3-2026.aspx. PDF: https://ojk.go.id/id/Publikasi/Roadmap-dan-Pedoman/Sektor-Jasa-Keuangan/Keuangan-Berkelanjutan/Documents/Indonesia%20Taxonomy%20for%20Sustainable%20Finance%20%28TKBI%29%20Versi%203.pdf. Terbit 5 Feb 2026 di PTIJK. Pembaruan 31 Mar 2026 memuat "panduan DNSH untuk enabling sector". **Status: terkonfirmasi.**
- **Riwayat:** v1 (2024) berfokus pada energi; v2 (Feb 2025) menambah C&RE, T&S dan sebagian AFF. Pada versi-versi itu data center hanya muncul sebagai jenis bangunan di C&RE. **v3 menambah sektor pendukung Information & Communication (IC)**. (terkonfirmasi)
- **Klasifikasi KBLI** (Annex 3, sektor IC, Bagian E, Tabel 10, ±hlm. 668): KBLI 2017 **63111** (Aktivitas Pengolahan Data) dan **63112** (Aktivitas Hosting dan YBDI) dipetakan ke KBLI 2025 63111/63102, masuk kelompok "Data-driven Solutions, Data Processing, Hosting, and Related Activities". Untuk EO1 tersedia kelas Hijau dan Transisi; EO2–EO4 N/A. (terkonfirmasi)
- **Kriteria Teknis (TSC) "Data Processing, Hosting, and Related Activity"** (Annex 3, sektor IC, Bagian F, hlm. 682–686). Rumusnya: lolos jika memenuhi (1) ATAU (2) ATAU (3), DAN (4), (5), (6) DAN (7). (terkonfirmasi)

| Kriteria | Hijau | Transisi (berlaku s.d. 31 Des 2040) |
|---|---|---|
| (1) Besar >20 MW, desain baru | PUE <1,28 @100% IT; <1,39 @25% IT | <1,35 @100%; <1,46 @25% |
| (1) Besar >20 MW, eksisting (PUE operasional tahunan) | <1,3 | <1,4 |
| (2) Menengah 1–20 MW, desain baru | <1,35 @100%; <1,50 @25% | <1,45 @100%; <1,55 @25% |
| (2) Menengah, eksisting | <1,4 | <1,5 |
| (3) Kecil <1 MW, desain baru | <1,45 @100%; <1,60 @25% | <1,55 @100%; <1,65 @25% |
| (3) Kecil, eksisting | <1,5 | <1,6 |
| (4) Refrigeran | GWP ≤675 ATAU kebocoran <2%/tahun (ISO 5149) | sama |
| (5) Bangunan baru/retrofit | Sertifikasi GBC tingkat lanjut (*advanced*), rujukan silang ke TSC C&RE | Sertifikasi GBC |
| (6) Verifikasi | Pihak ketiga independen, audit minimal tiap 3 tahun | sama, ditambah sertifikasi ulang tiap 3 tahun |
| **(7) Air** | **"The WUE of the data centers should be no more than 2.0 m3/MWh/year."** | **"…no more than 2.3 m3/MWh/year."** |

- **Kriteria air (WUE):** Rasional di D.2 butir 7 (hlm. 665) berbunyi: "a WUE threshold of 2.0 was set for data centers **in water-stressed areas** under the 'Green' classification, while a threshold of 2.3 was set… 'Transition'… given that technologies with low PUE often increase water use in areas with already high water stress." **Ketidaksesuaian:** teks TSC butir (7) tidak memuat kualifikasi "water-stressed areas" dan berlaku untuk semua data center. Definisi atau peta "water-stressed area" **tidak ditemukan** di bagian IC. (terkonfirmasi)
- **Energi terbarukan:** **tidak ada** kriteria porsi energi terbarukan di TSC data center. PPA hanya disebut di rasional sebagai contoh skema. (terkonfirmasi)
- **Sunset:** kelas Transisi berakhir 31 Des 2040 (D.3, hlm. 666). (terkonfirmasi)
- **DNSH:** Annex 5 C.3 (hlm. 749–750) menyatakan DNSH **"Relevant"** untuk "Data Processing, Hosting, and Related Activities", sementara tiga aktivitas IC lain dinyatakan tidak relevan. Annex 5 A.3 (hlm. 738) menetapkan baseline DNSH: harus patuh hukum nasional "or with other international standards—such as the IFC Performance Standards, the World Bank Group's EHS Guidelines, or the Asian Development Bank's Safeguard Policy Statements". Prinsip EO4 (hlm. 736–737) mendefinisikan *significant harm* sebagai "significant inefficiencies in the use of… natural resources". (terkonfirmasi)
- **Aspek Sosial** (Annex 7 A, butir 3, hlm. 756–757): untuk korporasi, "The company has conducted FPIC and documented the process", yaitu hak komunitas untuk "approve or disapprove proposed projects that may affect the land they customarily own, occupy, or use". Klasifikasi juga hanya bisa dicapai bila **semua** aspek sosial terpenuhi (Bagian C.4.a butir 5). (terkonfirmasi)
- **Status hukum:** TKBI masih berupa pedoman (*living document*) yang menurut OJK "ke depan diarahkan menjadi kerangka regulasi sesuai UU Nomor 4 Tahun 2023 (P2SK)" (halaman OJK v3, terkonfirmasi). Rancangan revisi POJK 51/2017 dilaporkan akan mewajibkan TKBI untuk klasifikasi portofolio (**pers**, lihat 3.2).
- **Cara memakai:** tantang bank atau emiten yang mengklaim kredit atau obligasi data center sebagai "hijau/berkelanjutan". Minta bukti PUE dan WUE terverifikasi pihak ketiga, penilaian DNSH (air, merujuk IFC PS3), dan dokumentasi FPIC.

### 1.2 ASEAN Taxonomy for Sustainable Finance Versi 4
- **Sumber:** *ASEAN Taxonomy for Sustainable Finance Version 4*, 6 Nov 2025. https://asean.org/wp-content/uploads/2025/11/ASEAN-Taxonomy-Sustainable-Finance-V4_06Nov25.pdf. **Status: terkonfirmasi.** Versi 3 (Mar/Des 2024) belum memuat ICT; v4 menambah sektor pendukung ICT termasuk ISIC 631. (terkonfirmasi, daftar revisi di Annex 1)
- **Aktivitas 631[001] "Data processing, hosting and related activities; web portals"** (Annex 1, hlm. 414–417). Ambang PUE, GWP, GBC dan verifikasinya **identik dengan TKBI**: Tier 1 (Hijau) dan Tier 2 (Amber T2, berlaku s.d. 31 Des 2040). Kriteria air: Tier 1 **"The WUE of the data centres should be no more than 2.0 m3/MWh/year"**; Tier 2 **≤2.3**. TKBI menyatakan diri mengadaptasi ambang ini dari ATSF v4. (terkonfirmasi)
- **DNSH** (hlm. 417): "EO3 – **Impact on Water Resources – Relevant – Annex 2, Section 4.3**". Bunyi Annex 2 s.4.3 (hlm. 465): sebelum aktivitas yang berdampak material terhadap air dimulai, wajib "Ensure an EIA or an ESIA has been completed in accordance with the national requirements… or other international standards – such as the IFC Performance Standards…"; "Identify and manage environmental detrimental risks… related to water quality and/or water consumption"; "Ensure all relevant management plans such as Water Quality Protection and Conservation Management Plans are developed **in consultation with relevant stakeholders**"; dan memantau efektivitas mitigasi. (terkonfirmasi)
- Ambang kuantitatif khusus wilayah cekaman air: **tidak ditemukan**.

### 1.3 Singapore-Asia Taxonomy (SG-Asia), Edisi Kedua (11 Nov 2026)
- **Sumber:** SSFA (didukung MAS). *Singapore-Asia Taxonomy for Sustainable Finance – Second Edition*. https://www.ssfa.org.sg/wp-content/uploads/2026/11/Singapore-Asia-Taxonomy-Second-Edition-11-November-2026.pdf. Halaman induk: https://www.ssfa.org.sg/ssfa-resources/sg-asia-taxonomy/. **Status: terkonfirmasi** (aktivitas 7.1, hlm. 50–51 PDF).
- **Aktivitas 7.1 "Data processing, storage, transmission, and management" (ISIC 6311), 2026 Edition**
  - **Hijau, di luar Singapura (baru atau eksisting):** "Average annual PUE no greater than **1.4 – 0.0545 x WUE**", "Where annual average WUE may be no greater than **2.2**". Tabel 16: WUE 0 → PUE 1,400; WUE 1,0 → 1,346; WUE 2,2 → 1,280. GWP refrigeran ≤675 untuk fasilitas yang beroperasi sebelum 1 Jan 2028 dan **≤150** sesudahnya. Kebocoran <2% (ISO 5149). Konstruksi baru wajib memenuhi Green Building Criteria (aktivitas 3.1).
  - **Hijau, di Singapura:** mengikuti BCA-IMDA Green Mark for Data Centres tingkat Platinum.
  - **Amber (fasilitas eksisting), di luar Singapura:** "PUE no greater than **1.45 - 0.04545 x WUE**", "WUE… no greater than **2.3**" (Tabel 17). Retrofit harus berada di "clear pathway to achieve compliance with green criteria by **1 January 2030**".
  - Catatan kaki 12: rumus PUE–WUE "recognise the trade-off between energy and water efficiency, subject to maximum PUE thresholds of 1.40/1.45 and maximum WUE thresholds of 2.2/2.3".
  - Teks pengantar: "data centres located in water-constrained circumstances" boleh memenuhi "slightly less stringent PUE". Artinya **kriteria air dipakai untuk melonggarkan PUE**, bukan untuk membatasi lokasi di wilayah tertekan.
- **Edisi 2023** (https://www.mas.gov.sg/-/media/mas-media-library/development/sustainable-finance/singaporeasia-taxonomy-updated.pdf, hlm. 50–51). Hijau di luar Singapura: "WUE of the new data centres should be no more than 2.1 if the project starts before 2025, 2.0 if the project starts after 2025". Amber (retrofit): WUE ≤2,3 dengan jalur menuju 2,0 pada 2030. PUE mengikuti Green Mark Platinum (1,35 @100% … 1,50 @25%). (terkonfirmasi; sudah digantikan edisi 2026)
- **DNSH:** edisi 2026 menyatakan "DNSH is currently best practice disclosure in its early implementation phase", jadi belum menjadi syarat kelayakan. (terkonfirmasi, bagian pengantar)
- Pernyataan SG-Asia tentang taksonomi lain (hlm. 50): TKBI v3 "introduced a dedicated ICT enabling sector… that broadly align with ASEAN Taxonomy Version 4". Climate Bonds Taxonomy "does not currently provide dedicated sector criteria for data centres". (terkonfirmasi)

### 1.4 EU Taxonomy, Aktivitas 8.1 "Data processing, hosting and related activities"
- **Sumber:** Commission Delegated Regulation (EU) 2021/2139 (Climate Delegated Act), Annex I §8.1 (mitigasi). Teks OJ L 442, 9.12.2021, diunduh dari Cellar Publications Office: http://publications.europa.eu/resource/cellar/fb7cb8f7-58c1-11ec-91ac-01aa75ed71a1.0006.03/DOC_1 (EUR-Lex: https://eur-lex.europa.eu/eli/reg_del/2021/2139/oj). **Status: terkonfirmasi** untuk teks 2021. Amandemen 2023 dan omnibus penyederhanaan 2025/2026 **belum dicek** khusus untuk §8.1.
- **Kontribusi substansial:** (1) "implemented all relevant practices listed as 'expected practices' in the most recent version of the **European Code of Conduct on Data Centre Energy Efficiency**, or in CEN-CENELEC document CLC TR50600-99-1… verified by an independent third-party and audited at least every three years"; (2) penjelasan bila suatu praktik tidak relevan; (3) "GWP of refrigerants… does not exceed 675". Ini **transitional activity** (Pasal 10(2) Reg. 2020/852). Tidak ada ambang PUE numerik. (terkonfirmasi)
- **DNSH (3) air:** "The activity complies with the criteria set out in **Appendix B**". Appendix B mensyaratkan risiko degradasi "related to preserving water quality and **avoiding water stress** are identified and addressed… [dengan] a water use and protection management plan… in consultation with relevant stakeholders". Untuk **negara ketiga**: rencana pengelolaan air yang memastikan dampak terhadap status badan air dinilai, kemerosotan dihindari atau, jika tak mungkin, "justified by the lack of better environmental alternatives…" dan semua langkah mitigasi praktis diambil. DNSH (4) ekonomi sirkular: Ecodesign, RoHS, rencana pengelolaan limbah. (5) dan (6): N/A. (terkonfirmasi)
- **Terkait:** EU Energy Efficiency Directive dan skema pemeringkatan data center (Delegated Reg. 2024/1364: wajib lapor PUE/WUE untuk fasilitas ≥500 kW di UE). Dokumen Dewan UE 2026 (ST-13444-2026-ADD-1) tampaknya memetakan PUE ke kelas energi A–G. **belum terverifikasi.** Hanya berlaku di UE, tetapi berguna sebagai patokan.

### 1.5 Climate Bonds Initiative (CBI)
- Daftar 26 kriteria sektor di laman resmi (https://www.climatebonds.net/our-expertise/climate-bonds-standard-and-certification-scheme/sector-criteria) **tidak memuat ICT atau data center**. Kriteria Buildings bisa dipakai untuk gedungnya. (terkonfirmasi lewat laman; dikonfirmasi silang oleh SG-Asia edisi 2, hlm. 50)
- CBI adalah anggota pendiri **Green Data Centres Coalition** (diluncurkan 22 Apr 2026 bersama WorldGBC, USGBC, GRESB, BRE dan lain-lain), yang akan menyusun kriteria energi, karbon, **air**, limbah, keanekaragaman hayati dan dampak komunitas untuk obligasi dan pinjaman hijau. Belum ada jadwal. https://worldgbc.org/article/green-data-centres-coalition/ (**pers/laman koalisi**)
- **Peluang:** kriteria air koalisi ini belum ditulis. WALHI bisa mengirim masukan soal batas absolut dan lokasi DAS yang tertekan.

### 1.6 Perbandingan dan jawaban "adakah kriteria air untuk wilayah cekaman air?"

| Taksonomi | Kriteria air data center | Khusus wilayah water-stressed? |
|---|---|---|
| TKBI v3 | WUE ≤2,0 (Hijau) / ≤2,3 (Transisi); DNSH relevan | Hanya di narasi rasional; **TSC tidak membedakan**, tanpa definisi wilayah |
| ASEAN v4 | WUE ≤2,0 / ≤2,3; DNSH "Impact on Water Resources" wajib ESIA dan rencana air dengan konsultasi | **Tidak** |
| SG-Asia 2026 | WUE ≤2,2 (Hijau) / ≤2,3 (Amber), dikaitkan rumus PUE | Disebut "water-constrained", tetapi justru **melonggarkan PUE** |
| EU 8.1 | DNSH Appendix B: kelola risiko "avoiding water stress" dan rencana air | Kualitatif, tanpa angka |
| CBI | Tidak ada kriteria data center | — |

**Kesimpulan:** belum ada taksonomi yang melarang atau membatasi data center berpendingin air di DAS yang tertekan, atau memberi batas volume absolut. Ini celah yang bisa diangkat sebagai tuntutan ke OJK (revisi TKBI) dan ke Green Data Centres Coalition.

### 1.7 Instrumen pendukung (bukan taksonomi)
- **ASEAN Guide for Sustainable Data Centre Development** (Des 2025). https://asean.org/wp-content/uploads/2026/01/2.-ASEAN-Guide-for-Sustainable-Data-Centre-Development_Dec-2025-Final.pdf. Mengusulkan registri KPI tingkat ASEAN (PUE, WUE, porsi energi terbarukan), menyelaraskan kelayakan pembiayaan hijau dengan ASEAN Taxonomy, "siting guidance for water-stressed basins", serta mengutip Planet Tracker bahwa "a majority of data centres in Asia are located in areas of 'high water stress'". (terkonfirmasi, dokumen panduan, tidak mengikat)

---

## 2. Standar pemberi pinjaman dan investor

### 2.1 Equator Principles 4 (EP4, Juli 2020)
- **Sumber:** https://equator-principles.com/app/uploads/The-Equator-Principles_EP4_July2020.pdf. **Status: terkonfirmasi.**
- **Cakupan (Scope, hlm. 5):** (1) jasa penasihat Project Finance dan (2) Project Finance dengan biaya modal proyek **≥US$10 juta**; (3) **Project-Related Corporate Loans** jika mayoritas pinjaman terkait proyek yang dikendalikan klien, total pinjaman dan komitmen masing-masing EPFI masing-masing **≥US$50 juta**, dan tenor ≥2 tahun; (4) bridge loan; (5) refinancing atau akuisisi proyek yang sebelumnya dibiayai dengan EP. Ekspansi atau upgrade proyek eksisting juga tercakup. Kredit korporat umum (misalnya fasilitas *capex* korporat tanpa proyek spesifik) bisa **lolos** dari EP.
- **Kategori (Prinsip 1):** A = "significant adverse… diverse, irreversible or unprecedented"; B = "limited… site-specific, largely reversible"; C = minimal.
- **Prinsip 2:** ESIA. *Climate Change Risk Assessment* wajib untuk semua proyek Kategori A dan, "as appropriate", Kategori B (risiko fisik TCFD), **serta untuk semua proyek dengan emisi Scope 1+2 >100.000 tCO2e/tahun**, termasuk analisis alternatif rendah emisi.
  - *Estimasi ilustratif (bukan data):* 20 MW IT × PUE 1,4 × 8.760 jam ≈ 245 GWh/tahun. Dengan faktor emisi grid ±0,8 tCO2/MWh (angka resmi ESDM untuk grid Jawa-Bali perlu dicek), hasilnya ≈196.000 tCO2e. Artinya data center belasan MW di grid batubara kemungkinan melewati ambang ini.
- **Prinsip 3, Indonesia = *Non-Designated Country*.** Daftar *Designated Countries* (34 negara OECD berpendapatan tinggi) tidak memuat Indonesia (laman EP, per 1 Okt 2026). Akibatnya: "compliance with the applicable **IFC Performance Standards**… and the World Bank Group **EHS Guidelines**" wajib, tidak cukup hanya patuh hukum Indonesia. (terkonfirmasi)
- **Exhibit II** (daftar isu ilustratif ESIA), butir **11: "water usage, water intensity, water source"**; butir 13: risiko fisik iklim dan "viability of Project operations under changing weather patterns". (terkonfirmasi)
- **Prinsip 5 dan 6:** pelibatan pemangku kepentingan dan **mekanisme pengaduan tingkat proyek** untuk Kategori A dan, bila perlu, B. Mekanisme itu harus "should not impede access to judicial or administrative remedies". (terkonfirmasi)
- **Prinsip 7:** *Independent Environmental and Social Consultant* (IESC) untuk Kategori A dan, bila perlu, B.
- **Prinsip 10:** ringkasan ESIA wajib "accessible and available online"; pelaporan emisi GHG tahunan untuk proyek >100.000 tCO2e; EPFI melaporkan nama proyek Project Finance (Annex B) "subject to obtaining client consent". (terkonfirmasi)
- **Tata kelola:** sejak 1 Jan 2024 Equator Principles Association digantikan struktur hukum baru (Equator Principles Limited). Beberapa bank AS (JPMorgan, Citi, BofA, Wells Fargo) keluar pada 2024. Laman EP menyebut 126 penanda tangan. (**pers/laman EP**)

### 2.2 Panduan EP khusus data center (Mei 2026), celah terkuat
- **Sumber:** *Guidance to Support Effective Application of the Equator Principles for Data Centre Projects*, Mei 2026 (disusun Arup untuk Equator Principles Limited). https://equator-principles.com/app/uploads/Guidance_Application-of-the-EPs-for-Data-Centre-Projects_May-2026.pdf. **Status: terkonfirmasi.** Panduan ini tidak menciptakan kewajiban baru, tetapi menjadi tafsir resmi EP.
- **§2.4 Fasilitas Penunjang (*Associated Facilities*), hlm. 11–14:** "significant E&S risks increasingly arise in off-site facilities, especially related to power generation, transmission infrastructure, **water supply and treatment**… these external systems can present more material impacts than the data centre itself." Infrastruktur air seperti "New or expanded municipal or private water mains", ekspansi IPAL dan pipa air baku "can constitute Associated Facilities under the EPs… even where they are owned by utilities or municipalities". Pembangkit gas *behind-the-meter* juga dapat menjadi fasilitas penunjang.
- **§3.5 Air, hlm. 21:** "In water‑stressed contexts, these requirements could contribute to site‑specific E&S risks for surrounding communities, such as **competition for water resources**." Pertanyaan panduan untuk EPFI antara lain: apakah kelangkaan air "within the region and local catchment area" sudah dinilai, berapa WUE tahunan dan puncak, apakah sumber non-potable sudah dikaji, dan apakah dampak air limbah sudah dievaluasi. Praktik terbaik: "Before finalising the site location, assess local water availability".
- **§3.7 Komunitas, hlm. 23:** data center "may exert indirect and **cumulative pressures on land, energy, and water systems**". EPFI diminta memahami apakah sudah ada atau mungkin muncul penolakan publik dan bagaimana penanganannya.
- **§4.4 Kategorisasi, hlm. 28–29:** "it is anticipated that the potential for adverse E&S risks and impacts may be significant, and as such, the categorisation process should be undertaken with a **risk‑averse initial approach**". **Tabel 2, ciri Kategori A:** "Employing **water intensive cooling technologies in regions experiencing water scarcity or seasonal water stress** conditions"; "Relying on grid electricity with **high carbon intensity**"; "Requiring extensive associated facilities… water supply"; "Demonstrating PUE, WUE or CUE performance levels that may indicate elevated resource consumption"; "New on‑site baseload (fossil‑fuel) power generation". Ciri Kategori C mensyaratkan, antara lain, "not creating additional water demand pressures on users" dan grid rendah karbon.
- **§4.5:** Kategori A dan B berisiko tinggi "will typically require a comprehensive ESIA and specialised studies such as climate risk analysis, or **water stress assessments**".
- **§4.6:** bahkan di *Designated Countries*, hukum nasional "may not ensure" kecukupan. Untuk Indonesia (*non-designated*), IFC PS berlaku penuh.
- **Studi kasus B.2 (Kategori A), hlm. 37–38:** kampus hyperscale di "water‑stressed, semi‑arid region" diklasifikasikan Kategori A. PS3 dan PS4 dinyatakan berlaku "given the proposed water‑intensive cooling system… requiring further assessment of potential impacts on water consumption, communities and ecosystem services (water supply)". Tindakan kunci: strategi air, mitigasi dampak ke komunitas, dan "a robust grievance mechanism, specifically addressing **water use in a water‑stressed area**".
- **Cara memakai:** kirim surat ke EPFI (DBS, UOB, OCBC, MUFG, SMBC, Mizuho, StanChart, HSBC) yang membiayai proyek di Batam, Bekasi/Karawang atau Purwakarta. Tanyakan kategori EP yang ditetapkan, apakah ada *water stress assessment*, dan apakah pipa air/IPAL serta gardu induk diperlakukan sebagai fasilitas penunjang.

### 2.3 IFC Performance Standards (2012)
- **Sumber:** https://www.ifc.org/content/dam/ifc/doc/2010/2012-ifc-performance-standards-en.pdf. **Status: terkonfirmasi.**
- **PS1 ¶8 (area of influence):** mencakup "Associated facilities… that would not have been constructed or expanded if the project did not exist and without which the project would not be viable" (catatan kaki 15: "captive power plants or transmission lines, pipelines, **utilities**") serta "**Cumulative impacts** that result from the incremental impact… from other existing, planned or reasonably defined developments". Catatan kaki 16 memberi contoh: "**reduction of water flows in a watershed due to multiple withdrawals**". Catatan kaki 13: area pengaruh mencakup "the immediate airshed and **watershed**". Catatan kaki 11: ESIA untuk proyek greenfield besar "including an examination of alternatives".
- **PS1 ¶35:** mekanisme pengaduan untuk *Affected Communities*, "at no cost and without retribution… should not impede access to judicial or administrative remedies".
- **PS3 ¶8:** kuantifikasi GHG tahunan untuk proyek >25.000 tCO2e/tahun, termasuk emisi tidak langsung dari listrik yang dibeli.
- **PS3 ¶9 (Water Consumption):** "When the project is a potentially significant consumer of water… the client shall adopt measures that avoid or reduce water usage so that the project's water consumption **does not have significant adverse impacts on others**. These measures include… additional technically feasible water conservation measures…, the use of alternative water supplies, water consumption offsets to reduce total demand for water resources **to within the available supply**, and **evaluation of alternative project locations**."
- **PS4 ¶8 (Ecosystem Services):** "The diminution or degradation of natural resources, such as adverse impacts on the **quality, quantity, and availability of freshwater**, may result in health-related risks and impacts… Adverse impacts should be avoided", dengan mitigasi sesuai PS6 ¶24–25.
- **PS5** (pembebasan lahan dan pemukiman kembali): berlaku bila ada pengadaan lahan atau pembatasan akses. Paragraf spesifik tidak dikutip dalam riset ini.
- **WBG General EHS Guidelines (2007), §1.4 "Water Conservation"**: https://www.ifc.org/content/dam/ifc/doc/2000/2007-general-ehs-guidelines-en.pdf (terkonfirmasi judul bagian). Pedoman EHS khusus data center: **tidak ditemukan**.
- **Preseden kategorisasi IFC:** *Evolution Data Centres Thailand* (proyek 48198, pinjaman hingga US$150 juta, 52 MW Bangkok) dikategorikan **B**. Aspek kuncinya antara lain "energy and water use and cooling systems efficiency". https://disclosures.ifc.org/project-detail/SII/48198/evolution-dc-th (terkonfirmasi lewat ringkasan laman pengungkapan). Ini argumen tandingan: proyek di DAS tertekan dengan dampak kumulatif seharusnya masuk Kategori A, sesuai panduan EP 2026.

### 2.4 ADB Environmental and Social Framework (ESF)
- **Sumber:** ESF disetujui 22 Nov 2024 dan berlaku **1 Jan 2026**, menggantikan SPS 2009 untuk proyek yang konsep notanya disetujui setelah tanggal itu. Kumpulan lengkap: https://www.adb.org/sites/default/files/linked-documents/esf-complete-set.pdf. Laman: https://www.adb.org/who-we-are/environmental-social-requirements/environmental-social-standards. **Status: terkonfirmasi.**
- **ESS3 ¶13 (Water Consumption, hlm. 63–64):** bila proyek "is a potentially significant user of water or will have potentially significant adverse impacts on water quality and/or availability to communities, other users, and the environment", peminjam wajib (i) menghindari atau meminimalkan konsumsi agar tidak berdampak merugikan signifikan; (ii) meningkatkan efisiensi, termasuk *water reuse*; (iii) "conduct as applicable **water balance studies or mathematical modeling**"; (iv) "assess annual water use or intensity… submit **annual monitoring reports** on project water use, and develop… a continuous improvement plan"; (v) "benchmark project operations to applicable standards for water use efficiency"; (vi) "**only as a last resort**, implement water consumption offsets". Lebih ketat daripada IFC PS3 ¶9.
- **ESS3 ¶12 (Energy Use):** untuk pengguna energi signifikan, mempertimbangkan "reuse of waste energy… or the use of renewable energy".
- **ESS4 ¶26 (Ecosystem Services):** dampak terhadap jasa ekosistem penyedia dan pengatur harus dihindari; bila tidak bisa, dimitigasi.
- **ESS4 (bagian keselamatan bendungan), ¶8–9:** proyek yang "relies or may rely on the performance of an **existing dam**", termasuk "water supply systems that draw directly from a reservoir controlled by an existing dam", wajib menunjuk ahli bendungan independen untuk menilai keselamatan bendungan. Relevan secara teoretis untuk pasokan dari Jatiluhur bila ada pendanaan ADB. (terkonfirmasi teks; penerapannya ke data center adalah tafsir)
- **ESS9 (perubahan iklim):** estimasi GHG ex-ante dan pemantauan tahunan di atas ambang yang ditetapkan ADB.
- **Preseden ADB di data center:** pembiayaan proyek data center pertama (GSA, Thailand, 25,6 MW, 2025) dan sukuk data center MYR 300 juta (Sime Darby Property, Malaysia). https://www.adb.org/news/adb-commits-myr-300-million-malaysia-first-data-center-sukuk (**pers/rilis ADB, belum dibaca**). Pendanaan ADB untuk data center di Indonesia **tidak ditemukan**.

### 2.5 Mekanisme pengaduan: cara LSM mengajukan
- **IFC/MIGA – CAO** (CAO Policy 2021). https://documents1.worldbank.org/curated/en/889191625065397617/pdf/IFC-MIGA-Independent-Accountability-Mechanism-CAO-Policy.pdf. **terkonfirmasi**
  - ¶30: "Any individual or group, or **representative they authorize** to act on their behalf, who believes they are or may be harmed by a Project or Sub-Project may lodge a complaint". LSM bisa mewakili dengan kuasa dari warga.
  - ¶31: tertulis, "in any language", boleh elektronik, dan kerahasiaan identitas bisa diminta. ¶33: tidak ada syarat formal.
  - ¶37: layak bila terkait *Active Project*, isu lingkungan atau sosial, dan pengadu terdampak atau berpotensi terdampak.
  - ¶41(a): pengaduan atas **sub-proyek lembaga keuangan** (misalnya bank yang mendapat ekuitas atau pinjaman umum dari IFC lalu membiayai data center) dimungkinkan bila ada "material link". Perlu dicek apakah IFC memegang eksposur di bank Indonesia yang membiayai data center (**belum terverifikasi**).
  - Pengaduan hingga 15 bulan setelah IFC keluar dari proyek hanya dalam keadaan luar biasa (rilis CAO, **pers**). World Bank sedang melakukan *targeted review* atas CAO Policy (2026) (**pers**).
  - Saat ini **tidak ditemukan** proyek data center IFC di Indonesia. IFC punya pinjaman broadband ke Linknet (2026) dan proyek data center di Thailand dan Filipina.
- **ADB Accountability Mechanism** (AM Policy 2012). https://www.adb.org/who-we-are/accountability-mechanism/how-file-complaint. **terkonfirmasi (laman)**
  - Yang boleh mengajukan: "any group of **two or more people** who live in the country where the ADB-assisted project is located… directly, materially, and adversely affected"; "a duly authorized local representative"; perwakilan non-lokal hanya dalam keadaan luar biasa.
  - Pengadu harus lebih dulu menghubungi departemen operasi ADB, baru kemudian *Complaint Receiving Officer*. Pilihan jalur: *problem solving* (SPF) atau *compliance review* (CRP).
  - Bahasa: bahasa resmi atau nasional negara anggota, sehingga **Bahasa Indonesia bisa dipakai**.
- **Equator Principles:** tidak ada mekanisme pengaduan pihak ketiga terhadap EPFI di tingkat EP (**tidak ditemukan** di teks EP4 maupun laman EP). Jalur yang tersedia: (a) mekanisme pengaduan proyek (Prinsip 6), (b) kanal pengaduan atau *stakeholder* masing-masing bank, (c) laporan publik EPFI (Prinsip 10), (d) eskalasi ke regulator dan pemegang saham bank.
- **OJK:** belum ada mekanisme pengaduan publik khusus implementasi ESG. TuK Indonesia menuntut ini dalam masukan RPOJK (Mei 2026) (**pers/rilis TuK**). Kanal yang ada adalah pengaduan konsumen OJK, yang bukan untuk dampak lingkungan.

---

## 3. Regulasi keuangan Indonesia

### 3.1 POJK 51/POJK.03/2017 tentang Penerapan Keuangan Berkelanjutan
- **Sumber:** https://www.ojk.go.id/id/regulasi/Pages/Penerapan-Keuangan-Berkelanjutan-bagi-Lembaga-Jasa-Keuangan%2C-Emiten%2C-dan-Perusahaan-Publik.aspx. Batang tubuh dan Lampiran II diunduh dari laman tersebut. **Status: terkonfirmasi.**
- **Pasal 2 ayat (1):** "LJK, Emiten, dan Perusahaan Publik wajib menerapkan Keuangan Berkelanjutan". **Ayat (2)** memuat prinsip, antara lain "c. prinsip pengelolaan risiko sosial dan Lingkungan Hidup".
- **Pasal 3:** jadwal berlaku. Bank BUKU 3, BUKU 4 dan bank asing sejak 1 Jan 2019; emiten selain aset kecil dan menengah serta perusahaan publik sejak 1 Jan 2020.
- **Pasal 4:** LJK wajib menyusun **Rencana Aksi Keuangan Berkelanjutan (RAKB)** setiap tahun, disusun Direksi dan disetujui Dewan Komisaris. **Pasal 5:** wajib melaksanakannya "secara efektif". **Pasal 7:** RAKB memuat pengembangan produk berkelanjutan dan "penyesuaian organisasi, manajemen risiko… SOP".
- **Pasal 10:** LJK, emiten dan perusahaan publik wajib menyusun **Laporan Keberlanjutan** dengan format Lampiran II (ayat 8), disampaikan paling lambat 30 April jika terpisah dari laporan tahunan. **Pasal 12:** wajib dipublikasikan di situs web paling lambat 30 April.
- **Pasal 13 (sanksi):** pelanggaran Pasal 2(1), 3–7, 8(1), 10 dan/atau 12 dikenai "sanksi administratif berupa **teguran atau peringatan tertulis**". Untuk emiten non-LJK: Pasal 2(1), 10 dan 12. Sanksinya lemah.
- **Lampiran II (isi Laporan Keberlanjutan):**
  - **II.A.2.b.1:** ikhtisar kinerja 3 tahun, aspek lingkungan: "**penggunaan energi (antara lain listrik dan air)**".
  - **II.A.6.c.3:** kinerja sosial, bagian "Masyarakat": "a) informasi kegiatan atau wilayah operasional yang menghasilkan dampak positif dan dampak negatif terhadap masyarakat sekitar"; "b) **mekanisme pengaduan masyarakat serta jumlah pengaduan masyarakat yang diterima dan ditindaklanjuti**".
  - **II.A.6.d:** kinerja lingkungan semua pelapor: biaya lingkungan, material, "jumlah dan intensitas energi yang digunakan" dan "penggunaan sumber energi terbarukan".
  - **II.A.6.e:** untuk pelapor yang "proses bisnisnya berkaitan langsung dengan Lingkungan Hidup": dampak terhadap "daya dukung ekosistem", emisi, limbah, dan "**jumlah dan materi pengaduan Lingkungan Hidup yang diterima dan diselesaikan**".
- **Cara memakai:** periksa Laporan Keberlanjutan DCII, TLKM dan bank pembiaya. Apakah konsumsi air dilaporkan, apakah pengaduan warga dicatat? Pengaduan resmi warga ke perusahaan otomatis menjadi data yang wajib dilaporkan.

### 3.2 Revisi POJK 51/2017 (RPOJK Keuangan Berkelanjutan 2026)
- OJK menggelar konsultasi publik atas perubahan POJK 51/2017 pada Februari 2026 (batas masukan sekitar 13 Mar 2026). Menurut pemberitaan, isinya: adopsi IFRS S1/S2, **kewajiban TKBI untuk klasifikasi portofolio**, dan **assurance independen bertahap**. Ditargetkan terbit 2026 dan berlaku bertahap mulai 2027. Pemberitaan Oktober 2026 masih menyebutnya rancangan. **Status: pers** (laman OJK https://keuanganberkelanjutan.ojk.go.id/keuanganberkelanjutan/ArticleList/View/2049/... tidak bisa diakses saat riset; analisis ICSP https://institute-csp.org/media/icsp-member-articles/transformasi-regulasi-keuangan-berkelanjutan-di-indonesia-perluasan-kerangka-esg-melalui-integrasi-pilar-ifrs-s2-dalam-rpojk-2026/; berita Republika dan Kompas).
- TuK Indonesia mengirim masukan pada 21 Mei 2026: prinsip HAM yang mengikat, partisipasi publik dalam verifikasi laporan keberlanjutan, dan mekanisme pengaduan publik. https://www.tuk.or.id/en/2026/05/tuk-indonesia-urges-stronger-human-rights-protection-in-sustainable-finance-rule-revision/ (**pers/rilis**)
- **Peluang:** sebelum POJK baru ditetapkan, desak agar (a) WUE dan konsumsi air absolut per lokasi masuk metrik wajib, (b) klaim TKBI untuk data center wajib di-*assure*, dan (c) ada kanal pengaduan publik.

### 3.3 Obligasi hijau: POJK 18 Tahun 2023 (mencabut POJK 60/POJK.04/2017)
- **Sumber:** https://ojk.go.id/id/regulasi/Pages/Penerbitan-dan-Persyaratan-Efek-Bersifat-Utang-dan-Sukuk-Berlandaskan-Keberlanjutan-POJK-18-Tahun-2023.aspx. **Status: terkonfirmasi.**
- **Pasal 6(1):** dana hasil EBUS Lingkungan "seluruhnya hanya dapat digunakan" untuk KUBL (Kegiatan Usaha Berwawasan Lingkungan). **Pasal 8:** daftar KUBL, antara lain "b. efisiensi energi", "g. pengelolaan air dan air limbah yang berkelanjutan", "j. bangunan berwawasan lingkungan yang memenuhi standar atau sertifikasi yang diakui", "k. … berwawasan lingkungan lainnya". **Tidak ada kategori atau kriteria khusus data center.**
- **Pasal 10 huruf b:** penerbit wajib menetapkan "proses dan metode… untuk mengidentifikasi dan mengelola risiko lingkungan dan risiko sosial yang berpotensi material".
- **Pasal 22 dan 24:** reviu oleh Penyedia Reviu Eksternal. Jika kegiatan "tidak lagi memenuhi persyaratan sebagai KUBL", penerbit wajib menyusun rencana tindak (disampaikan ke OJK dalam 14 hari kerja) dan melaksanakannya paling lama 1 tahun.
- **Pasal 52:** sanksi administratif.
- Kata "taksonomi" **tidak ditemukan** dalam teks POJK 18/2023, sehingga TKBI belum menjadi syarat obligasi hijau.

### 3.4 Risiko iklim: OJK Climate Risk Management & Scenario Analysis (CRMS) 2024
- Enam buku panduan untuk perbankan (Maret 2024) mencakup tata kelola, strategi, manajemen risiko dan *stress test* dengan skenario NGFS; risiko fisik akut dan kronis, termasuk kekeringan. https://ojk.go.id/id/Publikasi/Roadmap-dan-Pedoman/Perbankan/Pages/Climate-Risk-Management-&-Scenario-Analysis-(CRMS)-2024.aspx. **terkonfirmasi (Buku 1).** Statusnya panduan. Kriteria sektor data center atau risiko air debitur yang spesifik **tidak ditemukan**. Data center hanya disebut sebagai aset operasional bank sendiri.

### 3.5 Standar pengungkapan keberlanjutan (PSPK 1 dan PSPK 2, DSK IAI)
- PSPK 1 (umum) dan PSPK 2 (iklim) mengadopsi IFRS S1/S2, disahkan 1 Jul 2025 dan **berlaku efektif 1 Jan 2027**. https://web.iaiglobal.or.id/Berita-IAI/detail/indonesia_launches_sustainability_disclosure_standards_based_on_ifrs_s1_and_s2 (**pers/rilis IAI, belum dibaca penuh**). Relevan untuk emiten: pengungkapan risiko fisik iklim yang material, termasuk ketersediaan air bagi operasi data center.

### 3.6 Emiten operator data center (DCII, TLKM) dan aturan bursa
- POJK 51/2017 Pasal 2, 10, 12 dan Lampiran II berlaku untuk keduanya sebagai emiten. (terkonfirmasi, lihat 3.1)
- Keterbukaan informasi material: POJK 31/POJK.04/2015, yang sebagian dicabut atau diubah POJK 45/2024 (**belum terverifikasi**). Fasilitas kredit besar (misalnya BCA Rp17 triliun ke DCII, 30 Apr 2026, **pers**) diumumkan lewat keterbukaan informasi IDX, sehingga IDXnet menjadi sumber *follow-the-money*.
- Telkom juga tercatat di NYSE (ADR). Implikasi pengungkapan risiko (20-F): **belum terverifikasi**.
- Panduan OJK 2025–2026 yang khusus menyebut data center selain TKBI v3: **tidak ditemukan**.
- Konteks regulasi air non-keuangan: izin penggunaan sumber daya air lewat Permen PUPR 2/2024 (dikutip IESR, **pers**).

---

## 4. Kebijakan bank

**Temuan inti:** dari 12 bank, **tidak ada** yang menerbitkan kriteria pembiayaan khusus data center atau kebijakan risiko air yang mengikat. Satu-satunya yang menyebut "data centres" dalam kebijakan risiko E&S adalah **Standard Chartered**, dan hanya sebagai cakupan.

| Bank | EPFI? | Kebijakan sektor yang bisa mencakup data center | Kriteria air | Kriteria khusus data center | Sumber & status |
|---|---|---|---|---|---|
| **DBS** | Ya (bank Asia Tenggara pertama yang mengadopsi EP; **pers**) | *Responsible Financing* (Mar 2025): sembilan pedoman sektor; Real Estate mencakup bangunan industri dan logistik, tetapi tidak menyebut data center | Real Estate: "conserving water resources" dianjurkan, tetapi "not compulsory" | Tidak ditemukan. Istilah "data centre" tidak ada di *Sustainable Finance and Taxonomy Framework* | https://www.dbs.com/iwov-resources/images/sustainability/pdf/DBS%20Bank%20Our%20Approach%20to%20Responsible%20Financing%20Mar%202025.pdf; https://www.dbs.com.sg/corporate/pdf/Sustainable-Finance-and-Taxonomy-Framework.pdf (terkonfirmasi) |
| **OCBC** | Ya (adopsi 2020; prosedur implementasi EP 2021) | Lima kebijakan sektor, termasuk "Real Estate, Infrastructure and Transport" (cakupan data center tidak dinyatakan) | Hanya "water stewardship" sebagai pertimbangan penilaian ESG | Tidak ditemukan. *Sustainability Bond Framework* Jul 2025 merujuk SG-Asia 2023, tanpa istilah "data centre" | https://www.ocbc.com/group/sustainability/net-zero-future/responsible-financing-framework (laman); kerangka obligasi (terkonfirmasi) |
| **UOB** | Ya (20 Agu 2021) | Sembilan kebijakan sektor, termasuk Infrastructure (cakupan data center tidak dinyatakan) | Hanya larangan tanpa langkah mitigasi "air, soil and water pollution" | Tidak ditemukan. Dokumen kerangka 2025 hanya mengklaim telah "enabled the development of 20 green data centres" | https://uob.com.sg/sustainability/sustainable-banking/financing/responsible-financing.page; https://uobgroup.com/web-resources/uobgroup/pdf/newsroom/2025/sustainable-financing-frameworks.pdf (terkonfirmasi) |
| **Standard Chartered** | Ya (sejak 2003) | ***Infrastructure & Transport Position Statement* (berlaku Okt 2024): cakupan eksplisit "energy and telecommunications infrastructure (including… data centres…)"**. Klien "expected to" mengikuti IFC EHS Industry Sector Guidelines; "encouraged" ISO/IEC 27000, LEED/BREEAM/EDGE | Tidak ada kriteria air. *Nature Position Statement* hanya melarang dampak ke Ramsar, World Heritage, HCV/HCS | Hanya cakupan, tanpa ambang | https://www.sc.com/en/uploads/sites/66/content/docs/infrastructure-transport-position-statement.pdf; https://www.sc.com/en/uploads/sites/66/content/docs/nature-position-statement.pdf (terkonfirmasi) |
| **HSBC** | Ya | *Sustainability Risk Policies Framework* (Nov 2025): energi, batubara termal, komoditas pertanian, kehutanan, tambang dan logam, kimia, plus kebijakan lintas sektor *project-related financing* | Pernah punya kebijakan *Freshwater Infrastructure* (sejak 2005, untuk bendungan dan infrastruktur air); status sekarang tidak jelas dan tidak tercantum di daftar 2025 | Tidak ditemukan | https://www.hsbc.com/who-we-are/esg-and-responsible-business/managing-risk/sustainability-risk (**pers/ringkasan**); salinan BankTrack (belum terverifikasi tanggalnya) |
| **MUFG** | Ya | *Environmental and Social Policy Framework* (revisi Apr 2025: perikanan, tambang, kehutanan) | Hanya larangan pembuangan tailing tambang ke sungai atau laut | Tidak ditemukan | https://www.mufg.jp/english/csr/policy/ (**pers/ringkasan**, PDF belum dibaca) |
| **SMBC** | Ya | Kebijakan lingkungan grup; prosedur EP sejak 2006 | Tidak ditemukan | Tidak ditemukan. Makalah SMBC Asia tentang AI menyebut data center AI butuh hingga 10× air (bukan kebijakan) | https://www.smfg.co.jp/english/sustainability/group_sustainability/ (**pers**) |
| **Mizuho** | Ya | *Environmental and Social Management Policy for Financing and Investment Activity* (iklim, biodiversitas, HAM) | Tidak ditemukan | Tidak ditemukan | https://www.mizuhogroup.com/sustainability/business-activities/investment (**pers**) |
| **BCA** | Tidak ditemukan sebagai EPFI | Tidak ditemukan | Tidak ditemukan | Tidak ditemukan. Fasilitas Rp17 triliun ke DCII (Apr 2026, **pers**) | IDX Channel, Petromindo (pers) |
| **Mandiri** | Tidak ditemukan | Tidak ditemukan (kebijakan sawit dan sektor lain di luar cakupan riset) | Tidak ditemukan | Tidak ditemukan | — |
| **BNI** | Tidak ditemukan | Tidak ditemukan | Tidak ditemukan | Tidak ada. BNI menyatakan kredit Rp10,75 triliun ke NexAI (MGLV) untuk data center di Jababeka dan Batang dinilai dari "prospek industri, potensi arus kas, kepastian sumber pembayaran", tanpa menyebut ESG, air, AMDAL atau TKBI | https://keuangan.kontan.co.id/news/bni-tegaskan-kredit-ke-pengembang-data-center-berbasis-kelayakan-proyek (**pers**, 1 Okt 2026) |
| **BRI** | Tidak ditemukan | Tidak ditemukan | Tidak ditemukan | Tidak ditemukan | — |

**Catatan tambahan**
- **Konteks transaksi (pers, bukan daftar lengkap):** DBS dan UOB Indonesia memberi pinjaman Rp6,7 triliun (±US$411 juta) untuk kampus data center DayOne–INA (Jun 2025), https://www.uob.com.sg/uobgroup/newsroom/news-releases/2025/dbs-uob-arrange-loan-for-data-centre-development-project-by-dayone.page. Digital Edge memperoleh pinjaman US$665 juta untuk proyek Indonesia (DealStreetAsia). Karena keduanya EPFI, panduan EP data center (2.2) relevan bila struktur pinjamannya masuk cakupan EP.
- **Kerangka pembiayaan hijau milik operator** (bukan bank) yang punya ambang data center: *Digital Edge Green Finance Framework* (Okt 2024) menetapkan "annualized design PUE of 1.30 or lower in cool climates and 1.40 or lower in warm climates". https://digitaledgedc.com/wp-content/uploads/2024/11/GFF24_Oct15.pdf (**pers/kutipan sekunder**). Ini bisa dipakai untuk menguji konsistensi klaim hijau terhadap WUE TKBI, karena kerangka ini tidak memuat kriteria air (perlu dicek).
- **Bank dengan kriteria pinjaman khusus data center yang dipublikasikan:** **tidak ditemukan** di antara 12 bank ini.

---

## 5. Preseden kampanye dan alat *follow-the-money*

### 5.1 Kampanye data center yang menyasar penyandang dana
- **Laporan LSM khusus pembiayaan data center** dari BankTrack, Profundo, Market Forces, Reclaim Finance, Forests & Finance, TuK atau Fair Finance: **tidak ditemukan** sampai 30 Nov 2026. BankTrack tidak punya kampanye atau "dodgy deal" data center (laman kampanye dan laporan tahunan 2025). Ini celah yang bisa diisi WALHI bersama TuK dan Profundo.
- **Sinyal bahwa bank merasakan tekanan:** Reuters (10 Agu 2026) melaporkan bank dan manajer aset kini menimbang penolakan lokal dalam keputusan membiayai data center. Kepala pembiayaan infrastruktur Bank of America menyebut "the community support from the people who are going to live around it" sebagai syarat kesiapan. Data Center Watch mencatat 75 proyek senilai ±US$130 miliar menghadapi penolakan pada Q1 2026. Asuransi kampus Meta Hyperion hanya ±US$4 miliar dari anggaran US$30 miliar. https://decrypt.co/375237/wall-street-data-centers-backlash-credit-risk dan https://www.americanbanker.com/news/how-banks-are-navigating-the-ai-data-center-backlash (**pers**)
- **Eropa:** *Stop Dirty Data Centres*, lebih dari 100 organisasi di 15–16 negara, menggelar aksi serentak 6–7 Nov 2026. Tuntutannya moratorium sampai ada aturan yang bisa ditegakkan tentang listrik, **air**, alih fungsi lahan dan partisipasi komunitas. Sasarannya pemerintah, bukan bank. https://netzpolitik.org/2026/london-paris-berlin-action-against-data-centers-goes-europe-wide-this-weekend/; https://globalactionplan.org.uk/big-tech/climate-vs-big-tech/data-centres/stop-dirty-data-centres (**pers**)
- **Amerika Serikat:** Stop Data Centers Coalition (Jun 2026, lebih dari 500 kelompok, menuntut moratorium nasional). New York memberlakukan moratorium negara bagian pertama (Jul 2026). https://www.foodandwaterwatch.org/2026/06/12/stop-data-centers-coalition/ (**pers**)
- **Chile:** penolakan data center Google di Cerrillos, Santiago, karena air tanah di tengah kekeringan; izin lingkungan ditinjau ulang dan Google diminta merevisi sistem pendinginan. **Uruguay:** Friends of the Earth Uruguay (REDES) menghitung kebutuhan energi data center Google di Canelones. **Malaysia (Johor):** protes Februari 2026; PM Anwar membatasi persetujuan data center non-AI. **Belanda:** penolakan warga di Hollands Kroon. Semuanya menyasar regulator dan perusahaan teknologi, bukan penyandang dana. (**pers**, lewat Böll Foundation "AI wants our water" https://eu.boell.org/en/2025/11/10/ai-wants-our-water dan pemberitaan)
- **Irlandia:** moratorium sambungan grid di Dublin oleh EirGrid (**belum terverifikasi** dalam riset ini, dari pengetahuan umum). Kampanye yang menyasar bank **tidak ditemukan**.
- **Pelajaran:** di negara-negara itu, jalur yang berhasil adalah izin, air dan grid. Jalur keuangan belum banyak dipakai. Ini membuat kampanye WALHI yang menggabungkan taksonomi, EP dan OJK menjadi relatif baru.

### 5.2 Organisasi dan alat *follow-the-money* di Indonesia dan internasional
- **TuK Indonesia:** fokus pada pembiayaan sawit, hutan dan tambang; anggota koalisi Forests & Finance; terlibat dalam revisi POJK 51 (Mei 2026). Publikasi soal data center **tidak ditemukan**. https://www.tuk.or.id/
- **ResponsiBank Indonesia / Fair Finance Indonesia** (Prakarsa dan lain-lain): menilai kebijakan 12 bank (Jan 2025) dengan *Fair Finance Green Index* atas 15 tema (iklim, kehutanan, migas, dan lain-lain). Tidak ada tema data center atau ICT; tema air tidak dikonfirmasi. https://theprakarsa.org/en/responsibank-indonesia-menilai-kinerja-lingkungan-sosial-dan-tata-kelola-bank-di-indonesia-perlu-diakselerasi/ (**pers**). **Peluang:** usulkan tema "infrastruktur digital dan air" untuk putaran penilaian berikutnya.
- **Profundo:** riset aliran dana untuk Forests & Finance dan Banking on Climate Chaos. Riset data center **tidak ditemukan**.
- **BankTrack:** profil bank dan *dodgy deals*; data center **tidak ditemukan**.
- **Market Forces:** kampanye pembiayaan gas dan batubara di Asia Tenggara. Riset data center **tidak ditemukan**. Relevansinya: pembangkit gas untuk data center termasuk fasilitas penunjang menurut panduan EP 2026 (§2.4.2).
- **Forests & Finance:** basis data pembiayaan komoditas hutan; tidak mencakup data center. https://forestsandfinance.org/
- **Sumber data primer untuk melacak uang (alat):**
  1. Keterbukaan informasi IDX (fasilitas kredit DCII, TLKM, MGLV).
  2. Laporan Keberlanjutan POJK 51, yang memuat data listrik, air dan pengaduan.
  3. Laporan pelaporan EP masing-masing EPFI (nama proyek Project Finance, dengan persetujuan klien).
  4. Portal pengungkapan IFC (disclosures.ifc.org) dan dokumen proyek ADB.
  5. Pengumuman SGX untuk bank Singapura dan REIT data center.
  6. Kerangka *green finance* operator beserta *second party opinion*-nya.
- **Sekutu dan pihak terkait di Indonesia:** IESR (meminta kajian dampak listrik untuk Jatiluhur); IDPRO (asosiasi industri, akan menerbitkan *Indonesia Sustainable Data Center Index* 2026; white paper Green Data Center 2022 dirujuk TKBI). (**pers**)

---

## Lampiran: daftar dokumen primer yang dibaca
- TKBI v3 (EN), OJK, Feb 2026: hlm. 656–686 (sektor IC), 736–750 (DNSH), 755–757 (aspek sosial)
- ASEAN Taxonomy v4, 6 Nov 2025: Annex 1 hlm. 414–417; Annex 2 §4.3 hlm. 465
- SG-Asia Taxonomy edisi 2026 (hlm. 50–51) dan edisi 2023 (hlm. 50–51)
- EU Delegated Reg. 2021/2139, Annex I §8.1 dan Appendix B (teks OJ 2021)
- EP4 (2020); EP Data Centre Guidance (Mei 2026)
- IFC Performance Standards 2012 (PS1, PS3, PS4); General EHS Guidelines (daftar isi)
- ADB ESF *complete set* (ESS3 ¶12–13, ESS4 ¶26 dan bagian bendungan ¶8–9)
- CAO Policy 2021 (¶30–42)
- POJK 51/POJK.03/2017 (batang tubuh dan Lampiran II); POJK 18/2023
- OJK CRMS 2024 Buku 1
- DBS *Responsible Financing* (Mar 2025) dan *Sustainable Finance & Taxonomy Framework*; OCBC SBF (Jul 2025); UOB *Sustainable Financing Frameworks* 2025; StanChart *Infrastructure & Transport* dan *Nature Position Statements* (Okt 2024)
- ASEAN Guide for Sustainable Data Centre Development (Des 2025)
