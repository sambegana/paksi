# Apa yang sudah dilakukan yurisdiksi lain (preseden internasional)

Disusun 30 November 2026. Status per butir:
- **terkonfirmasi**: dicek langsung pada teks primer (regulasi, siaran resmi pemerintah/regulator, lembaran negara) atau laporan Parlemen.
- **pers**: bersumber dari media atau firma hukum yang kredibel (Reuters/Bloomberg lewat sindikasi, DCD, The Star, NST, RTÉ dan lain-lain), tetapi teks primernya tidak berhasil dibuka.
- **belum terverifikasi**: hanya ada klaim tunggal atau sumbernya saling bertentangan.

Pesan intinya: penetapan lokasi berdasarkan **daya dukung air dan listrik** serta **kewajiban keterbukaan data air dan energi** sudah berlaku sebagai aturan di beberapa yurisdiksi, termasuk di negara tetangga Batam. Operator besar (Google, Microsoft, Equinix, AWS dan lain-lain) tetap berinvestasi dan mendesain ulang fasilitasnya ketika aturan itu diwajibkan.

---

## 1. Singapura: jeda 2019, alokasi kapasitas bersyarat, Green DC Roadmap

**Ringkasan.** Pemerintah Singapura memberlakukan "temporary pause in the growth of DCs in 2019" lalu melakukan kajian. Siaran resmi EDB–IMDA menyebut alasannya: pusat data adalah "intensive users of resources like land, water, and energy" (**terkonfirmasi**, siaran pers EDB/IMDA 20 Juli 2022). Jeda itu diumumkan berakhir pada Januari 2022 (**pers**: DCD, Mingtiandi). Kapasitas baru sejak itu hanya dibuka lewat seleksi kompetitif **Pilot DC-CFA** (dibuka 20 Juli 2022, ditutup 21 November 2022). Syarat seleksinya: PUE ≤ 1,3 pada beban TI 100%, sertifikasi Green Mark for Data Centres Platinum, efisiensi perangkat TI terbaik di kelasnya, dan rencana dekarbonisasi/energi terbarukan (**terkonfirmasi**, Annex A siaran pers). Lebih dari 20 proposal masuk, dan sekitar 80 MW dialokasikan ke empat operator: Equinix, GDS, Microsoft, serta konsorsium AirTrunk–ByteDance (**pers/resmi**, rilis EDB Juli 2023, isinya hanya terbaca lewat ringkasan). **DC-CFA2** (1 Desember 2025, ≥200 MW) memperketat PUE menjadi ≤ 1,25 dan mewajibkan minimal 50% energi hijau (**terkonfirmasi**, fact sheet EDB/IMDA).

**Green Data Centre Roadmap (IMDA, 2024)** menargetkan seluruh DC mencapai PUE ≤ 1,3 dalam 10 tahun. Untuk air, median WUE DC pengguna air besar pada 2021 tercatat 2,2 m³/MWh, dan targetnya WUE ≤ 2,0 m³/MWh dalam 10 tahun bersama PUB. Dokumen itu juga mencatat menara pendingin menyumbang hingga 97% pemakaian air DC. Selain itu, **DC yang memakai ≥ 60.000 m³ air per tahun wajib mematuhi Mandatory Water Efficiency Management Practices PUB**: memasang meter air privat di titik kunci dan menyerahkan *Water Efficiency Plan* ke PUB (**terkonfirmasi**, PDF roadmap IMDA, "Published 2024"; peluncuran 30 Mei 2024 di ATxSummit bersumber **pers**).

**Paling relevan untuk Indonesia:** negara kecil yang langka lahan dan air *menghentikan* pertumbuhan DC, lalu membukanya kembali hanya lewat kuota kapasitas dengan syarat efisiensi yang ketat. Industri tetap ikut seleksi. Ini juga preseden pemetaan dan pelaporan air wajib bagi DC pengguna air besar.

Sumber: siaran pers EDB/IMDA 20 Juli 2022 (edb.gov.sg PDF); fact sheet DC-CFA2 1 Desember 2025 (edb.gov.sg PDF); IMDA Green Data Centre Roadmap (imda.gov.sg/assets/c99c4fa7-…pdf).

---

## 2. Irlandia/Dublin: koneksi jaringan listrik dibatasi menurut lokasi dan daya dukung jaringan

**Ringkasan.** Pada akhir November 2021, regulator CRU menerbitkan arahan (Direction CRU/21/124) kepada EirGrid dan ESB Networks. Isinya: permohonan sambungan listrik DC dinilai dari **lokasi (wilayah "constrained" atau "unconstrained")**, kemampuan menurunkan beban, dan kemampuan membangkitkan listrik sendiri. Arahan ini bukan larangan formal (**terkonfirmasi lewat RTÉ 16 Januari 2022**; nomor dan tanggal 23 November 2021 bersumber **pers/firma hukum**). Atas dasar kriteria lokasi itu, EirGrid memberi tahu operator bahwa **tidak ada sambungan baru untuk DC di wilayah Dublin "until at least 2028"**. Alasannya beban jaringan: DC saat itu memakai sekitar 11% listrik nasional dan diproyeksikan mencapai 23–30% pada akhir dekade (**pers**, RTÉ). Microsoft, AWS, Equinix dan lain-lain dilaporkan menunda proyek di Dublin (**pers**, DCD).

Kebijakan baru CRU, **LEU Connection Policy (CRU/2025236, 12 Desember 2025)**, mengatur kewajiban menurut kapasitas impor maksimum (MIC):
- DC ≥ 10 MVA wajib menyediakan pembangkit dan/atau penyimpanan *dispatchable* di lokasi atau di dekatnya, minimal setara MIC (setelah de-rating), yang ikut pasar listrik. Sambungan **tidak boleh beroperasi atau menaikkan beban** sebelum pembangkit itu terbangun.
- DC 1–<10 MVA wajib memiliki pembangkit *autoproducer* yang menutup 100% MIC.
- Semua DC ≥ 1 MVA wajib memenuhi **80% kebutuhan tahunan dari listrik terbarukan tambahan di Irlandia**, dengan masa transisi 6 tahun.
- Penilaian lokasi constrained/unconstrained tetap berlaku. CRU mencatat 97% DC Irlandia berada di Dublin.

(**pers/firma hukum**: Matheson, Arthur Cox, DLA Piper. Halaman CRU untuk *proposed decision* 18 Februari 2025 **terkonfirmasi** memuat kewajiban pembangkit di lokasi, partisipasi pasar, pertimbangan lokasi, serta **laporan tahunan penggunaan energi terbarukan dan emisi yang diringkas dan dipublikasikan operator sistem**.)

**Paling relevan untuk Indonesia:** izin sambungan listrik untuk DC dikaitkan dengan **sisa daya dukung jaringan di lokasi tertentu**. DC tidak boleh menyedot kapasitas yang dibutuhkan pengguna lain dan wajib membawa pembangkit sendiri. Pola ini bisa diterapkan pada sistem PLN Batam/Bright.

Sumber: RTÉ 16 Januari 2022; cru.ie "New Electricity Connection Policy for Data Centres" (18 Februari 2025); ringkasan Matheson atas CRU/2025236 (Februari 2026); Bloomberg 12 Desember 2025 (judul saja).

---

## 3. Belanda: moratorium kota, zonasi nasional hyperscale, dan syarat air di Amsterdam

**Ringkasan.** Dewan kota Haarlemmermeer dan Amsterdam menetapkan *voorbereidingsbesluit* (keputusan persiapan) pada **11 Juli 2019** yang menghentikan sementara izin DC baru selama satu tahun. Alasannya tekanan pada jaringan listrik dan tata ruang (**terkonfirmasi** untuk Haarlemmermeer lewat Gemeenteblad 2019-181101; Amsterdam **pers**). Amsterdam lalu menetapkan *Vestigingsbeleid datacenters 2020–2030* (Desember 2020). Isinya: pertumbuhan dibatasi 67 MW/tahun (670 MVA hingga 2030), DC hanya boleh di klaster tertentu, efisiensi energi dan air, serta **kewajiban pemanfaatan panas buang**. Pada 8 November 2023 kebijakan diperketat menjadi **"nee, tenzij…"** (tidak boleh, kecuali…) (**terkonfirmasi**, dokumen kebijakan revisi pertama). Untuk air, Waternet memeriksa apakah **kapasitas pasokan mencukupi** sebelum membuat kontrak. Kontrak itu memuat kewajiban meneliti alternatif selain air minum, **pengambilan air tanah dilarang**, dan DC wajib menyediakan penyangga air agar tidak menarik air minum saat beban puncak (**terkonfirmasi**, §2.3.2). Syarat PUE 1,2 untuk DC baru di wilayah metropolitan Amsterdam (MRA) bersumber **pers** (DCD, Computer Weekly).

Di tingkat nasional, kabinet menetapkan *voorbereidingsbesluit* untuk hyperscale pada **16 Februari 2022** (**pers/firma hukum**: CMS, NOS). Aturan itu dipermanenkan lewat **Besluit 20 Desember 2023 (Staatsblad 2023, 492)**, berlaku 1 Januari 2024. Hyperscale didefinisikan sebagai DC dengan luas lantai > 10 ha dan sambungan ≥ 70 MW, dan **dilarang di seluruh Belanda kecuali di lokasi tertentu di Het Hogeland dan Hollands Kroon**. Penjelasannya secara eksplisit menyebut keterbatasan ruang, dampak lanskap, konsumsi energi tinggi, **"de beschikbaarheid van water"** (ketersediaan air), dan beban terhadap infrastruktur energi nasional (**terkonfirmasi**, Staatsblad 2023, 492).

**Paling relevan untuk Indonesia:** negara Eropa dengan pasar DC besar **menetapkan zona eksklusi nasional untuk DC hyperscale dengan alasan ketersediaan air dan kapasitas listrik**. Di tingkat kota, kontrak air bergantung pada uji kapasitas pasokan dan air tanah dilarang.

Sumber: zoek.officielebekendmakingen.nl/stb-2023-492.pdf; *Vestigingsbeleid datacenters gemeente Amsterdam 2020–2030, eerste herziening* (PDF, OD NZKG); officielebekendmakingen.nl gmb-2019-181101.

---

## 4. Chile (dan Uruguay): pengadilan dan regulator memaksa Google mendesain ulang pendinginan

**Ringkasan (Chile).** Pada **26 Februari 2024** (tanggal penandatanganan putusan Rol R-271-2020; pemberitaan muncul 27 Februari), **Segundo Tribunal Ambiental (Santiago)** membatalkan sebagian persetujuan lingkungan (RCA) proyek "Cerrillos Data Center" milik Google. Pengadilan menilai tidak ada dasar yang cukup untuk menyimpulkan bahwa dampak terhadap **Acuífero Santiago Central** tidak signifikan, lalu memerintahkan SEA mengulang evaluasi komponen air dengan **memasukkan efek perubahan iklim** (**pers**, BioBioChile, La Tercera, Reuters lewat The Star; teks putusan belum dibaca langsung). Rancangan awal menggunakan pendinginan berbasis air, dengan sekitar 7,6 juta liter per hari menurut Reuters (**pers**). Google menyatakan sudah mengajukan perubahan desain ke **pendinginan udara**. Pada **September 2024** Google mengumumkan tidak melanjutkan proses izin "as originally submitted and approved in 2020" dan akan memulai proses baru dari awal "for a project using air-cooled technology, at this same location" (**pers**, AP/PBS, Capacity).

**Uruguay.** Pada 2023, di tengah kekeringan terparah dalam puluhan tahun, rencana DC Google di Canelones/Ciudad de la Costa menuai protes karena kebutuhan airnya (sekitar 7,6 juta liter per hari menurut laporan). Google kemudian **memperkecil proyek dan beralih ke pendinginan udara**, dan Kementerian Lingkungan Uruguay menyetujuinya pada **Juli 2024** dengan tujuh syarat. Angka 560 GWh per tahun adalah konsumsi maksimum dalam dokumen proyek; statusnya sebagai syarat izin **belum terverifikasi** (lihat `regulasi-amerika.md`) (**pers**: The Guardian Juli 2023, BNamericas/DCD 28 Juli 2024). Catatan: pendinginan udara menaikkan konsumsi listrik dan emisi, sehingga beban berpindah ke sektor energi (**pers**).

**Paling relevan untuk Indonesia:** **kajian lingkungan yang mengabaikan daya dukung akuifer dapat dibatalkan pengadilan**, dan perusahaan terbesar di sektor ini terbukti bisa beralih ke desain hemat air ketika diwajibkan. Ini argumen langsung untuk AMDAL DC di Batam.

Sumber: putusan Rol R-271-2020 (26 Februari 2024, lihat `regulasi-amerika.md`); BioBioChile 27 Februari 2024; Reuters (sindikasi The Star, 28 Februari 2024); PBS/AP September 2024; DCD/BNamericas Juli 2024 (Uruguay).

---

## 5. Malaysia/Johor: pembanding paling dekat untuk Batam

**Pedoman nasional (MITI, *Guidelines for Sustainable Development of Data Centre*, 2024).** Pedoman ini mengikat bagi permohonan insentif pajak DESAC ke MIDA hingga 31 Desember 2027 (**terkonfirmasi**, PDF MITI bertanggal metadata 10 Oktober 2024). Isinya:
- **WUE.** Organisasi "should avoid water stress areas" dengan memilih wilayah yang **water stress index (WSI) < 0,8**, merujuk peta SIRIM. Desain WUE yang direkomendasikan ≤ 2,2 m³/MWh. Operator **"shall continuously monitor and disclose the actual WUE in their annual sustainability report"** dan menargetkan ≤ 2,0 m³/MWh dalam 10 tahun.
- **PUE.** Desain PUE wajib dideklarasikan sesuai ISO/IEC 30134-2. Targetnya ≤ 1,4 untuk hyperscale dan ≤ 1,6–1,7 untuk kolokasi.

**Regulator air nasional (SPAN).** SPAN menerbitkan *Garis Panduan Bekalan Air bagi Pembangunan Pusat Data* yang **berlaku 1 September 2025**. Pedoman ini memprioritaskan **air reklamasi untuk pendinginan bila tersedia, atau sistem pendingin udara dengan *zero discharge*** (**pers**: Bernama/Sinar Harian 9 Desember 2025, Malaysiakini; dokumen aslinya belum dibuka). Pada **28 Oktober 2026** Wakil Perdana Menteri sekaligus Menteri PETRA, Fadillah Yusof, menyatakan di Dewan Rakyat bahwa pemerintah menerapkan **"sekatan penempatan secara bersasar"**: pengembang **"dihalang sama sekali daripada membina pusat data di lokaliti yang mencatatkan margin rizab air kritikal"**. Setiap DC juga wajib memiliki tangki penyimpanan minimal **dua hari** pemakaian serta wajib menjajaki dan memakai sumber alternatif (air reklamasi, air daur ulang, air hujan). Untuk listrik, ia menyebut penyaringan teknis oleh TNB Energy Focus Group, kewajiban genset siaga untuk *demand response*, dan **kuota minimum 30% energi terbarukan** (**terkonfirmasi** sebagai jawaban resmi di Parlemen, dikutip RTM, portal berita pemerintah). Pada 18 November 2026 Wakil Menteri PETRA mengulang kewajiban penyimpanan dua hari dan prioritas sumber alternatif, serta menegaskan bahwa **DC menanggung biaya infrastruktur tambahan** dan pasokan bagi pengguna yang sudah ada tetap diprioritaskan. Proyeksi permintaan air DC di Selangor, Johor, dan Negeri Sembilan mencapai 445 juta liter per hari pada 2030 (**pers**, NST).

**Tarif.** Sejak 1 Agustus 2025, tarif air untuk DC menjadi **kategori tersendiri** di seluruh Semenanjung dan Labuan. Di Johor tarifnya RM5,33/m³ (**pers**, The Star 2 Agustus 2025, Malaysiakini). Pemerintah juga membuat kategori tarif listrik "Voltan Ultra Tinggi" bagi DC dengan prinsip *user pays* untuk biaya penguatan jaringan (**pers**, Bernama/Sinar Harian 9 Desember 2025).

**Johor.** Pemerintah negara bagian membentuk komite teknis khusus untuk menilai dampak air setiap permohonan DC (**pers**, Malay Mail 19 Agustus 2025). Pada **26 November 2025** Johor menyatakan **berhenti menyetujui DC Tier 1 dan Tier 2** karena konsumsi airnya (**pers**, Bloomberg lewat The Star). Pada **5 Januari 2026** exco Johor menyatakan **WUE yang diizinkan harus < 1,8** dan **"approval will still depend on the adequacy of the available water supply"**. DC yang tetap membutuhkan air pendingin diarahkan ke sumber alternatif melalui Johor Special Water, misalnya air limbah olahan dari Indah Water hingga 12 juta liter per hari, tanpa mengurangi pasokan air bersih yang ada (**pers**, The Star). Catatan: klaim bahwa ambang 1,8 "sama dengan Singapura" tidak cocok dengan roadmap IMDA, yang menargetkan 2,0 dalam 10 tahun (**belum terverifikasi**).

**Paling relevan untuk Indonesia:** pesaing langsung Batam di Selat Johor sudah **melarang DC di lokasi dengan margin cadangan air kritis**, mensyaratkan persetujuan berdasarkan kecukupan pasokan, menetapkan ambang WUE, mewajibkan air alternatif, membebankan biaya infrastruktur kepada DC, dan memakai tarif tersendiri. Pedoman MITI **mewajibkan pengungkapan WUE tahunan**. Investasi DC di Johor tetap berjalan: 51 proyek disetujui per November 2025.

Sumber: miti.gov.my *Final_Guidelines_for_Sustainable_Data_Centre.pdf*; berita.rtm.gov.my 28 Oktober 2026; NST 18 November 2026; The Star 26 November 2025 dan 5 Januari 2026; kliping TNB/Sinar Harian 9 Desember 2025.

---

## 6. Uni Eropa: pelaporan wajib energi dan air; Jerman: standar PUE, panas buang, energi terbarukan

**EED (EU) 2023/1791, Pasal 12.** Directive ini diadopsi 13 September 2023. "By 15 May 2024 and every year thereafter", negara anggota wajib mengharuskan pemilik dan operator DC dengan kebutuhan daya TI terpasang **≥ 500 kW** untuk **membuka ke publik** informasi dalam Annex VII. Pengecualiannya hanya rahasia dagang. Annex VII mencakup nama, pemilik, dan kota lokasi DC, kapasitas, serta KPI tahunan termasuk **konsumsi energi, pemanfaatan panas buang, *water usage*, dan penggunaan energi terbarukan**. Komisi Eropa membangun **basis data Eropa** yang terbuka untuk publik dalam bentuk agregat, dan wajib menilai data serta mempertimbangkan standar kinerja minimum paling lambat 15 Mei 2025 (**terkonfirmasi**, teks Directive versi bahasa Swedia di lagen.nu, cermin EUR-Lex).

**Delegated Regulation (EU) 2024/1364** (14 Maret 2024, Official Journal 17 Mei 2024). Operator wajib melapor ke basis data Eropa **"By 15 September 2024, then by 15 May 2025, and every year thereafter"**. KPI-nya mencakup **total water input (m³)** dan **total potable water input (m³)** menurut EN 50600-4-9, serta energi, energi terbarukan, dan panas buang. Data agregat di tingkat negara anggota dan UE dipublikasikan, tetapi **KPI per fasilitas dirahasiakan** oleh Komisi (Pasal 5) (**terkonfirmasi**). Catatan untuk brief: kewajiban "publicly available" pada Pasal 12 EED tetap melekat pada operator di tingkat nasional. Tidak transparannya data per fasilitas di basis data UE justru menjadi kritik yang bisa dihindari Indonesia. Komisi juga mengusulkan skema pemeringkatan DC, termasuk kelas efisiensi air berbasis WUE, pada 21 September 2026 (**pers**, halaman Komisi lewat hasil pencarian).

**Jerman, Energieeffizienzgesetz (EnEfG, berlaku November 2023), §11–§13** (**terkonfirmasi**, gesetze-im-internet.de; "Rechenzentrum" = ≥ 300 kW non-redundan):
- DC yang beroperasi sejak 1 Juli 2026: PUE ≤ 1,2 dan energy reuse factor (pemanfaatan panas buang) ≥ 10%. Angka ini naik menjadi 15% untuk DC yang beroperasi sejak 1 Juli 2027 dan 20% sejak 1 Juli 2028.
- DC lama: PUE ≤ 1,5 sejak 1 Juli 2027 dan ≤ 1,3 sejak 1 Juli 2030.
- Listrik terbarukan 50% sejak 1 Januari 2024 dan 100% sejak 1 Januari 2027.
- §13: operator wajib **mempublikasikan** dan menyerahkan data Annex 3 kepada pemerintah federal setiap 31 Maret. Data itu mencakup listrik, energi terbarukan, panas buang, dan **indikator efisiensi air (EN 50600-4-9)**.

**Paling relevan untuk Indonesia:** di seluruh UE, **pelaporan tahunan konsumsi air (total dan air minum) dan energi per DC ≥ 500 kW sudah wajib sejak 2024**. Jerman menambahkan kewajiban publikasi oleh operator serta standar kinerja yang mengikat. Keterbukaan data air DC terbukti bisa diterapkan.

Sumber: Directive (EU) 2023/1791 Pasal 12 dan Annex VII; Delegated Regulation (EU) 2024/1364 Pasal 3 dan 5, Annex II; EnEfG §3 Nr. 24, §11, §13, Anlage 3.

---

## 7. Amerika Serikat (opsional): belum ada kewajiban publikasi air yang kuat

- **Minnesota, 2025 First Special Session, Ch. 12** (berlaku sehari setelah diundangkan, Juni 2025). Untuk DC ≥ 100 MW dengan konsumsi > 100 juta galon per tahun, Departemen Sumber Daya Alam (DNR) dapat meminta informasi pra-permohonan (perkiraan pemakaian harian, bulanan, dan tahunan serta sumber air) dan memberi tanggapan tertulis soal **kendala ketersediaan air di tiap lokasi**. Izin wajib mempertimbangkan air reklamasi dan sistem *closed-loop*, dan DNR dapat mewajibkan **uji akuifer**. Namun informasi pra-permohonan itu dinyatakan **nonpublik** (**terkonfirmasi**, teks undang-undang revisor.mn.gov). Ini preseden untuk *penilaian daya dukung air per lokasi*, bukan untuk keterbukaan data.
- **California AB 93** (wajib lapor pemakaian air DC ke pemasok air) **diveto** Gubernur Newsom pada Oktober 2025 (**terkonfirmasi**, siaran pers penggagas, Asm. Papan, 14 Oktober 2025). Ini bukan preseden kewajiban, tetapi menunjukkan sektor DC melobi menolak keterbukaan.

---

## Catatan penggunaan

- Hindari menyebut Singapura menetapkan "WUE wajib". Yang terverifikasi adalah *target* WUE 2,0 dan kewajiban rencana efisiensi air bagi pengguna ≥ 60.000 m³.
- Basis data UE hanya mempublikasikan data agregat. Kewajiban publikasi per fasilitas ada di tingkat nasional (Pasal 12(1) EED dan §13 EnEfG Jerman).
- Rincian Malaysia, yaitu larangan di lokalitas dengan margin air kritis dan penyimpanan dua hari, bersumber dari jawaban menteri di Parlemen. Teks resmi pedoman SPAN belum dibuka langsung, jadi sebaiknya kutip pernyataan Parlemen 28 Oktober 2026.
