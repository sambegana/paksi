# Bukti lokal: lahan, ekosistem, habitat (Batam dan Jawa Barat)

Per 2 Desember 2026. Dokumen ini hanya memuat bukti, tanpa argumen advokasi.

Label status:
- **terkonfirmasi**: sumber primer sudah dibaca langsung (dokumen Amdalnet/OSS, peraturan, rilis resmi), atau angka dihitung sendiri dari data terbuka dengan metode yang disebutkan.
- **pers**: media kredibel yang sudah dibaca.
- **belum terverifikasi**: cuplikan, portal yang kredibilitasnya rendah, atau klaim yang belum dicek ke sumber primer.

Analisis persil di bawah dibuat dengan cara ini. Koordinat poligon diambil dari lampiran PKKPR di Amdalnet. Data tutupan lahan berasal dari ESA WorldCover 10 m (2020 dan 2021) dan Hansen GFC v1.12. Jarak dihitung terhadap poligon OSM Waduk Jatiluhur. Skrip, input, dan hasilnya ada di `satelit/persil/`.

---

## 1. Ringkasan temuan yang bisa dipakai

1. **Ada AMDAL BDx CGK4 di Amdalnet.** Pemrakarsanya PT Starone Mitra Telekomunikasi. Pengumuman berlangsung 28 Agu–11 Sep 2026, setelah lebih dulu dimuat di Tribun Jabar 29 Mei 2026. Luas rencana kegiatan 85.801,24 m² (±8,58 ha) di Desa Jatiluhur dan Desa Cikaobandung. Temuan ini mengoreksi catatan sebelumnya yang menyebut "tidak ada perkembangan AMDAL". **terkonfirmasi**
2. **PKKPR BDx terbit 25 Nov 2025** (No. 25112510213214010) untuk lahan 55.800,55 m² di Jl. Lurah Kawi, Jatiluhur. Tepi persil ini berjarak **±1,95 km dari tepi poligon Waduk Jatiluhur** dan ±1,7 km dari bendungan. Artinya persil PKKPR **tidak berada di sempadan waduk** (50 m). Peta pemrakarsa di Amdalnet menempatkan lokasi di **APL**, bukan kawasan hutan. **terkonfirmasi** (dokumen dan hitungan sendiri)
3. **Persil PKKPR BDx sebagian besar sudah terbangun sebelum proyek baru.** WorldCover 2021 mencatat 3,57 dari 5,47 ha sebagai terbangun dan 1,29 ha pohon. Menurut Hansen, persil ini tidak punya tutupan pohon ≥30% pada tahun 2000. Belum ada bukti pembukaan hutan atau sawah di persil ini. Sisa ±3 ha dari luas AMDAL belum dipetakan. **terkonfirmasi** (hitungan)
4. **AMDAL KI Batamindo 2 di Pulau Setokok** (177,61 ha; mencadangkan data center 625 MW) mencantumkan "Gangguan Ekosistem Mangrove", "Gangguan Vegetasi", dan "Gangguan Satwa Liar" sebagai dampak potensial. PKKPR-nya (13 Feb 2025) mencakup peruntukan **Ruang Terbuka Hijau**. Persil ini memuat ±5,4–6,8 ha mangrove (WorldCover 2021/2020). **terkonfirmasi**. Klaim PSN dalam dokumen itu tetap **belum terverifikasi**.
5. **Persil Setokok sudah lama terdeforestasi.** Hansen mencatat 146 ha tutupan pohon pada 2000 dan 127 ha di antaranya hilang pada 2001–2024. Puncak kehilangan terjadi pada 2002–2005, jauh sebelum rencana data center. **terkonfirmasi** (hitungan). Pada Agu–Sep 2025 pers melaporkan reklamasi yang diduga tanpa izin di Setokok, dikaitkan dengan proyek pembangkit listrik. **pers**
6. **Teluk Mata Ikan (Nongsa).** Limpasan lumpur dari pematangan lahan proyek data center masuk ke kampung tua dan laut, terjadi pada 2024 (proyek PDN) dan 30 Nov 2026 (EGS AI Data Center). Humas PT ABH mengakui cut and fill mengurangi tangkapan Waduk Nongsa. **pers**. **Tidak ditemukan** pengumuman AMDAL data center di Nongsa di Amdalnet. **terkonfirmasi** (cek API)
7. **KEK Nongsa** seluas 166,45 ha (PP 68/2021). Pada 2024 diusulkan perluasan 22,43 ha khusus untuk data center (**pers**). Citra Sentinel-2 menunjukkan ±95 ha vegetasi di kotak NDP berubah menjadi lahan terbuka atau terbangun pada 2019–2026 (**terkonfirmasi**, analisis internal). **Tidak ditemukan** data resmi tentang hutan lindung yang dilepas untuk KEK atau data center.
8. **Aturan sempadan waduk ada di Permen PUPR 27/2015 tentang Bendungan** (diubah Permen PUPR 7/2023), dengan jarak 50 m dari batas genangan muka air banjir. Permen PUPR 28/2015 hanya mengatur sungai dan danau. **pers/sekunder resmi**: ringkasan JDIH Kemenko Marves; teks pasal belum dibaca.

---

## 2. Rincian per lokasi

### 2.1 Batam: KEK Nongsa / Nongsa Digital Park (NDP)

- **Luas resmi 166,45 ha**, PP 68/2021, diundangkan 8 Jun 2021. **pers** (Setkab dan basis data BPK lewat hasil pencarian; teks PP gagal diunduh). Situs NDP menyebut ±188 ha (CNA, 25 Feb 2026). **pers**. Selisih kedua angka ini belum terjelaskan.
- **Perluasan:** Dewan Nasional KEK menyetujui usulan perluasan "seluas 22,43 Ha … untuk pengembangan data center", pengusulnya PT Taman Resor Internet (detikFinance, 27 Sep 2024). **pers**. Ada versi lain: 21,59 ha sedang diproses lewat PP dan pemanfaatan lahan >80% (Kontan, tanpa tanggal). **belum terverifikasi** (hanya cuplikan)
- **Perubahan tutupan (analisis internal Sentinel-2, median NDVI 2019 vs 2026):** di kotak 724 ha yang memuat NDP, 94,5 ha vegetasi berubah menjadi lahan terbuka atau terbangun. Luas vegetasi turun dari 428 ha menjadi 346 ha. **terkonfirmasi**. Batasnya, kotak ini bukan batas KEK dan perubahan tidak bisa diatribusikan ke proyek tertentu (`satelit/RINGKASAN.md`).
- **Hutan sekitar:** COO NDP menyebut kawasan ini "berada dekat kawasan hutan yang ingin kami lindungi semaksimal mungkin". Aktivis setempat melihat "semakin banyak pembalakan lahan hutan" (CNA, 25 Feb 2026). **pers**
- **Hutan lindung Nongsa:** Akar Bhumi menyebut HL Nongsa, HL Tembesi, dan hutan konservasi Muka Kuning sudah dibuka. Ketiganya disebut sebagai daerah tangkapan air (Mongabay, 19 Mei 2025). **pers**. Kaitannya dengan data center **tidak ditemukan**.

### 2.2 Batam: Teluk Mata Ikan / Sambau (kampung tua nelayan)

- **2024, proyek PDN Kominfo di NDP:** lumpur dari cut and fill mencemari Pantai Kampung Tua Teluk Mata Ikan sejak "Maret atau April". Nelayan dan pelaku wisata terdampak. Lurah Sambau mengambil sampel dan berkoordinasi dengan PSDKP (Ulasan.co, 9 Jul 2024). **pers**. Project Multatuli menulis tentang "Lumpur Tebal di Antara Proyek Pusat Data Nasional yang Mangkrak". Artikel itu **belum dibaca** karena berbayar.
- **30 Nov 2026, EGS AI Data Center (PT Equator Gate System Batam):** lumpur dari lahan yang dibuka di bukit merendam 6 rumah selama ±2 jam. Perairan pesisir keruh hingga ±500 m. Warga: "Di atas tidak ada tanggul". Perwakilan perusahaan menyebut curah hujan di atas rencana (Liputan6, 1 Des 2026). **pers**
- **Skala EGSB:** ±30 ha, US$5 miliar (rilis BP Batam, Mei 2026, lihat `update-batam-des2026.md`). **terkonfirmasi** (tanpa angka MW)
- **Izin:** surat BP Batam B-6855/A6.3/HM.07/11/2026 tertanggal 23 Nov 2026 menyatakan PT EGS memiliki PL, SKPT, SPPT, PKKPR, dan SKKLH. Nomor dokumen ditolak dibuka dengan dasar SK Kepala BP Batam 307/2026 (MediaCyberNews, 24 Nov 2026). **belum terverifikasi** (surat belum dilihat; portal kecil)
- **Amdalnet:** dari 239 entri Kota Batam, **tidak ada** pengumuman AMDAL atau UKL-UPL untuk EGS/EGSB atau data center di Nongsa/Sambau. **terkonfirmasi** (API, 2 Des 2026). Catatan: kegiatan di dalam kawasan yang sudah punya AMDAL kawasan bisa memakai RKL-RPL rinci, tetapi belum diketahui apakah EGSB berada di dalam KEK.
- **Klaim investigasi portal lokal** (Sep 2026) menyebut pematangan lahan Teluk Mata Ikan oleh sebuah perusahaan "membabat hutan lindung". **belum terverifikasi**. Jangan dipakai tanpa peta kawasan hutan dan konfirmasi Kemenhut/Gakkum.

### 2.3 Batam: tangkapan Waduk Nongsa

- Humas PT ABH (14 Okt 2026): "Adanya cut and fill itu pasti mengganggu daerah tangkapan air tadi, sehingga tangkapan airnya berkurang." Proyeknya tidak disebut. Produksi Nongsa turun dari ±90 menjadi 15 L/detik (Ulasan.co; Kompas). **pers**
- Deputi BP Batam Denny Tondano (7 Agu 2026): "Daerah itu sudah gundul, bahkan elevasinya mengarah ke laut". Ia menyebut tambang pasir di seberang jalan sebagai bagian dari daerah tangkapan. Rencana BP Batam: kolam tampungan, booster dari Duriangkang (lahannya bersinggungan dengan kampung tua), dan pengerukan sedimen (Batam Pos). **pers**
- Satelit: luas air Waduk Nongsa sepanjang 2026 berada di bawah median bulan yang sama (60–97%), dan tepi waduk dibentuk ulang sejak 2025. Dalam radius 3 km, tutupan pohon yang hilang pada 2001–2024 sekitar 903 ha. **terkonfirmasi** (analisis internal; tanpa atribusi sebab)

### 2.4 Batam: Pulau Setokok / KI Batamindo 2

- **AMDAL** (Amdalnet ID 5240, reg. 67f7733a70cd3): pengumuman 12–26 Mar 2025, luas 177,61 ha. Isinya pengambilalihan ±70,96 ha dari PT Karsa Adhitama Persada yang "kemudian dikembangkan menjadi lahan seluas ±177,61 Ha". Rencananya mencakup PLTU 2.730 MW dan data center 625 MW. Dampak potensial yang tercantum antara lain "Gangguan Ekosistem Mangrove", "Gangguan Vegetasi", "Gangguan Satwa Liar", "Peningkatan Laju Sedimentasi", dan "Gangguan Biota Perairan". **terkonfirmasi**
- **PKKPR No. 13022510312171180, 13 Feb 2025:** luas 1.776.138,09 m². Peruntukannya RTH, Kawasan Peruntukan Industri, dan Kawasan Transportasi. Syaratnya: RTH minimal 12% dan *green belt*, memperhatikan sempadan pantai, serta air baku "yang tidak mengganggu ketersediaan air baku/air bersih di lingkungan sekitarnya". Pertimbangannya Perda Kota Batam 3/2021 tentang RTRW. **terkonfirmasi**
- **Surat pengecualian kawasan lindung** di Amdalnet tidak tersedia (galat S3 "NoSuchKey"). **tidak ditemukan**
- **Tutupan lahan di poligon PKKPR (176,4 ha terhitung):**
  - WorldCover 2021: pohon 78,4 ha, rumput 75,8 ha, lahan terbuka 15,9 ha, **mangrove 5,4 ha**.
  - WorldCover 2020: mangrove 6,8 ha, lahan terbuka 39,7 ha.
  - Hansen: tutupan pohon tahun 2000 146,4 ha; hilang 127,1 ha pada 2001–2024. Puncaknya 2002 (31,9 ha), 2004 (23,3 ha), dan 2005 (25,9 ha); pada 2024 hilang 2,5 ha.
  - **terkonfirmasi** (hitungan). Keterbatasan: piksel 10–30 m, kelas WorldCover punya galat, dan kategori "kehilangan" Hansen tidak sama dengan deforestasi permanen.
- **Reklamasi:**
  - Reklamasi yang diduga ilegal di Setokok, ±100 ha "menurut informasi sementara", dikaitkan dengan "kebutuhan suplai energi listrik" (IDN Times, 14 Sep 2025). **pers**
  - Mongabay (7 Okt 2025): reklamasi "tepat di sebelah keramba lobster" BPBL Batam, dan pulau "sedang dipersiapkan untuk pembangunan pembangkit listrik skala besar". BP Batam menyebut izinnya "kemungkinan… masih berada di… PSDKP KKP". PSDKP menyatakan kewenangan izin reklamasi kini ada di BP Batam "sesuai amanat PP 25 tahun 2025". **pers**
  - Belum diketahui apakah reklamasi itu bagian dari poligon PKKPR KI Batamindo 2.
- **PLTU di lokasi:** ada subkontraktor "pembangunan PLTU Pulau Setokok di kawasan industri Batamindo" yang didenda karena memakai TKA ilegal (Gokepri, 4 Apr 2026). Ini menunjukkan konstruksi sudah berjalan. **pers**
- **Status PSN:** **belum terverifikasi**. Penilaian sistem Amdalnet untuk proyek ini menetapkan kewenangan pada Kabupaten/Kota, bukan Pusat.

### 2.5 Batam: rezim pelepasan hutan

- Perpres 21/2025 tentang Penataan Penyediaan Lahan di KPBPB Batam memberi Kepala BP Batam wewenang mengajukan pelepasan kawasan hutan ke Menteri Kehutanan. Kepala BP Batam: untuk hutan lindung "cukup rekomnya dari Kepala BP Batam". Auriga Nusantara membantah Perpres itu memberi kewenangan pelepasan (Mongabay, 19 Mei 2025). **pers**. Teks Perpres belum dibaca.
- Data FWI tentang Batam: hutan lindung 22.740 ha, hutan produksi 2.362 ha, hutan konservasi 3.546 ha. Pada 2018 ±330 ha HL Batam menjadi bukan kawasan hutan (Mongabay, 19 Mei 2025 dan 19 Jan 2026). **pers**
- Pembukaan ±12 ha di HL Tanjung Kasam (Kabil, Nongsa), tanah urugnya dipakai untuk reklamasi galangan kapal. Gakkum Kemenhut masih mengumpulkan informasi (Mongabay, 19 Jan 2026). **pers**. Kasus ini **tidak** dikaitkan dengan data center.
- **Tidak ditemukan** SK pelepasan atau perubahan fungsi kawasan hutan yang menyebut KEK Nongsa, Kabil, Setokok, atau data center.

### 2.6 Jawa Barat: BDx CGK4, Jatiluhur (Purwakarta)

- **AMDAL** (Amdalnet ID 13109, reg. 6a33c6960a997): pemrakarsa PT Starone Mitra Telekomunikasi, KBLI 63112. Kewenangan berada di kabupaten.
  - Pengumuman di Amdalnet: 28 Agu–11 Sep 2026.
  - Pengumuman koran (Tribun Jabar, 29 Mei 2026): "Seluas 85.801,24 m²", dengan tanggapan dibatasi 10 hari kerja.
  - Hasil penapisan OSS (18 Jun 2026): "Luas Lahan Terbangun: 8.58 ha". Kolom skala di pengumuman tertulis "85800.00 ha", tampaknya salah satuan.
  - Kolom kawasan lindung diisi "N". Status alur sistem: "amdal.skkl-publish" (diperbarui 23 Okt 2026). Penanda ini **bukan bukti** SKKL sudah terbit.
  - Surat pernyataan pemrakarsa (Agu 2026): lokasi di Desa Jatiluhur dan **Desa Cikaobandung**; ada pembuangan air limbah ke badan air sehingga wajib persetujuan teknis BMAL; wajib Andalalin.
  - Status: **terkonfirmasi**
- **PKKPR No. 25112510213214010, 25 Nov 2025:** 55.800,55 m² di Jl. Lurah Kawi, Desa Jatiluhur, terdiri atas 21 titik koordinat. PKKPR "bukan merupakan hak atas tanah", dan dapat batal bila kegiatan menimbulkan "kerusakan lingkungan". **terkonfirmasi**
- **Status kawasan hutan:** peta "Kawasan Hutan" dalam ANDAL/RKL-RPL pemrakarsa (dasar Kepmen LHK 399/2024; sumber Peta Kawasan Hutan KLH) menempatkan lokasi di **APL**. Kawasan HPT/HP terdekat berjarak beberapa kilometer. **terkonfirmasi** (peta pemrakarsa, belum dicek silang dengan SIGAP Kemenhut)
- **Sempadan atau sabuk hijau waduk:** tepi poligon PKKPR berjarak ±1.954 m dari poligon OSM Waduk Jatiluhur dan ±1.732 m dari bendungan. Dengan jarak itu, persil PKKPR berada di luar sempadan 50 m. **terkonfirmasi** (hitungan). Batasnya, poligon OSM tidak sama dengan batas genangan muka air banjir, dan sisa ±3 ha area AMDAL (termasuk di Cikaobandung) belum diketahui koordinatnya.
- **Status tanah:** "informasi awal" DPRD Jabar menyebut lahan "milik swasta atau perorangan", bukan aset pemerintah dan bukan kawasan BPJT/PJT II (MQ Iswara, Warta Ekonomi, 6 Okt 2026). **pers**. Belum ada konfirmasi BPN.
- **Tutupan lahan di persil PKKPR (5,47 ha):** WorldCover 2021 mencatat terbangun 3,57 ha, pohon 1,29 ha, rumput 0,61 ha, dan pertanian 0,03 ha. Hansen mencatat tutupan pohon ≥30% tahun 2000 sebesar 0 ha. **terkonfirmasi** (hitungan). Kemungkinan ini lahan kampus CGK4 tahap 1 yang sudah ada sejak 2024. **belum terverifikasi**
- **Analisis koridor Jl. Ir. H. Juanda** (kotak 1.196 ha): perubahan vegetasi ke lahan terbuka sebesar 21,2 ha pada 2019–2026, tanpa pembukaan besar sampai Agu 2026. Persil PKKPR hanya sebagian masuk kotak ini. **terkonfirmasi** (analisis internal)

### 2.7 Jawa Barat: klaster lain (Karawang/Bekasi/Cikarang)

- **Amdalnet Kab. Bekasi, ID 13273:** Gedung Pusat Data (JKT O3), PT Graha Teknologi Nusantara, Jl. Mataram No. 8, Desa Cibatu, Cikarang Selatan. Lahan ±40.000 m², "Kondisi saat ini dilapangan belum terbangun", kawasan lindung "N". Pengumuman 4–18 Sep 2026. Jenis tutupan sebelumnya (sawah atau bukan) **tidak disebut**. **terkonfirmasi**
- **Karawang:** SSIA menargetkan penjualan ±10 ha lahan data center di kawasan industrinya hingga akhir 2026 (Bisnis, 7 Sep 2026). **pers**
- **Alih fungsi sawah Karawang:** 1.200 ha dalam 2021–2026 menjadi industri dan permukiman; target LP2B 45.000 ha (bernas.id, 17 Agu 2026). **belum terverifikasi** (artikel berbantuan AI, angkanya tidak konsisten)
- **Tidak ditemukan** data center di Karawang, Bekasi, atau Purwakarta yang terbukti dibangun di atas sawah atau LP2B. Di Amdalnet, entri berkategori data center untuk keempat kabupaten/kota hanya dua: BDx dan JKT O3.

---

## 3. Yang tidak diketahui (celah data)

1. Koordinat seluruh area AMDAL BDx (8,58 ha, dua desa), status SKKL, dan isi ANDAL (bab rona lingkungan: vegetasi, sempadan sungai/saluran).
2. Batas resmi sempadan atau *greenbelt* Waduk Jatiluhur yang ditetapkan menteri atas usulan PJT II. Teks Perda RTRW Purwakarta yang berlaku: **tidak ditemukan**. Klaim "Perda 2/2026" belum terverifikasi.
3. Peta hutan lindung resmi (SK kawasan hutan Kepri) yang ditumpangsusunkan dengan batas KEK Nongsa, persil EGSB, dan DTA Waduk Nongsa. Ada atau tidaknya SK pelepasan atau tukar-menukar untuk KEK: **tidak ditemukan**.
4. Dokumen lingkungan EGSB/EGS (SKKLH yang diklaim BP Batam) dan Amdal kawasan KEK Nongsa: **tidak ditemukan** di Amdalnet.
5. Lokasi persil DayOne di Kabil dan data tutupan lahannya: **tidak ditemukan**.
6. Batas dan luas reklamasi Setokok, kaitannya dengan PKKPR Batamindo 2, dan status PKKPRL: **tidak ditemukan**. Klaim PSN: belum terverifikasi.
7. Pernyataan Kemenhut, KLH, atau Pemprov Jabar yang khusus membahas lahan atau habitat untuk data center: **tidak ditemukan**. Posisi WALHI Riau/Kepri soal lahan data center: **tidak ditemukan**.
8. Teks Permen PUPR 7/2023 (Pasal 105A–105E, 109) dan Perpres 21/2025 belum dibaca langsung karena server JDIH menolak atau gagal (403/503).

---

## 4. Kalimat siap pakai untuk brief

1. "PKKPR data center BDx di Jatiluhur (25 November 2025) mencakup 5,58 ha yang berjarak sekitar 2 km dari tepi waduk. Peta pemrakarsa sendiri menempatkannya di Areal Penggunaan Lain, sementara AMDAL-nya mencakup 8,58 ha di dua desa yang batasnya belum dipublikasikan." *Sumber: PKKPR 25112510213214010 dan peta Kawasan Hutan di Amdalnet ID 13109; hitungan jarak sendiri terhadap OSM. Status: terkonfirmasi.*
2. "Dokumen AMDAL Kawasan Industri Batamindo 2 di Pulau Setokok, yang mencadangkan data center 625 MW dan PLTU 2.730 MW, mencantumkan gangguan ekosistem mangrove, vegetasi, dan satwa liar sebagai dampak potensial. Poligon izin ruangnya memuat sekitar 5–7 ha mangrove." *Sumber: Amdalnet ID 5240; PKKPR 13022510312171180; ESA WorldCover 2020/2021. Status: terkonfirmasi.*
3. "Pada 30 November 2026, lumpur dari pembukaan lahan proyek AI data center di Sambau, Nongsa, merendam enam rumah di kampung tua Teluk Mata Ikan dan mengeruhkan laut hingga sekitar 500 meter. Kejadian serupa pernah dicatat pada 2024 dari proyek Pusat Data Nasional." *Sumber: Liputan6, 1 Des 2026; Ulasan.co, 9 Jul 2024. Status: pers.*
4. "Operator air Batam sendiri mengakui pematangan lahan di sekitar Nongsa mengurangi daerah tangkapan Waduk Nongsa, yang luas permukaan airnya sepanjang 2026 di bawah median 2019–2025." *Sumber: Kompas/Ulasan.co, 14 Okt 2026 (pers); analisis Sentinel-2 internal (terkonfirmasi).*
5. "Hingga 2 Desember 2026 tidak ada pengumuman AMDAL atau UKL-UPL untuk data center di Nongsa di Amdalnet, sementara BP Batam menolak membuka nomor izin lingkungan proyek data center di sana." *Sumber: API Amdalnet (terkonfirmasi); surat BP Batam 23 Nov 2026 via MediaCyberNews (belum terverifikasi).*

---

## 5. Sumber

**Primer (dibaca langsung)**
- API Amdalnet: Kota Batam: https://amdalnet.kemenlh.go.id/api/announcement-by-filter?provName=KEPULAUAN%20RIAU&kotaName=KOTA%20BATAM&page=1&limit=50&sort=DESC . Kab. Purwakarta/Bekasi/Karawang dan Kota Bekasi: parameter `provName=JAWA%20BARAT&kotaName=KABUPATEN%20PURWAKARTA` (dst.). Entri 5240, 13109, dan 13273, beserta lampirannya (PKKPR, penapisan OSS, peta kawasan hutan, surat pernyataan, bukti koran) diunduh lewat `.../api/stream-file?path=...`.
- PKKPR 13022510312171180 (Batamindo 2) dan 25112510213214010 (BDx): salinan teks di `satelit/persil/`.
- ESA WorldCover v100/v200: https://esa-worldcover.s3.eu-central-1.amazonaws.com/ ; Hansen GFC-2024-v1.12: https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/ ; poligon OSM Waduk Jatiluhur (R6495627) dan bendungan (W450204505) lewat Nominatim.
- Analisis internal: `satelit/RINGKASAN.md`, `satelit/persil/parcel_lc_result.json`.

**Resmi, sekunder**
- JDIH Kemenko Marves, Permen PUPR 7/2023: https://jdih.kemenkoinfra.go.id/permen-pupr-72023-perubahan-kedua-atas-permen-pupr-no-27prtm2015-tentang-bendungan
- PP 68/2021 (KEK Nongsa): https://peraturan.bpk.go.id/Details/169057 ; Setkab: https://setkab.go.id/pemerintah-terbitkan-pp-kek-batam-aero-technic-dan-kek-nongsa-digital-park/

**Pers**
- Liputan6, 1 Des 2026: https://www.liputan6.com/regional/read/8346020/lumpur-proyek-data-center-batam-rendam-rumah-warga
- Ulasan.co, 9 Jul 2024: https://ulasan.co/pantai-teluk-mata-ikan-nongsa-tercemar-lumpur-proyek-pdn/ ; 14 Okt 2026: https://ulasan.co/pt-abh-akui-cut-and-fill-ganggu-tangkapan-air-waduk-nongsa/
- Kompas, 14 Okt 2026: https://regional.kompas.com/read/2026/10/14/182613178/krisis-air-teluk-mata-ikan-batam-warga-pakai-air-laut-untuk-sanitasi-abh
- Batam Pos, 7 Agu 2026: https://metropolis.batampos.co.id/waduk-nongsa-menyusut-25-meter-bp-batam-siapkan-berbagai-jurus/
- CNA Indonesia, 25 Feb 2026: https://www.cna.id/indonesia/batam-dorong-ekonomi-digital-lewat-pusat-data-dan-pelatihan-ti-tapi-kesenjangan-sdm-membayangi-44786
- detikFinance, 27 Sep 2024: https://finance.detik.com/infrastruktur/d-7560289/usulan-6-kek-disetujui-target-investasi-rp-1-089-t
- Mongabay: 19 Mei 2025 https://www.mongabay.co.id/2025/05/19/hutan-batam-bakal-terus-terbabat-demi-alasan-investasi/ ; 7 Okt 2025 https://mongabay.co.id/2025/10/07/nasib-nelayan-batam-ketika-laut-tercemar-proyek-reklamasi/ ; 19 Jan 2026 https://mongabay.co.id/2026/01/19/kala-hutan-lindung-di-batam-terus-tergerus/
- IDN Times, 14 Sep 2025: https://sumut.idntimes.com/news/sumatera-utara/kunjungan-gibran-dibayangi-reklamasi-bermasalah-di-setokok-batam-00-44p9x-cvgzk0
- Gokepri, 4 Apr 2026: https://gokepri.com/pekerjakan-tka-ilegal-di-proyek-pltu-batam-pt-sbi-kena-denda-rp-330-juta/
- Warta Ekonomi, 6 Okt 2026: https://wartaekonomi.co.id/read639176/dprd-jabar-soroti-perizinan-dan-lahan-proyek-pusat-data-ai-bdx-di-jatiluhur
- Bisnis, 7 Sep 2026: https://market.bisnis.com/read/20260907/192/2002148/surya-semesta-ssia-pacu-penjualan-10-ha-lahan-dari-data-center-di-karawang

**Belum terverifikasi**
- MediaCyberNews, 24 Nov 2026: https://www.mediacybernews.com/bp-batam-klaim-data-center-nongsa-berizin-lengkap-tapi-tolak-buka-nomor-dokumen-dalih-informasi-dikecualikan/
- Project Multatuli (berbayar, belum dibaca): https://projectmultatuli.org/lumpur-tebal-di-antara-proyek-pusat-data-nasional-yang-mangkrak-di-batam/
- bernas.id, 17 Agu 2026: https://bernas.id/nasional/news/karawang-kunci-lumbung-padi-nasional-lewat-perlindungan-lp2b
- Tempo, reklamasi Setokok (403, belum dibaca): https://www.tempo.co/lingkungan/reklamasi-diduga-ilegal-berlangsung-di-sisi-lain-pulau-yang-dikunjungi-gibran-2069600
