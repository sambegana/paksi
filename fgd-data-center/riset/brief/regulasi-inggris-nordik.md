# Regulasi pusat data di Inggris dan Nordik: air, lahan, energi, panas, dan siapa yang menanggung bebannya

Disusun 2 Desember 2026 untuk kertas kebijakan WALHI. Cakupan: Inggris (terutama England), Denmark, Norwegia, Swedia, Finlandia. Aturan UE (EED 2023/1791, Regulasi Delegasi 2024/1364) hanya disebut sebagai konteks.

Status setiap klaim:
- **terkonfirmasi**: teks primer dibaca langsung (legislasi, keputusan, dokumen atau siaran resmi lembaga).
- **pers**: media atau firma hukum kredibel; teks primer tidak berhasil dibuka.
- **belum terverifikasi**: cuplikan mesin pencari, sumber tunggal, atau sumber yang bertentangan.

**Catatan akses.** committees.parliament.uk (termasuk bukti tertulis Environment Agency), regjeringen.no, valtioneuvosto.fi, vm.fi, datacenterdynamics.com, dan computerweekly.com menolak akses (403/Cloudflare). Teks undang-undang di finlex.fi tidak terbaca (JavaScript). Isi dari sumber-sumber itu bertanda **pers** atau **belum terverifikasi**.

**Pesan inti.** Tidak satu pun dari lima yurisdiksi ini punya rezim izin air khusus pusat data. Pengendalian yang benar-benar bekerja ada di **listrik** (antrean sambungan jaringan) dan **panas buang**. Inggris memilih jalur percepatan: status infrastruktur kritis, opsi jalur NSIP dengan "praduga persetujuan", dan zona AI dengan diskon listrik. Norwegia dan Denmark justru berbalik ke pengendalian pada akhir 2026: reservasi jaringan dihentikan sementara, skema lisensi disiapkan, dan pusat data ditaruh di belakang antrean. Swedia dan Finlandia mencabut keringanan pajak listrik untuk pusat data.

---

## 0. Tabel ringkas (yurisdiksi × dimensi)

| | (a) Air | (b) Lahan & tata ruang | (c) Energi & karbon | (d) Limbah & panas | (e) Kumulatif | (f) Data | (g) Beban warga | (h) Penegakan |
|---|---|---|---|---|---|---|---|---|
| **Inggris** | Izin abstraksi umum (>20 m³/hari); DC pakai air jaringan, tanpa lapor wajib | CNI 2024; opsi NSIP (SI 2026/13); draf NPS ≥100 MW, "praduga persetujuan" | 73 GW DC antre; *commitment fee* diusulkan | Izin genset (uji ≤50 jam/thn); panas cukup "dipertimbangkan" | Tak ada batas; kajian kumulatif air (draf NPS) | Sukarela; wajib terbatas jalur NSIP | Diskon listrik AIGZ ≤£24/MWh | Banding sabuk hijau dikabulkan; Iver: "serious logical error" |
| **Norwegia** | Tidak ditemukan | DC bukan "industri" (tafsir); Ertsmyra dibatalkan | Registrasi ≥0,5 MW; pajak penuh sejak 2023; jeda Statnett | Kajian panas >2 MW; DC kebal perintah wajib | Antre 9.100 MW; lisensi 2027 | Daftar operator, tanpa konsumsi | Biaya jaringan lebih besar bagi konsumen besar (rencana) | Keberatan warga diterima Statsforvalteren |
| **Swedia** | Tidak ditemukan; DC sendiri tak wajib izin lingkungan | Rencana detail kota; tak ada rencana nasional | Potongan pajak dicabut Juli 2023; antre 5.500 MW | Izin genset: lapor PUE & upaya panas | Tidak ditemukan | Lapor ke basis data UE (≥500 kW) | Subsidi tak pernah dievaluasi (audit) | Syarat izin; audit Riksrevisionen |
| **Denmark** | Tidak ditemukan | Rencana lokal; tak ada arahan nasional | Jeda Energinet Mar–Okt 2026; DC di belakang antrean | DC >1 MW wajib manfaatkan panas (BEK 1167/2025) | Antre ±14 GW vs puncak ±7 GW | Tak ada data per fasilitas | Konsumen lain didahulukan | Tidak ditemukan |
| **Finlandia** | Drainase tapak wajib izin Water Act | YVA; LVV hentikan kerja tapak Google | Pajak listrik DC naik ke kelas umum (Juli 2026) | Panas sukarela (Fortum–Microsoft) | Izin nasional baru dituntut oposisi | Lapor ke basis data UE | Pajak setara rumah tangga, ada refund ≤€30 juta | Perintah LVV; laporan polisi |

---

## 1. Inggris

### (a) Air
- Pengambilan air permukaan atau air tanah lebih dari **20 m³ per 24 jam** wajib berizin; di bawah itu dibebaskan (Water Resources Act 1991 s.27, "Rights to abstract small quantities") (**terkonfirmasi**, legislation.gov.uk). Tidak ada ketentuan khusus untuk pusat data.
- Bukti tertulis Environment Agency (DCU0093) kepada Environmental Audit Committee: EA tidak mengatur DC sebagai sektor, kebanyakan DC memakai air jaringan publik sehingga umumnya tidak perlu izin abstraksi, dan **tidak ada pelaporan atau pemantauan wajib konsumsi air DC**. Water UK (DCU0037) dan Affinity Water (DCU0083) menyebut permintaan DC tidak masuk proyeksi kebutuhan air maupun WRMP24 (**belum terverifikasi**: halaman diblokir, isi dari cuplikan pencarian).
- **Prioritas air minum:** perusahaan air tidak wajib memberi sambungan baru untuk keperluan non-domestik bila hal itu mengancam kemampuannya memenuhi kewajiban domestik saat ini dan "probable future" (Water Industry Act 1991 s.55(3)) (**terkonfirmasi**). Inilah satu-satunya rem hukum yang mendahulukan rumah tangga.
- *National Framework for Water Resources 2025*, §9.4, mengakui sebagian perusahaan air **sudah menolak permohonan air dari DC**. Pemerintah masih "considering" kewajiban kajian opsi sumber air untuk DC baru dan membantu MOSL menyiapkan *dashboard* konsumsi air DC (**terkonfirmasi**, gov.uk; diperbarui 25 November 2026).
- **Status laporan "Water use in data centre and AI".** Penulis utama: Rich Kenny, Co-Chair Planetary Impact Working Group, **Government Digital Sustainability Alliance (GDSA)**, forum pemerintah–pemasok di bawah strategi keberlanjutan digital Defra. PDF-nya di-*host* di assets.publishing.service.gov.uk (2025) (**terkonfirmasi**). Ini **bukan kebijakan resmi pemerintah**; tidak ditemukan halaman publikasi atau tanggapan resmi. Lampiran 1 merekomendasikan pelaporan **air, energi, dan karbon wajib berbasis lokasi untuk DC >1 MW** (dengan rincian air minum vs non-minum), revisi National Framework 2025 dan WRMP, pembatasan DC baru di wilayah "seriously water stressed", dan target menghapus air minum untuk pendinginan (**terkonfirmasi**). Sampai Desember 2026 **pelaporan wajib >1 MW belum diadopsi**; yang ada hanya imbauan Covenant dan syarat jalur NSIP (lihat (f)).

### (b) Lahan, habitat, tata ruang
- **CNI:** pusat data ditetapkan sebagai Critical National Infrastructure pada September 2024 (draf NPS para 43) (**terkonfirmasi**). Penetapan ini tidak mengubah hukum perencanaan (**pers**, CMS).
- **NSIP:** **SI 2026/13** (*Infrastructure Planning (Business or Commercial Projects) (Amendment) Regulations 2026*) menambahkan "data centres" ke proyek yang **boleh diminta** masuk rezim Planning Act 2008 lewat arahan **s.35** (**terkonfirmasi** keberadaannya; isi pasal tidak terbaca). Pengembang yang memilih; menteri yang memutus, bukan pemerintah daerah (**pers**, CMS 16 Januari 2026).
- **Draf NPS Pusat Data** ("Initial Proposal", Oktober 2026; telaah parlemen 28 Oktober 2026–17 Februari 2027) (**terkonfirmasi**): ambang indikatif **≥100 MW beban TI** (para 24–28), dan menteri memulai dari **"presumption of consent"** (para 81–84): dampak residual setelah mitigasi "unlikely to outweigh the need". Pengecualiannya hanya situs Habitat yang tak bisa dimitigasi, risiko kesehatan/keselamatan, habitat tak tergantikan, dan **Green Belt**.
- **AI Growth Zones (AIGZ):** *Delivering AI Growth Zones* (13 November 2025, CP 1440) menjanjikan tim perencanaan £4,5 juta, *call-in* oleh menteri, dan pemangkasan waktu DCO dari 18 ke 12 bulan, **tanpa menyebut air atau syarat lingkungan sama sekali** (**terkonfirmasi**). Ada lima AIGZ (Covenant, **terkonfirmasi**): Culham, Cobalt Park, Anglesey, Bridgend, Lanarkshire (**pers**, WilmerHale).
- **Sabuk hijau.** Banding Bedmond Road, Abbots Langley (APP/P1940/W/24/3346061, 12 Mei 2025): menteri mengabulkan DC hingga 84.000 m² yang ditolak Three Rivers DC, menilai lahannya **"grey belt"** (para 42) dan menerima analisis pasokan air inspektur (para 52) (**terkonfirmasi**). Court Lane, Iver (Desember 2024) dan Woodlands Park, Iver (Juli 2025) juga dikabulkan lewat banding (**pers**).

### (c) Energi dan karbon
- Ofgem, konsultasi *Curate – Demand Connections Reform* (29 Juli 2026): kontrak permintaan dalam antrean naik dari 41 GW (November 2024) ke 125 GW (Juni 2025), **±73 GW di antaranya DC**; beban puncak Inggris Raya 2025 hanya 45 GW. Usulannya **commitment fee** untuk DC >40 MW sebesar 2,5–7,5% belanja modal (±£237.500–712.500 per MW) sejak penerimaan tawaran Gate 2, ditambah *milestone*; DC yang gagal kehilangan posisi antrean (**terkonfirmasi**). Persetujuan Ofgem atas reformasi Gate 2 NESO (April 2025) bersumber **pers**.
- Draf NPS: sambungan jaringan bukan prasyarat permohonan (para 187); pembangkit di belakang meter boleh dipakai bila jaringan terbatas (para 157) (**terkonfirmasi**).
- Data Centre Covenant (HM Treasury, 28 Oktober 2026): PUE ≤1,3 untuk fasilitas baru, "fair share" biaya energi, dan pencadangan kapasitas jaringan untuk DC strategis. **Tidak mengikat**, kecuali bagi DC "strategis" yang meminta dukungan tambahan (**terkonfirmasi**).

### (d) Limbah, material, panas
- Genset cadangan wajib izin lingkungan EA (draf NPS para 234, 238; Environmental Permitting Regulations 2016) (**terkonfirmasi**). Genset murni darurat dikecualikan dari kontrol *specified generator* tetapi tetap tergolong Medium Combustion Plant, dengan uji **maksimal 50 jam/tahun per genset** (gov.uk, *Specified generator: when you need a permit*) (**terkonfirmasi**).
- Panas buang: draf NPS para 155 hanya meminta pemohon "consider" pemanfaatan panas dan menjelaskan bila tidak layak. Covenant menyebut "wherever practical" (**terkonfirmasi**). Zonasi jaringan panas (Energy Act 2023 Part 8) menyebut DC sebagai sumber panas potensial, tetapi regulasi pelaksananya belum terkonfirmasi berlaku (**pers**).
- Refrigeran (F-gas), limbah elektronik: **tidak ditemukan** aturan khusus DC.

### (e) Beban kumulatif
**Tidak ditemukan** batas kumulatif atau kuota wilayah. Draf NPS para 426 meminta pemohon menilai efek kumulatif penggunaan air dalam DAS (**terkonfirmasi**), tetapi ini kewajiban kajian, bukan ambang.

### (f) Keterbukaan data
Draf NPS mewajibkan pemohon jalur NSIP mengungkap perkiraan konsumsi air tahunan dan harian puncak (para 419) serta punya "agreed plan" untuk laporan tahunan air dan energi kepada pemerintah (para 136) (**terkonfirmasi**). Di luar jalur NSIP, pelaporan sukarela (Covenant: "encouraged") (**terkonfirmasi**).

### (g) Beban pada pengguna lain dan warga
Diskon listrik AIGZ untuk situs 500 MW: hingga £24/MWh (Skotlandia), £16/MWh (Cumbria), £14/MWh (North East). Diskon berlaku mulai April 2027, "subject to legislative timetables". Dokumen pemerintah mengklaim "no additional cost for other electricity billpayers" (**terkonfirmasi**). The Register menilai, bila pemerintah yang menutup diskon itu, pembayar pajaklah yang mensubsidi (**pers**, 18 November 2025).

### (h) Penegakan, partisipasi, pengadilan
Foxglove dan Global Action Plan menggugat persetujuan DC 90 MW Woodlands Park, Iver. Pada 19 Januari 2026 pemerintah mengakui **"serious logical error"**: penapisan AMDAL bersandar pada komitmen energi rendah karbon yang tidak diikat dalam syarat izin. High Court memberi izin gugatan pada 22 Januari 2026 (**pers**, Leigh Day). Perkara berakhir dengan janji pengembang menjadikan komitmen itu kewajiban yang bisa ditegakkan pemerintah daerah (**pers**, WilmerHale). Laporan inkuiri EAC soal keberlanjutan DC belum terbit (**pers**).

### Kritik
1. **Pengawasan lokal melemah dua kali**: pengembang memilih NSIP (menteri yang memutus), lalu menteri memulai dari praduga persetujuan. Air **tidak** termasuk alasan pengecualian; sabuk hijau termasuk, padahal banding-banding di sabuk hijau sudah dikabulkan menteri.
2. **Percepatan tanpa data**: defisit air hampir 5 miliar liter/hari pada 2050 diakui, tetapi pelaporan air DC tetap sukarela.
3. **Kasus Iver**: komitmen hijau yang tak diikat hukum dipakai untuk menghindari AMDAL, dan baru terkoreksi karena digugat masyarakat sipil.

**Sumber Inggris:**
- https://assets.publishing.service.gov.uk/media/688cb407dc6688ed50878367/Water_use_in_data_centre_and_AI_report.pdf (dan lampiran 1: …/688cb41cdc6688ed50878368/…)
- https://www.legislation.gov.uk/ukpga/1991/57/section/27 ; https://www.legislation.gov.uk/ukpga/1991/56/section/55 ; https://www.legislation.gov.uk/uksi/2026/13/contents/made
- https://www.gov.uk/government/publications/national-framework-for-water-resources-2025-water-for-growth-nature-and-a-resilient-future (bab 9)
- https://assets.publishing.service.gov.uk/media/6ae37e6183b993d8d93eb7d4/draft-national-policy-statement-for-data-centres.pdf
- https://www.gov.uk/government/publications/data-centre-covenant/the-data-centre-covenant ; https://www.gov.uk/government/publications/delivering-ai-growth-zones/delivering-ai-growth-zones
- https://www.ofgem.gov.uk/sites/default/files/2026-07/Proposed-data-centre-connection-reforms-curate-consultation-document.pdf
- https://www.gov.uk/guidance/specified-generator-when-you-need-a-permit
- https://assets.publishing.service.gov.uk/media/6821f977c66deec8488f7f42/Recovered_appeal_-_land_off_Bedmond_Road__Abbots_Langley.pdf
- Leigh Day (26 Januari 2026), WilmerHale (16 November 2026), The Register (18 November 2025); committees.parliament.uk/writtenevidence/170495 (tidak bisa dibuka)

---

## 2. Norwegia (anggota EEA, bukan UE)

### (a) Air
**Tidak ditemukan** aturan khusus DC soal pengambilan air, air tanah, atau prioritas air minum.

### (b) Lahan, habitat, tata ruang
- Tafsir kementerian (8 September 2026, ref. 26/2656): DC **tidak otomatis termasuk "industri"** dalam rencana tata ruang (plan- og bygningsloven § 12-5) (**belum terverifikasi**, cuplikan; halaman diblokir).
- **Statsforvalteren i Agder membatalkan** perubahan rencana detail kawasan usaha Ertsmyra (Sirdal) untuk pusat data (November 2026). Kota memakai prosedur sederhana § 12-14, padahal seharusnya proses biasa dengan dengar pendapat publik. Kajian dampak (konsekvensutredning) tingkat proyek juga tidak ada, termasuk untuk energi, emisi, kebisingan, dan alam (**terkonfirmasi**, statsforvalteren.no).
- Strategi DC (27 Juni 2025) meminta pembangunan hemat lahan dan menghindari kawasan bernilai lingkungan nasional/regional (**pers**). Natura 2000 tidak berlaku di Norwegia.

### (c) Energi dan karbon
- **Registrasi wajib**: *Forskrift om datasenter* **FOR-2024-12-18-3313** (dasar: ekomloven, lov 13. desember 2024 nr. 76), berlaku **1 Januari 2025**, diubah FOR-2026-06-22-1320. Ambang **0,5 MW** (§ 1-2); daftar ke Nkom **sebelum** beroperasi (§ 1-3); operator lama paling lambat 1 Juli 2025 (§ 4-2). Isi registrasi antara lain lokasi fisik, layanan, pelanggan instansi pemerintah, **perkiraan persentase listrik untuk kripto**, dan **daya berlangganan** (**terkonfirmasi**, Lovdata). Tujuannya **keamanan nasional**, bukan lingkungan (Bab 2).
- **Pajak listrik**: sejak 1 Januari 2023 DC membayar tarif penuh; kripto sudah dikecualikan dari tarif rendah sejak 2019 (**pers**, cuplikan dokumen Storting/pemerintah). Usulan menaikkan pajak lebih lanjut (Dokument 8:105 S (2025–2026)) hanya didukung minoritas komite (Innst. 183 S, 26 Maret 2026) (**terkonfirmasi**).
- **Energiloven § 3-8** (lov 19. juni 2026 nr. 37, berlaku 1 Juli 2026): Raja dalam Dewan dapat memerintahkan operator jaringan **mendahulukan sambungan konsumen tertentu demi keamanan nasional**. Kapasitas yang sudah dipakai pelanggan lain tidak boleh dicabut (**terkonfirmasi**, Lovdata).
- **Statnett menghentikan reservasi kapasitas baru untuk DC sejak 9 November 2026** sampai paling lambat 1 Agustus 2027 (tersambung 800 MW, direservasi 4.200 MW, antre 9.100 MW; beban puncak ±25.000 MW). Pemerintah mengumumkan **skema lisensi** untuk DC baru dan lama (target musim gugur 2027), memprioritaskan pertahanan, kesehatan, telekomunikasi, keuangan, dan AI domestik; **kripto tidak memenuhi syarat** (**pers**, 10 November 2026; siaran regjeringen.no diblokir).

### (d) Limbah, material, panas
Energiloven § 7-2 huruf e mewajibkan **kajian biaya-manfaat pemanfaatan panas buang untuk DC >2 MW**, yang harus disetujui kementerian sebelum konstruksi (§ 7-4). Aturan pelaksananya **FOR-2024-09-25-2263**, berlaku 1 April 2025. **Tetapi § 7-4 kalimat terakhir mengecualikan DC dari kewenangan kementerian memerintahkan pemanfaatan panas**, sekalipun kajian menunjukkan manfaat lebih besar dari biaya. Pasal-pasal ini sudah diubah lewat lov 19. juni 2026 nr. 38, yang belum berlaku (**terkonfirmasi**, Lovdata). Arah perubahannya (penurunan ambang, kewajiban lebih ketat) bersumber **pers**.

### (e) Beban kumulatif
Belum ada batas formal, tetapi jeda Statnett adalah pengakuan de facto bahwa daya dukung jaringan terlampaui. NVE: konsumsi DC ±3 TWh/tahun bisa menjadi ±25 TWh pada 2035, sementara surplus tahun normal ±15 TWh (**pers**).

### (f) Keterbukaan data
Nkom menerbitkan daftar operator **komersial** saja (per 7 Agustus 2026: 115 DC, 61 operator komersial) (**pers**, Fafo). Registri tidak memuat **konsumsi energi atau air aktual**.

### (g) Beban pada warga
Pemerintah berencana membebankan porsi biaya jaringan dan sistem yang lebih besar kepada konsumen besar baru. NVE memperingatkan harga listrik 2035 bisa 35–55% lebih tinggi dari proyeksi sebelumnya (**pers**).

### (h) Penegakan dan partisipasi
Pembatalan Ertsmyra lahir dari keberatan warga (lihat (b)). Nkom mengawasi registrasi dengan denda administratif (§ 3-2) (**terkonfirmasi**).

**Sumber Norwegia:** lovdata.no/dokument/SF/forskrift/2024-12-18-3313; lovdata.no/dokument/NL/lov/1990-06-29-50 (§ 3-8, § 7-2–7-4); lovdata.no/dokument/SF/forskrift/2024-09-25-2263; stortinget.no (Innst. 183 S (2025–2026)); statsforvalteren.no/nb/agder/nyheter/2026/11/opphever-vedtak-om-datasenter-pa-ertsmyra; cms.law (27 Juli 2026); environmentenergyleader.com (10 November 2026); brusselssignal.eu/2026/11/norway-curbs-data-centre-industry.

---

## 3. Swedia (anggota UE)

### (a) Air
**Tidak ditemukan** aturan air khusus DC. Menurut izin Microsoft di Gävle, **DC itu sendiri tidak wajib izin** menurut miljöbalken bab 9; yang wajib izin hanya pembangkit cadangannya (**terkonfirmasi**, lihat (d)).

### (b) Lahan, habitat, tata ruang
Penempatan DC diatur lewat rencana detail kota (PBL). **Tidak ditemukan** rencana nasional DC atau kasus Natura 2000 khusus DC. Dalam interpelasi 2025/26:414 (April 2026), menteri menyatakan pemerintah tidak berkomitmen membuat rencana nasional DC (**pers**/cuplikan riksdagen).

### (c) Energi dan karbon
- **Potongan pajak energi atas listrik DC dicabut sejak 1 Juli 2023**, termasuk pengembalian pajak terkait pasokan panas/dingin; *norrlandsavdrag* di utara masih mungkin berlaku (Skatteverket, 16 Desember 2022) (**terkonfirmasi**). Dasarnya prop. 2022/23:1, diputus Riksdag 13 Desember 2022 (**pers**); nomor SFS tidak ditemukan.
- Svenska kraftnät (slide 24 November 2025): permohonan kapasitas **DC besar dalam antrean 5.500 MW** di Mälardalen, Gävleborg, Uppsala, dan Stockholm, dibandingkan beban puncak nasional 22.500 MW (Februari 2025) (**terkonfirmasi**).

### (d) Limbah, material, panas
Izin Miljöprövningsdelegationen Länsstyrelsen Dalarna, 1 Juni 2022 (dnr 551-9633-2021), untuk Microsoft Ersbo, Gävle: pembangkit cadangan hingga 300 MW, berlaku sampai 31 Desember 2037. Syaratnya antara lain batas kebisingan, "sträva efter" (berupaya) memakai **hanya bahan bakar fosil-bebas untuk genset pada 2030**, rencana energi tiap 4 tahun, serta **laporan PUE kuartalan** dan langkah pemanfaatan panas buang dalam laporan lingkungan tahunan. Delegasi menilai pengabaian isu panas dalam kajian lokasi sebagai **kekurangan**, merujuk putusan Mark- och miljödomstolen Nacka **M 60-20 (23 Juni 2021)**, tetapi tidak memasang kewajiban panas dan memilih membukanya pada perizinan ulang (**terkonfirmasi**). Perkara M 60-20 kemungkinan menyangkut DC Google di Horndal; media melaporkan pengadilan mensyaratkan energi terbarukan dan penyediaan panas ke jaringan pemanas distrik (**belum terverifikasi** keterkaitannya). Implementasi kewajiban panas EED Pasal 26 di Swedia tidak berhasil diverifikasi.

### (e) Beban kumulatif
**Tidak ditemukan** batas atau rencana nasional.

### (f) Keterbukaan data
**Lag (2025:570)**: DC dengan **beban TI ≥500 kW** wajib melaporkan kinerja energi tiap tahun ke basis data UE (EED Pasal 12), kecuali data rahasia (§ 3) dan DC pertahanan/kesiapsiagaan (§ 4); pelanggaran dikenai perintah dengan denda (§ 7) (**terkonfirmasi**). Parameternya mencakup asupan air (**pers**). Data per fasilitas tidak otomatis terbuka ke publik.

### (g) Beban pada warga
Riksrevisionen menyimpulkan pemerintah tidak pernah mengevaluasi efek subsidi DC terhadap tujuan ekonomi maupun energi. Partai Kiri mencatat hanya segelintir perusahaan yang diuntungkan dan lapangan kerja yang dijanjikan tidak terwujud (betänkande 2022/23:NU11, 16 Februari 2023) (**terkonfirmasi**).

### (h) Penegakan dan pengadilan
Lihat (d).

**Sumber Swedia:** skatteverket.se (berita 16 Desember 2022, "Slopad skattenedsättning för datorhallar"); data.riksdagen.se/dokument/HA01NU11.html; data.riksdagen.se/dokument/sfs-2025-570.html; svk.se (svk-anslutningsprocess-rundabordssamtal-251124.pdf); naturvardsverket.se (2022-06-01-mpd-dalarna.pdf); datacenterdynamics.com (Horndal, tidak dibuka).

---

## 4. Denmark (anggota UE)

### (a) Air
**Tidak ditemukan** aturan khusus DC. Microsoft menyatakan DC-nya di Denmark hanya didinginkan udara luar (**pers**, klaim perusahaan).

### (b) Lahan, habitat, tata ruang
Lokasi ditetapkan lewat *kommuneplantillæg* dan *lokalplan*; di Varde, masukan publik menyoroti kebisingan, cahaya, dan panas buang (**pers**). **Tidak ditemukan** arahan nasional khusus DC.

### (c) Energi dan karbon
- Energinet menghentikan perjanjian sambungan transmisi baru sejak **2 Maret 2026** (DC ±14 GW di antrean transmisi dan ±3 GW di distribusi; beban puncak ±7 GW); jeda dilaporkan dicabut Oktober 2026 (**pers**: Ritzau, Ingeniøren, Dansk Erhverv).
- **Rencana darurat jaringan** menaruh DC di belakang antrean kecuali terbukti "samfundskritisk"; disahkan 1 Oktober dan berlaku 12 Oktober 2026 (**pers**, DCD; teks tidak dibuka).

### (d) Limbah, material, panas
- **BEK nr. 1167 af 2. oktober 2025** (berlaku 11 Oktober 2025, melaksanakan EED 2023/1791). Pusat data dengan **total energi masuk nominal >1 MW** wajib membuat kajian biaya-manfaat saat dibangun atau direnovasi besar (§ 3). Kajian itu harus mencakup solusi pendinginan yang memungkinkan panas ditangkap pada suhu berguna. Lalu **§ 6: "Datacentre skal udnytte overskudsvarme…"** kecuali kajian menunjukkan tidak layak secara teknis atau ekonomis (**terkonfirmasi**, retsinformation.dk). Ini satu-satunya **kewajiban hukum pemanfaatan panas DC** yang terkonfirmasi di kelima yurisdiksi.
- Insentif: **Lov nr. 2606 af 28. december 2021** (berlaku 1 Januari 2022) membentuk skema efisiensi panas buang dengan pembebasan pajak dan wewenang plafon harga (**terkonfirmasi**). Plafon dihapus lewat **lov nr. 738 af 20. juni 2025** karena dinilai menghambat proyek (**pers**). Panas buang berbasis listrik, seperti dari DC, tidak lagi dikenai pajak panas buang (**pers**, PwC). Meta di Odense memasok ±100.000 MWh panas per tahun (**pers**).

### (e) Beban kumulatif
Rasio antrean DC terhadap beban puncak (±14 GW vs ±7 GW) menjadi dasar rencana darurat (**pers**). **Tidak ditemukan** batas kumulatif per wilayah.

### (f) Keterbukaan data
Tidak ada data publik per fasilitas; konsumsi per DC ditutup dengan alasan rahasia dagang. Ditanya soal pembagian konsumsi energi DC, menteri energi menjawab "vi ved det ikke" (kami tidak tahu) (**pers**, Ingeniøren 15 September 2026).

### (g) Beban pada warga
Rencana darurat mendahulukan konsumen lain (**pers**). Perlakuan pajak listrik khusus DC tidak diverifikasi.

### (h) Penegakan dan pengadilan
**Tidak ditemukan** putusan pengadilan khusus DC.

**Sumber Denmark:** retsinformation.dk/eli/lta/2025/1167/pdf; retsinformation.dk/eli/lta/2021/2606/pdf; retsinformation.dk/eli/lta/2025/738 (tidak dibuka); via.ritzau.dk/pressemeddelelse/14813920; ing.dk/holdning/regeringen-regulerer-i-blinde-datacentrenes-hemmelighedskraemmeri-skal-stoppe-nu; datacenterdynamics.com (rencana darurat, tidak dibuka).

---

## 5. Finlandia (anggota UE)

### (a) Air
Dalam kasus Google, **Lupa- ja valvontavirasto (LVV)** menyimpulkan bahwa drainase tapak DC Muhos (±9 km parit baru) **wajib izin menurut Water Act (vesilaki)**. LVV menilai langkah pengapuran tidak cukup mencegah limpasan asam bermuatan logam dari tanah sulfida, dan pemantauan perusahaan sendiri sudah menunjukkan tanda pengasaman (siaran LVV 22 Oktober 2026) (**terkonfirmasi**). **Tidak ditemukan** aturan khusus soal konsumsi air DC.

### (b) Lahan, habitat, tata ruang
- Pada **6 Oktober 2026** LVV memerintahkan **Tuike Finland Oy (Google)** menghentikan pekerjaan persiapan di Muhos dan Kajaani-Otanmäki paling lambat 23 Oktober 2026 sampai AMDAL (YVA) selesai, berdasarkan YVA-laki § 32 ayat 2 (**pers**, siaran LVV 6 Oktober lewat cuplikan). Perusahaan patuh (14 Oktober). LVV lalu meminta rencana pengelolaan air rinci dan laporan tempat berbiak katak *Bufo bufo*; situs Muhos juga belum punya rencana detail yang mengikat (**terkonfirmasi**, siaran LVV 22 Oktober 2026). Hutan yang sudah dibuka: ±330 ha di Muhos dan hampir 200 ha di Kajaani-Otanmäki (**pers**, Yle).

### (c) Energi dan karbon
**HE 156/2025 vp**, disahkan sesuai laporan Komite Keuangan **VaVM 28/2025 vp** (5 Desember 2025): sejak **1 Juli 2026** listrik DC pindah dari kelas pajak II (0,05 sen/kWh) ke kelas I (2,24 sen/kWh). Alasannya: DC adalah jasa, bukan industri, sehingga dikenai pajak "kotitalouksien tapaan" (seperti rumah tangga), dan selisih kelas pajak tergolong bantuan negara. Tambahan penerimaan ±€47 juta/tahun. Pemerintah menyiapkan **skema pengembalian pajak 10 tahun** dengan dampak fiskal maksimal **€30 juta** (**terkonfirmasi**, teks laporan komite via Edilex). Syarat kelas II sebelumnya (PUE ≤1,20 bagi DC yang tak bisa memanfaatkan panas) bersumber **belum terverifikasi** (cuplikan vero.fi).

### (d) Limbah, material, panas
Pemanfaatan panas berjalan sukarela; Fortum menyerap panas buang DC Microsoft (Espoo/Kirkkonummi) mulai 2027 (**pers**, Fortum). Implementasi kewajiban panas EED Pasal 26 di Finlandia tidak terverifikasi.

### (e) Beban kumulatif
Oposisi menuntut **sistem izin nasional untuk DC** demi mencegah kekurangan listrik dan lonjakan harga; usulan ini belum diterapkan (**pers**, Al Jazeera 7 Oktober 2026).

### (f) Keterbukaan data
Pelaporan DC ke basis data UE sudah dimulai (**pers**, judul siaran valtioneuvosto.fi; isi tidak dibuka).

### (g) Beban pada warga
Pajak listrik DC kini setara rumah tangga, tetapi skema pengembalian hingga €30 juta mengembalikan sebagian keringanan (**terkonfirmasi**, VaVM 28/2025).

### (h) Penegakan dan pengadilan
Selain perintah penghentian, LVV mempertimbangkan penegakan administratif dengan **uhkasakko** (denda bersyarat) dan telah **membuat laporan polisi** terkait proyek Muhos (**terkonfirmasi**, siaran LVV 22 Oktober 2026).

**Sumber Finlandia:** sttinfo.fi/tiedote/72435808 (LVV, 22 Oktober 2026); sttinfo.fi/tiedote/72390663 (LVV, 6 Oktober 2026, lewat cuplikan); edilex.fi/mt/vavm20250028; aljazeera.com/news/2026/10/7/finland-orders-halt-to-work-on-google-data-sites-over-environment-concerns; fortum.com/media/2026/05.

---

## 6. Respons investasi

- **Inggris**: pemerintah mengklaim FDI sektor DC **£19,4 miliar** sejak Juli 2024 (draf NPS, mengutip FT fDi Markets) (**terkonfirmasi** sebagai klaim).
- **Norwegia/Denmark**: permintaan melampaui jaringan. Permohonan konsumsi baru ke Statnett pada 2026 ±26.000 MW, tiga perempatnya DC; asosiasi bisnis Abelia memperingatkan "kekacauan birokrasi" akibat skema lisensi (**pers**).
- **Swedia/Finlandia**: pencabutan keringanan pajak tidak menghentikan modal. Google mengumumkan **€13 miliar** di Finlandia (September 2026) (**pers**); antrean DC Swedia 5.500 MW (**terkonfirmasi**). Yang membatasi adalah listrik dan penegakan hukum lingkungan, bukan pajak.

## 7. Penilaian kritis lintas yurisdiksi

1. **Air adalah titik buta bersama.** Di iklim dingin dengan pendinginan udara, air dianggap isu kecil. Inggris, yang mengaku defisit air, hanya meminta data air dari proyek ≥100 MW yang memilih jalur NSIP.
2. **Percepatan Inggris menggeser beban pembuktian** ke warga dan pemerintah daerah: merekalah yang harus membuktikan kerugian, bukan pengembang yang membuktikan daya dukung.
3. **Nordik bergerak dari insentif ke pengendalian**: pajak listrik DC dinaikkan (Swedia 2023, Finlandia 2026), sambungan jaringan dikendalikan berdasarkan manfaat publik (Norwegia, Denmark 2026). Namun registri Norwegia memuat data keamanan, bukan konsumsi sumber daya, dan Denmark mengaku tidak tahu konsumsi DC-nya.
4. **Panas buang**: hanya Denmark yang mewajibkan (BEK 1167/2025 § 6). Norwegia mengecualikan DC dari perintah wajib; Swedia menundanya ke perizinan ulang.

## 8. Relevansi untuk Indonesia

1. **Jangan meniru jalur cepat Inggris tanpa remnya.** Inggris pun mengecualikan sabuk hijau dan situs habitat dari praduga persetujuan, dan tetap memeriksa AMDAL. Pelajaran dari kasus Iver: komitmen sukarela (energi terbarukan, efisiensi air) tidak boleh dipakai untuk melewati AMDAL kecuali diikat sebagai syarat izin. Untuk RPerpres peta jalan infrastruktur yang memasukkan DC ke KEK, WALHI dapat menuntut agar **daya dukung air dan listrik menjadi alasan penolakan**, bukan sekadar bahan "pertimbangan". Sebagai pembanding, NPS Inggris tidak menjadikan air alasan pengecualian.
2. **Prioritas air minum harus tertulis.** Water Industry Act 1991 s.55(3) membolehkan perusahaan air menolak pasokan non-domestik yang mengancam pasokan domestik saat ini dan masa depan, dan sebagian perusahaan air Inggris sudah menolak DC. Untuk Batam (SPAM BP Batam) dan WS Citarum, klausul serupa bisa dimasukkan dalam izin/SIPA dan kontrak pasokan: DC tidak boleh memakai air baku yang dialokasikan untuk rumah tangga.
3. **Sambungan listrik berdasarkan manfaat publik, bukan siapa datang duluan.** Norwegia (§ 3-8, rencana lisensi) dan Denmark (DC di belakang antrean) memberi preseden bahwa negara boleh menolak atau menunda DC demi konsumen lain. Di jaringan Jawa–Bali dan Batam yang dominan fosil, ini juga soal emisi. *Commitment fee* ala Ofgem bisa dipakai menyaring proyek spekulatif di KEK.
4. **Wajibkan data per fasilitas sejak izin.** Model minimum: registrasi wajib ≥0,5 MW (Norwegia) yang diperluas dengan **konsumsi air (air baku vs air minum), energi, dan emisi tahunan per lokasi** (rekomendasi GDSA). Data ini harus dibuka ke publik, karena registri Norwegia dan basis data UE tidak membuka data konsumsi per fasilitas. Denmark ("kami tidak tahu") menunjukkan akibatnya bila data tidak diwajibkan. Kasus Google di Finlandia menunjukkan pentingnya penegak yang berwenang **menghentikan pekerjaan tapak sebelum AMDAL selesai**. Ini relevan untuk pembukaan lahan DC di kawasan hutan atau resapan Jawa Barat.
