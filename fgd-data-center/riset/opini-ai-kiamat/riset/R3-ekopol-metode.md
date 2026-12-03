# R3: Ekopol dan metode untuk keadilan distribusi beban pusat data

Catatan riset untuk tim penulis WALHI (opini, brief v3, policy paper). Disusun 2 Desember 2026.

**Label status**
- **terkonfirmasi**: sumber primer dibuka dan teksnya dibaca (PDF jurnal/laporan, abstrak penerbit lewat Crossref/OpenAlex, teks peraturan, rilis lembaga).
- **terkonfirmasi (metadata)**: judul, penulis, jurnal, volume, halaman, dan DOI dicek di Crossref. Isi argumen dibaca dari abstrak, bukan teks penuh.
- **pers**: media, ringkasan sekunder, atau blurb penerbit.
- **belum terverifikasi**: hanya cuplikan mesin pencari, atau sumbernya tidak bisa dibuka.
- **hitungan**: hitungan tim dari angka bersumber. Bukan kutipan.

**Akses yang gagal (tidak dicari jalan pintas):** sciencedirect.com (403), journals.sagepub.com (403), link.springer.com (dialihkan ke login), rri.co.id (403), kek.go.id (404), peraturan.go.id (PP 68/2021 tidak terunduh), halaman ringkasan JLARC (404; laporan lengkapnya terunduh). Satu upaya mengunduh dari repositori lewat `curl` ditolak oleh pengatur izin sesi. Upaya itu tidak diulang dengan cara lain. Häyhä dkk. akhirnya dibaca dari PDF akses terbuka resmi di repositori TIB (CC BY-NC-ND).

Salinan PDF yang dibaca ada di `/tmp/claude-0/-home-user-paksi/fc24dd4d-2ac7-5d69-a615-eaa8dd749dee/scratchpad/dl-r3/` (folder kerja, bisa terhapus): O'Neill dkk. 2018 (naskah penulis), Häyhä dkk. 2016, Panduan IFC tentang CIA 2013, catatan teknis Aqueduct 4.0, laporan JLARC 598, PP 40/2021, abstrak PMK 237/2020, dan Buletin Statistik Kota Batam Vol. 42.

---

## Ringkasan untuk penulis (baca ini dulu)

1. **Tiga dimensi keadilan memberi struktur pada bab ekopol.** Schlosberg (2007) memakai empat untai: distribusi, pengakuan, partisipasi, dan kapabilitas. Walker (2012) memakai distribusi, prosedur, dan pengakuan. Untuk pusat data:
   - *distribusi*: siapa menikmati untung, siapa menanggung air, listrik, dan emisi;
   - *prosedur*: penyewa KEK cukup menyusun RKL-RPL rinci yang **disahkan pengelola kawasan** (PP 22/2021 Pasal 10–11, temuan tim, terkonfirmasi). Artinya pengembang kawasan menyetujui dokumen lingkungan penyewanya sendiri;
   - *pengakuan*: ibu-ibu Bakau Serip dan nelayan Teluk Mata Ikan tidak muncul sebagai pihak dalam dokumen investasi.

   Semua dimensi ini punya padanan hukum Indonesia. Asas keadilan ada di UU 32/2009 Pasal 2 huruf g. Prioritas kebutuhan pokok ada di UU 17/2019 Pasal 8 ayat (3). Partisipasi bermakna ada di Putusan MK 91/PUU-XVIII/2020.
2. **Beberapa rujukan di daftar tugas perlu dikoreksi:**
   - Artikel Lehuedé tentang Chile dan Google Cerrillos terbit di ***AI & Society* 2024**, bukan *Big Data & Society*.
   - Tidak ditemukan artikel Brodie berjudul "Hosting cultures". Yang ada: "Climate extraction and supply chains of data" (*Media, Culture & Society* 2020) dan "Smarter, greener extractivism" (*Information, Communication & Society* 2024).
   - Karya Velkova yang relevan: "Data that warms" (*Big Data & Society* 2016) dan "Thermopolitics of data" (*Cultural Studies* 2021).
   - Hogan 2015 benar.
3. **Pandu tentang CIA (IFC 2013) menjembatani literatur internasional dengan istilah hukum kita.** Kutipannya (hlm. 22): "If such thresholds are not established, the significance of cumulative impacts cannot be determined." Dalam hukum Indonesia, ambang itu adalah **daya dukung dan daya tampung**. Selama KLH belum menetapkan DDDTLH untuk waduk Batam dan Citarum, signifikansi beban kumulatif pusat data *tidak bisa ditentukan*. Kalimat ini mendukung pesan utama brief: tunda izin sampai beban kumulatif dihitung.
4. **Aqueduct tidak bisa memotret Batam.** Unit analisisnya sub-DAS HydroBASINS level 6, dengan median **5.318 km²**. Pulau Batam hanya ±415 km². WRI sendiri menulis bahwa indikatornya "have limited added value on a local scale". **Pakai rumus Aqueduct, bukan petanya**: rasio kebutuhan terhadap air yang tersedia, dihitung bulanan, dengan ambang 10/20/40/80%. Isi rumus itu dengan neraca air BP Batam dan PJT II.
5. **Menurunkan batas planet ke skala lokal punya dua jalur, dan keduanya perlu dipakai.**
   - **Air**: pakai *batas ruang aman lokal* (pendekatan bawah-atas, Zipper dkk. 2020). O'Neill dkk. (2018) sendiri mengakui batas air per kapita tahunan tidak cocok untuk air, yang lebih tepat dikelola per DAS dan per bulan.
   - **Karbon**: pakai *jatah adil* (pendekatan atas-bawah, Häyhä dkk. 2016).
   - Hitungan ilustratif: emisi 9 pusat data Nongsa pada kapasitas penuh (1,5–2,1 juta t CO₂/tahun) setara jatah emisi per kapita O'Neill dkk. (1,61 t CO₂/orang/tahun, basis 2°C) untuk **±0,9–1,3 juta orang**. Penduduk Batam ±1,37 juta jiwa. Dengan basis 1,5°C, jumlah orangnya lebih besar lagi. (hitungan)
6. **Prinsip pembagian yang berlaku sekarang adalah "siapa cepat dia dapat".** Tabel 3 Häyhä dkk. menyebutnya prinsip *sovereignty/grandfathering*: pemakaian yang sudah ada menjadi "status quo right". Izin yang lebih dulu terbit menguasai sisa air dan sisa ruang emisi. UU 17/2019 menuntut urutan lain: kebutuhan pokok lebih dulu (padanan prinsip "right to development"/kebutuhan dasar), usaha di urutan terakhir. Ini bingkai yang kuat: hukum kita sudah memilih prinsip keadilan, tetapi praktik izin memakai prinsip lain.
7. **Lapangan kerja: sedikit pekerja tetap untuk beban yang sangat besar.**
   - JLARC (Virginia, 2024): satu pusat data ±250.000 kaki persegi mempekerjakan **±50 pekerja penuh waktu, separuhnya kontraktor**. Sebagian besar manfaat ekonominya datang dari fase konstruksi. Insentif pajaknya hanya kembali **48 sen per dolar** ke kas negara bagian. (terkonfirmasi)
   - Di Batam, EGSB "diperkirakan menyerap sekitar 700–800 tenaga profesional" (Buletin Statistik Pemkot Batam, Juni 2026, mengutip media). Kebutuhan airnya ±400 L/s (pers, RDP DPR).
   - Hitungan: ±46 m³ air per hari untuk setiap pekerja yang dijanjikan, setara konsumsi domestik ±230 orang.
8. **Kepemilikan modal sebagian besar asing, dengan dana negara ikut di dalamnya.**
   - Nongsa: kawasan Citramas; DayOne (ventura bersama INA); Gaw Capital (Hong Kong) bersama Sinar Primera; EGSB/RangeIDC (Tiongkok); Firmus (dibangun DayOne); BW Digital; PDN 2 milik pemerintah.
   - Kabil: NeutraDC Nxera (Telkom, BUMN) dan DayOne 450 MW.
   - Jatiluhur/Karawang: BDx, milik I Squared Capital (AS), bersama Indosat dan Lintasarta.
   - **INA bukan bagian dari Danantara.** Keduanya lembaga terpisah yang sama-sama melapor ke Presiden (pers). Jangan disamakan.
   - Danantara masuk lewat MoU Telkom–Danantara–PLN (27 Okt 2026) dan aturan "bawa energi sendiri" untuk pusat data >500 MW (pers).
   - CIO Danantara Pandu Sjahrir sendiri mengakui proyek bisa berhenti bila "penilaian lingkungan tidak berhasil" (pers).
9. **Untuk brief**: ambil kalimat ambang IFC, rumus rasio Aqueduct, dan matriks untung/tanggung dalam satu tabel kecil. Istilah teoretis (ekstraktivisme, *sacrifice zones*, kolonialisme data) **hanya untuk paper**, dengan definisi dan rujukan, sesuai leksikon.

---

## (a) Kerangka teoretis: keadilan lingkungan dan ekologi politik

| Rujukan | Isi yang relevan | Status |
|---|---|---|
| Schlosberg, D. (2007). *Defining Environmental Justice: Theories, Movements, and Nature*. Oxford University Press. DOI 10.1093/acprof:oso/9780199286294.001.0001 | Abstrak Bab 1 (OUP): menerapkan teori keadilan "distributive, recognition-based, participatory, and capabilities" pada gerakan keadilan lingkungan. Ditambah jarak antara keadilan lingkungan dan "ecological justice (or justice to non-human nature)". | terkonfirmasi (abstrak penerbit) |
| Schlosberg, D. (2004). "Reconceiving environmental justice: global movements and political theories." *Environmental Politics* 13: 517–540 | Versi awal tiga dimensi: distribusi, pengakuan, partisipasi. Mengambil gagasan Nancy Fraser bahwa keadilan bersifat "bivalent" (distribusi dan pengakuan). | pers (metadata dari daftar bab Taylor & Francis dan ringkasan; teks tidak dibaca) |
| Walker, G. (2012). *Environmental Justice: Concepts, Evidence and Politics*. Routledge | Keadilan sebagai distribusi, prosedur, dan pengakuan, ditambah pembuktian ketimpangan (bab soal lokasi limbah, kualitas udara, ruang hijau, keadilan iklim). Ada ulasan di *Food Security* 4(2) 2012 dan *Progress in Development Studies* 15(1) 2015. | terkonfirmasi (metadata ulasan); isi: pers (blurb penerbit) |
| Pellow, D. N. (2016). "Toward a critical environmental justice studies." *Du Bois Review* 13(2): 221–236. DOI 10.1017/s1742058x1600014x | Keadilan lingkungan "kritis": multiskala, interseksional, mempertanyakan negara sebagai penjamin keadilan. | terkonfirmasi (metadata) |
| McDermott, M., Mahanty, S., & Schreckenberg, K. (2013). "Examining equity: A multidimensional framework for assessing equity in payments for ecosystem services." *Environmental Science & Policy* 33: 416–427. DOI 10.1016/j.envsci.2012.10.006 | Kerangka operasional untuk menilai keadilan (distribusi, prosedur, konteks). Bisa dipakai sebagai kerangka kolom matriks di bagian (c)4. | terkonfirmasi (metadata); isi tiga dimensi: dari pengetahuan umum, **cek teks sebelum dikutip** |
| Sovacool, B. K., & Dworkin, M. H. (2015). "Energy justice: Conceptual insights and practical applications." *Applied Energy* 142: 435–444 | Jembatan ke keadilan energi, misalnya subsidi listrik Rp8 triliun dan tarif. | terkonfirmasi (metadata) |
| Lerner, S. (2010). *Sacrifice Zones*. MIT Press. DOI 10.7551/mitpress/8157.001.0001 | Wilayah yang dibiarkan menanggung pencemaran demi kepentingan lain. Sudah ada di leksikon. | terkonfirmasi (metadata) |
| Juskus, R. (2023). "Sacrifice Zones: A Genealogy and Analysis of an Environmental Justice Concept." *Environmental Humanities* 15(1): 3–24. DOI 10.1215/22011919-10216129 | Abstrak: menelusuri riwayat konsep ini dari manajemen ternak, ke energi (1970-an), ke ekologi politik masyarakat adat (1980-an), lalu ke keadilan lingkungan. Mengusulkan "slow sacrifice", yaitu "a political ecology of life and death, the goal of which is to concentrate death in some places so that other places might experience full, sustainable life." | terkonfirmasi (abstrak) |

**Cara memakainya (usul untuk paper):**
- **Distribusi**: manfaat dan beban dihitung dengan satuan yang sama dan bisa dibandingkan (L/s, MW, t CO₂, rupiah, jumlah pekerja). Matriksnya ada di bagian (c)4.
- **Prosedur**:
  - Penyewa KEK, KI, dan KPBPB cukup menyusun **RKL-RPL rinci yang disahkan pengelola kawasan** (PP 22/2021 Pasal 10 ayat (1) huruf g dan Pasal 11; `bukti-lokal-limbah-material.md`, terkonfirmasi).
  - Di Nongsa, pengelola kawasan adalah grup pengembang (Citramas). Pihak yang mendapat untung dari penyewaan lahan ikut mengesahkan dokumen lingkungan penyewanya. Ini masalah prosedur, bukan sekadar celah teknis.
  - Per 2 Des 2026 tidak ada pengumuman AMDAL atau UKL-UPL pusat data Batam di Amdalnet (`update-batam-des2026.md`, terkonfirmasi).
- **Pengakuan**: warga muncul dalam dokumen resmi hanya sebagai "kebutuhan domestik", bukan sebagai pemegang hak. Bandingkan dengan Lehuedé (2022), yang mempertentangkan ontologi wilayah yang dijadikan aset dengan ontologi relasional. Hati-hati: **jangan menyebut warga Nongsa atau Teluk Mata Ikan sebagai masyarakat adat** tanpa bukti. Untuk mereka, pijakannya hak atas air (UU 17/2019 Pasal 6) dan partisipasi bermakna.
- **Kapabilitas** (Schlosberg): akses air yang andal adalah prasyarat kehidupan yang layak. Dua drum air seharga Rp125.000 per hari (Kompas, temuan tim) menunjukkan kapabilitas yang terampas, bukan sekadar "gangguan layanan".

**Padanan hukum Indonesia (dari temuan tim, terkonfirmasi):** asas keadilan lintas daerah dan generasi (UU 32/2009 Penjelasan Pasal 2 huruf g); asas kehati-hatian (huruf f); pencemar membayar (huruf j); hak atas kebutuhan pokok air (UU 17/2019 Pasal 6); kebutuhan pokok diprioritaskan bila air tidak cukup (Pasal 8 ayat (3)); usaha lain di urutan terakhir (Pasal 8 ayat (4) huruf b).

---

## (b) Literatur kritis tentang pusat data: verifikasi bibliografi dan isi

Semua metadata di bawah dicek lewat Crossref. Abstrak dibaca lewat OpenAlex.

| Rujukan (terverifikasi) | Argumen inti (dari abstrak) | Pakai untuk | Status |
|---|---|---|---|
| Hogan, M. (2015). "Data flows and water woes: The Utah Data Center." *Big Data & Society* 2(2). DOI 10.1177/2053951715592429 | Pusat data NSA butuh "million of gallons of water... daily to cool its servers, while located in one of the driest states in the US"; air menjadi "the main tool for activism"; mempertanyakan "the emplacement and impact of corporate data centers… the changes they are causing to the landscape and local economies". | Air sebagai titik masuk gerakan. Pusat data "awan" itu material. | terkonfirmasi (abstrak) |
| Lehuedé, S. (2024). "An elemental ethics for artificial intelligence: water as resistance within AI's value chain." *AI & Society* 40(3): 1761–1774. DOI 10.1007/s00146-024-01922-2 | Studi kelompok di Chile yang melawan proyek pusat data Google di Santiago (Cerrillos) dan tambang litium di wilayah adat Lickan Antay. Menawarkan "elemental ethics" sebagai pelengkap pendekatan "top-down, utilitarian and quantitative"; bertanya "whose lived experience and well-being counts in debates on AI extinction". | **Langsung relevan dengan judul opini** ("Akankah AI memunahkan manusia?"): siapa yang dihitung dalam perdebatan kepunahan. | terkonfirmasi (abstrak). **Koreksi**: bukan *Big Data & Society*. |
| Lehuedé, S. (2022). "Territories of data: ontological divergences in the growth of data infrastructure." *Tapuya* 5(1). DOI 10.1080/25729861.2022.2035936 | Ontologi wilayah yang dijadikan aset (kebijakan *Natural Laboratories*, proyek *Datagonia*) dihadapkan dengan ontologi relasional aktivis Lickan Antay; "data colonialism"; "terricide". | Paper: pengakuan dan bahasa ontologi wilayah. | terkonfirmasi (abstrak) |
| Tironi, M., & Albornoz, C. (2025). "Divergent Futures in a Damaged Territory: The Rise of Data Centers and Water Conflicts in Santiago de Chile." *Journal of Urban Technology* 32(4): 51–68. DOI 10.1080/10630732.2025.2546784 | Narasi "inevitability and urgency" pusat data; sengketa soal "water consumption, 'extractivism,' and the ecological limits of AI infrastructures". | Paper: membongkar dalih keniscayaan ("atas nama transformasi digital"). | terkonfirmasi (abstrak) |
| Brodie, P. (2020). "Climate extraction and supply chains of data." *Media, Culture & Society* 42(7–8): 1095–1114. DOI 10.1177/0163443720904601 | Irlandia dipasarkan karena iklimnya yang "cool", sementara pajak korporasinya yang rendah dan perlakuan istimewa dalam perencanaan tak banyak disorot; pusat data sebagai "strategic infrastructure". | Analogi Batam: dipasarkan karena dekat Singapura, sementara insentif KEK/KPBPB tidak disorot. | terkonfirmasi (abstrak) |
| Brodie, P. (2024). "Smarter, greener extractivism: digital infrastructures and the harnessing of new resources." *Information, Communication & Society* 28(6): 1061–1080. DOI 10.1080/1369118x.2024.2341013 | Pusat data sebagai alat untuk mengelola "compounding contradictions of paired 'green,' digital growth in constrained electricity systems"; "technologies of green extractivism". | Paper: klaim "hijau" (pinjaman hijau PDG/Digital Edge di `deals.md`) dibaca sebagai ekstraktivisme hijau. | terkonfirmasi (abstrak) |
| Bresnihan, P., & Brodie, P. (2023). "Data sinks, carbon services: Waste, storage and energy cultures on Ireland's peat bogs." *New Media & Society* 25(2): 361–383. DOI 10.1177/14614448221149948 | Lahan gambut yang dianggap "wastelands" dipakai untuk energi dan pusat data. | Paralel dengan narasi "lahan kosong" di pesisir Nongsa. | terkonfirmasi (abstrak) |
| Murphy [nama depan belum dicek] & Brodie, P. (2026). "Canary in the data mine: Irish data centre activism amid planetary flows, frictions and antagonism." *Media, Culture & Society* 48(4): 798–817. DOI 10.1177/01634437261422614 | "In 2024, data centres consumed 22% of Ireland's electricity"; mengajak melampaui upaya sekadar "make visible the environmental 'impacts'" dan menempatkan "antagonism" sebagai orientasi kritis. | Paper: strategi gerakan; batas pendekatan "dampak". | terkonfirmasi (abstrak). Nama depan penulis pertama belum dicek. |
| Brodie, P., & Velkova, J. (2021). "Cloud ruins: Ericsson's Vaudreuil-Dorion data centre and infrastructural abandonment." *Information, Communication & Society* 24(6): 869–885. DOI 10.1080/1369118x.2021.1909099 | Pusat data yang ditinggalkan. | Paper: risiko aset terbengkalai bila pasar AI berbalik. | terkonfirmasi (metadata) |
| Velkova, J. (2016). "Data that warms: Waste heat, infrastructural convergence and the computation traffic commodity." *Big Data & Society* 3(2). DOI 10.1177/2053951716684144 | Panas buangan pusat data sebagai komoditas. | Konteks Nordik. Panas buangan tidak relevan untuk Batam yang tropis. | terkonfirmasi (metadata) |
| Velkova, J. (2021). "Thermopolitics of data: cloud infrastructures and energy futures." *Cultural Studies* 35(4–5): 663–683. DOI 10.1080/09502386.2021.1895243 | Politik panas dan energi infrastruktur awan. | Paper (opsional). | terkonfirmasi (metadata) |
| Crawford, K. (2021). *Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence*. Yale University Press. DOI 10.12987/9780300252392 | AI sebagai industri ekstraktif atas bumi, kerja, dan data. Sudah ada di leksikon. | Paper. | terkonfirmasi (metadata); nomor halaman **belum dicek, jangan dikutip dengan halaman** |
| Couldry, N., & Mejias, U. A. (2019, terbit daring 2018). "Data Colonialism: Rethinking Big Data's Relation to the Contemporary Subject." *Television & New Media* 20(4): 336–349. DOI 10.1177/1527476418796632 | Kolonialisme data. | Paper saja. Brief **tidak** memakai "kolonialisme data" (leksikon). | terkonfirmasi (metadata) |
| Sadowski, J. (2019). "When data is capital: Datafication, accumulation, and extraction." *Big Data & Society* 6(1). DOI 10.1177/2053951718820549 | Data sebagai kapital dan ekstraksi. | Paper. | terkonfirmasi (metadata) |
| Michel, B., & Dammann, F. (2026). "Metro Manila's digital infrastructure ecosystem. Insights into critical data centre studies in the majority world." *Digital Geography and Society* 10: 100177. DOI 10.1016/j.diggeo.2026.100177 | Studi pusat data kritis terlalu berpusat pada hiperskala di pinggiran Global North. Manila sebagai kasus "postcolonial setting", dengan jalur ketergantungan dan kerumitan geopolitiknya sendiri. | Paper: memosisikan Batam dan Jabar sebagai kontribusi dari "majority world". Celah literatur: tidak ditemukan artikel jurnal tentang pusat data Batam. | terkonfirmasi (abstrak) |
| Siddik, M. A. B., Shehabi, A., & Marston, L. (2021). "The environmental footprint of data centers in the United States." *Environmental Research Letters* 16(6): 064017. DOI 10.1088/1748-9326/abfba1 | "one-fifth of data center servers direct water footprint comes from moderately to highly water stressed watersheds"; memperhitungkan air tidak langsung dari pembangkit; lokasi strategis bisa menurunkan jejak. | **Metode teknokratis** yang bisa ditiru: jejak air langsung dan tidak langsung, ditimbang dengan tingkat cekaman air DAS. | terkonfirmasi (abstrak) |
| Mytton, D. (2021). "Data centre water consumption." *npj Clean Water* 4: 10. DOI 10.1038/s41545-021-00101-w | Air langsung (pendinginan; "in some cases 57% sourced from potable water") dan air tidak langsung dari pembangkit; analisis air pusat data "scarce". | Rujukan teknis. | terkonfirmasi (abstrak) |
| Li, P., Yang, J., Islam, M. A., & Ren, S. (2025). "Making AI Less 'Thirsty'." *Communications of the ACM* 68(7): 54–61. DOI 10.1145/3724499 | Jejak air AI. Pembahasan angka ada di R1. | Lihat R1 (jangan jadikan inti argumen). | terkonfirmasi (metadata) |

**Catatan verifikasi rujukan dalam tugas:**
- "Lehuedé tentang Chile": benar, tetapi jurnalnya *AI & Society* (2024) dan *Tapuya* (2022). Tidak ditemukan artikel Lehuedé di *Big Data & Society* (pencarian web, tidak tuntas).
- "Brodie tentang Irlandia": benar. Judul "Hosting cultures" **tidak ditemukan**. Pakai salah satu dari empat judul di atas.
- "Velkova": benar. Dua artikel; tidak ada yang khusus tentang air.
- "Hogan 2015": benar persis.

**Celah literatur yang bisa diisi WALHI:** tidak ditemukan artikel jurnal tentang pusat data di Batam, Johor–Batam, atau Jatiluhur dari sudut ekologi politik. Pencarian Crossref hanya memberi studi kawasan Batam yang lama dan sebuah *preprint* SSRN 2026 (An Ha, "Batam, Bintan and the Singapore-Indonesia Investment Nexus", abstrak tidak terbaca, **belum terverifikasi**). Paper WALHI bisa memosisikan diri sebagai kontribusi empiris dari "majority world" (sesuai Michel & Dammann 2026).

---

## (c) Metode yang bisa diadopsi, dengan langkah konkret

### (c)1. Penilaian dampak kumulatif (CEA/CIA)

**Sumber utama:** IFC (2013). *Good Practice Handbook: Cumulative Impact Assessment and Management: Guidance for the Private Sector in Emerging Markets*. 102 hlm. https://www.ifc.org/content/dam/ifc/doc/mgrt/ifc-goodpracticehandbook-cumulativeimpactassessment.pdf (**terkonfirmasi**, PDF dibaca)

- **Definisi** (hlm. 19): "Cumulative impacts are those that result from the successive, incremental, and/or combined effects of an action, project, or activity… when added to other existing, planned, and/or reasonably anticipated future ones."
- **Ambang** (hlm. 22): "the significance of cumulative impacts is judged in the context of thresholds or limits of acceptable change… **If such thresholds are not established, the significance of cumulative impacts cannot be determined.**"
- **Enam langkah** (daftar isi): (1) Pelingkupan I: VEC (*valued environmental and social components*) serta batas ruang dan waktu; (2) Pelingkupan II: kegiatan lain dan pendorong lingkungan; (3) kondisi awal VEC; (4) kajian dampak kumulatif terhadap VEC; (5) signifikansi; (6) desain dan pelaksanaan pengelolaan.
- Rujukan kritis pendamping: Duinker, P. N., & Greig, L. A. (2006). "The Impotence of Cumulative Effects Assessment in Canada: Ailments and Ideas for Redeployment." *Environmental Management* 37(2): 153–161. DOI 10.1007/s00267-004-0240-5 (**terkonfirmasi metadata**; isinya: CEA per proyek gagal, perlu dipindah ke tingkat regional/strategis. Ini dari pengetahuan umum, **cek teks sebelum dikutip**).
- Ingat juga: IFC PS1 catatan kaki 16 menyebut "reduction of water flows in a watershed due to multiple withdrawals" (`leverage.md`, terkonfirmasi).

**Langkah adopsi untuk Batam dan Jatiluhur** (usul tim, bukan prosedur resmi):

| Langkah IFC | Batam (KEK Nongsa, Kabil) | Jatiluhur/Citarum (Purwakarta–Karawang) | Padanan hukum Indonesia |
|---|---|---|---|
| 1. VEC dan batas | VEC: (i) air baku waduk Duriangkang dan Nongsa saat kemarau; (ii) ruang laut dan perikanan Teluk Mata Ikan; (iii) daya tampung atmosfer (emisi). Batas ruang: seluruh sistem waduk Pulau Batam (pulau kecil), plus sistem listrik Batam–Bintan. Batas waktu: sampai 2034 (RUPTL PLN Batam) dan 2045 (RPJPD). | VEC: (i) air irigasi ±240.000 ha sawah pantura; (ii) air minum PDAM Purwakarta dan Karawang; (iii) atmosfer. Batas ruang: WS Citarum (Jatiluhur–Tarum Barat–Tarum Timur). Batas waktu: sampai bendungan Cibeet dan Cijurey selesai (±2030) dan sesudahnya. | KLHS (UU 32/2009 Pasal 15–16); AMDAL kawasan; DDDTLH (Pasal 12) |
| 2. Kegiatan lain | Semua pusat data yang direncanakan: 9 di NDP plus 4 lainnya; EGSB ±400 L/s; DayOne ±350 L/s; DayOne Kabil 450 MW; NeutraDC hingga 100 MW. Ditambah kawasan industri, pertumbuhan penduduk, dan SWRO (energi dan air garam). | BDx CGK4 (384 L/s menurut penjelasan saat sidak); DCI Karawang; kawasan industri Karawang–Purwakarta; defisit PDAM 2030. | Daftar izin dan KKPR yang sudah terbit dan yang dijanjikan |
| 3. Kondisi awal | Neraca air BP Batam: sisa ±80 L/s setelah kebutuhan rata-rata ±3.700 L/s; Waduk Nongsa ±30 L/s (Okt 2026). Margin daya dukung SLHD 1,10–1,11 (dokumennya tidak konsisten). | Rencana PSDA 2016: defisit air minum klaster 5,4 m³/s pada 2030 (terkonfirmasi, `das-citarum.md`). TMA Jatiluhur Okt 2026. | Data PDAM/BP Batam, PJT II, BBWS |
| 4. Dampak kumulatif | Jumlah semua kebutuhan (yang ada + yang dijanjikan) dibandingkan air andalan **bulan terkering**, dengan skenario iklim. | Sama; tambahkan kebutuhan irigasi musim gadu. | — |
| 5. Signifikansi | Ambang = daya dukung (air) dan daya tampung (emisi, air garam). **Selama DDDTLH belum ditetapkan, signifikansi "cannot be determined"**. Inilah dasar penundaan. | Sama. | UU 32/2009 Pasal 1 angka 7–8, Pasal 12, Pasal 19 |
| 6. Pengelolaan | Kuota beban kumulatif per kawasan (tiap izin mengurangi sisa batas); kawasan tertutup bila batas habis. | Sama; ditambah larangan memakai air waduk untuk pendinginan sebelum kebutuhan pokok dan irigasi terpenuhi. | Usulan senior; aturan khusus |

**Implikasi untuk tulisan:** pesan utama brief ("tunda izin sampai beban kumulatif dihitung") kini punya dasar metode internasional, bukan sekadar tuntutan politik. Kalimat yang bisa dipakai di brief: "Panduan IFC sendiri menyatakan dampak kumulatif tidak bisa dinilai tanpa ambang. Di Indonesia, ambang itu adalah daya dukung dan daya tampung yang wajib ditetapkan menurut UU 32/2009."

### (c)2. Menurunkan batas planet ke skala nasional, kawasan, dan DAS

**Sumber:**
- Häyhä, T., Lucas, P. L., van Vuuren, D. P., Cornell, S. E., & Hoff, H. (2016). "From Planetary Boundaries to national fair shares of the global safe operating space — How can the scales be bridged?" *Global Environmental Change* 40: 60–72. DOI 10.1016/j.gloenvcha.2016.06.008 (**terkonfirmasi**, PDF dibaca).
- O'Neill, D. W., Fanning, A. L., Lamb, W. F., & Steinberger, J. K. (2018). "A good life for all within planetary boundaries." *Nature Sustainability* 1(2): 88–95. DOI 10.1038/s41893-018-0021-4 (**terkonfirmasi**, naskah penulis dari White Rose eprints dibaca).
- Zipper, S. C., dkk. (2020). "Integrating the Water Planetary Boundary With Water Management From Local to Global Scales." *Earth's Future* 8(2). DOI 10.1029/2019ef001377 (**terkonfirmasi**, abstrak).
- Pendukung: Fanning, A. L., O'Neill, D. W., Hickel, J., & Roux, N. (2022). "The social shortfall and ecological overshoot of nations." *Nature Sustainability* 5(1): 26–36 (terkonfirmasi metadata); Hoekstra, A. Y., dkk. (2012). "Global Monthly Water Scarcity: Blue Water Footprints versus Blue Water Availability." *PLoS ONE* 7(2): e32688 (terkonfirmasi abstrak: memakai konsumsi, bukan pengambilan, memperhitungkan aliran lingkungan, bulanan; 201 dari 405 DAS mengalami kelangkaan berat minimal satu bulan); Richter, B. D., dkk. "A presumptive standard for environmental flow protection." *River Research and Applications* 28(8): 1312–1321 (terbit daring 2011; terkonfirmasi abstrak).

**Isi yang relevan:**
- Häyhä dkk. memakai tiga dimensi yang ditangani "distinctly… and in this sequence": **biofisik → sosial-ekonomi → etis**. Skala dinamika biofisik menentukan skala analisis sosial-ekonomi, lalu skala pilihan etis (hlm. 61).
- Untuk proses yang beragam secara spasial seperti air: "linear partitioning of the PB framework's global targets is not sufficient. The most logical method… is to look for available (in-situ) data… assessing local resource scarcity", dan "in the case of water use, an annual average 'sustainable exploitation level' might not account for… the critical months of water scarcity" (hlm. 64).
- **Tabel 3, prinsip pembagian** (hlm. 66): *Equality* ("All people have equal rights to the ecological space"); *Sovereignty* ("Current use constitutes a 'status quo right'", contohnya *grandfathering*); *Right to development*; *Responsibility (Polluter pays)*; *Capacity (Ability to pay)*; *Voluntarism*.
- O'Neill dkk. menurunkan batas global menjadi batas per kapita, misalnya **CO₂ 1,61 t/orang/tahun (basis 2°C)** dan air biru 574 m³/orang/tahun (Tabel 1). Mereka sendiri menulis bahwa batas per kapita tahunan "may not be an appropriate way to manage resources that are geographically and temporally bounded (e.g. freshwater use, where river-basin geography and a monthly timescale may be more appropriate in practice)" (naskah hlm. 1–2).
- Zipper dkk. menawarkan dua jalur untuk air: (i) *fair shares* dari ruang aman global; (ii) *local safe operating space* yang ditentukan oleh sistem air setempat. Keduanya diselaraskan.

**Langkah adopsi konkret:**
1. **Karbon (atas-bawah, jatah adil).** Hitung emisi kumulatif semua pusat data yang direncanakan (pakai faktor emisi DJK 2019 Batam–Tanjung Pinang 0,76–0,82 t/MWh; untuk Jawa pakai Jamali). Bandingkan dengan jatah per kapita, lalu nyatakan dalam "setara jatah berapa orang". Contoh (hitungan): 1,5–2,1 juta t CO₂/tahun ÷ 1,61 t = **±0,93–1,30 juta orang**. Penduduk Batam 1.365.266 jiwa (SLHD).
   - Peringatan: angka 1,61 t berbasis 2°C dan konsumsi (O'Neill); dengan 1,5°C hasilnya lebih ketat. Emisi pusat data sebagian "dikonsumsi" penyewa luar negeri, sehingga muncul pertanyaan tanggung jawab produsen versus konsumen (Häyhä hlm. 64–65). **Ini argumen distribusi**: emisinya tercatat di Indonesia, layanannya dinikmati di luar.
2. **Air (bawah-atas, ruang aman lokal).** Tetapkan batas air per waduk atau DAS dari air andalan bulan terkering, dikurangi aliran lingkungan (standar praduga Richter dkk.), dikurangi kebutuhan pokok dan irigasi (UU 17/2019 Pasal 8). Sisanya adalah **ruang yang boleh dibagi** untuk usaha.
3. **Pilih prinsip pembagian secara terbuka.** Praktik sekarang = *Sovereignty/grandfathering* ("siapa cepat dia dapat"). Hukum Indonesia sebenarnya memilih kebutuhan dasar lebih dulu (padanan *right to development*/kecukupan) dan *responsibility* (pencemar membayar, UU 32/2009 Pasal 2 huruf j). Usul paper: ajukan prinsip **"kebutuhan dasar dulu, lalu kapasitas membayar"**. Pihak yang mampu membayar (operator berskala sangat besar) menanggung biaya penambahan pasokan (SWRO, energi terbarukan baru), bukan pembayar pajak lewat subsidi.

**Kritik metode yang perlu diakui di paper:** batas planet untuk air global (4.000 km³/tahun) diperdebatkan (O'Neill, Lampiran 2.3). Menurunkan batas planet adalah pilihan normatif, bukan fakta alam. Häyhä dkk. sendiri menulis bahwa prinsip-prinsip ini "never been formally used for setting national targets". Kekuatan metode ini ada pada transparansi pilihan etis, bukan pada angka tunggal.

### (c)3. Indeks cekaman air (WRI Aqueduct 4.0)

**Sumber:** Kuzma, S., Bierkens, M. F. P., Lakshman, S., Luo, T., Saccoccia, L., Sutanudjaja, E. H., & Van Beek, R. (2023). *Aqueduct 4.0: Updated Decision-Relevant Global Water Risk Indicators*. Technical Note. WRI. DOI 10.46830/writn.23.00061. PDF: https://files.wri.org/d8/s3fs-public/2023-08/aqueduct-40-technical-note.pdf (**terkonfirmasi**, dibaca)

- **Definisi:** "Baseline water stress measures the ratio of total water demand to available renewable surface and groundwater supplies. Water demand includes domestic, industrial, irrigation, and livestock consumptive and nonconsumptive uses. Available renewable water supplies include the impact of upstream consumptive water users and large dams."
- **Perhitungan:** rasio bulanan per sub-DAS. Nilai tahunan = rata-rata tertimbang, dengan bobot kebutuhan ("months with higher demand will have more influence"). Periode dasar 1979–2019. Proyeksi tersedia untuk 2030, 2050, dan 2080 (SSP1-2.6, SSP3-7.0, SSP5-8.5).
- **Ambang kategori:** <10% rendah; 10–20% rendah–sedang; 20–40% sedang–tinggi; 40–80% tinggi; >80% sangat tinggi.
- **Skala:** HydroBASINS level 6, "median area per sub-basin of 5,318 km²".
- **Keterbatasan** (kutipan): "The indicators have limited added value on a local scale"; "does not explicitly take into account environmental flow requirements, water quality, or access to water"; "Aqueduct remains primarily a prioritization tool and should be augmented by local and regional deep dives."

**Langkah adopsi konkret:**
1. **Jatiluhur/Citarum:** ambil nilai cekaman dasar dan proyeksi 2030/2050 untuk sub-DAS Citarum hilir dari Aqueduct (unduhan data atau Earth Engine `WRI/Aqueduct_Water_Risk/V4/baseline_annual`, kolom `bws_raw`/`bws_cat`). **Nilainya belum diambil di sesi ini (celah).** Pakai hanya sebagai pembanding regional ("WRI menggolongkan DAS ini ke dalam …").
2. **Batam:** jangan kutip nilai Aqueduct. Sub-DAS level 6 jauh lebih besar dari pulau ini dan akan mencampur Batam dengan daratan Sumatra atau laut. **Pakai rumusnya**: kebutuhan bulanan ÷ air andalan bulanan, dengan ambang 40% dan 80%.
   - Contoh hitungan ilustratif (hitungan, beda penyebut): kebutuhan rata-rata ±3.700 L/s terhadap pasokan waduk ±3.780 L/s (3.700 + sisa ±80) ≈ **98%**, masuk "sangat tinggi" (>80%) dalam skala Aqueduct.
   - Bila kebutuhan pusat data ±1.000 L/s dipasok dari sistem yang sama, rasionya ±124%.
   - **Peringatan penting:** penyebut di sini adalah kapasitas pasokan terpasang, bukan "available renewable water" seperti di Aqueduct. Tulis sebagai "dengan memakai ambang WRI", bukan "menurut WRI".
3. **Lengkapi dengan aliran lingkungan dan bulan terkering** (Hoekstra dkk. 2012), karena Aqueduct tidak memasukkan aliran lingkungan.
4. Untuk jejak air tidak langsung dari pembangkit listrik, ikuti cara Siddik dkk. (2021).

**Kaitan dengan taksonomi:** TKBI v3 menyebut WUE 2,0 "for data centers in water-stressed areas" tanpa definisi wilayah (`leverage.md`). Rumus Aqueduct bisa diusulkan ke OJK sebagai definisi operasional "wilayah cekaman air" (misalnya rasio bulanan >40%), dengan data lokal.

### (c)4. Matriks "siapa untung, siapa menanggung"

**Dasar metode:** dimensi distribusi, prosedur, pengakuan, dan kapabilitas (Schlosberg 2007; Walker 2012). Kerangka operasional keadilan dari McDermott dkk. (2013). Dimensi biofisik → sosial-ekonomi → etis dari Häyhä dkk. (2016). Ini **kerangka tim**, bukan metode baku dari satu jurnal. Tulis di paper sebagai "diadaptasi dari".

**Langkah:**
1. Daftar aktor per kawasan (tabel di bagian d).
2. Untuk tiap aktor, isi manfaat dan beban **dengan satuan yang sama**: L/s, MW, t CO₂, rupiah, dan pekerja.
3. Isi kolom prosedur: punya suara atau tidak dalam izin (AMDAL, RKL-RPL, KKPR, izin air).
4. Isi kolom pengakuan: disebut atau tidak sebagai pemegang hak dalam dokumen resmi.
5. Hitung rasio beban per manfaat, misalnya air per pekerja dan subsidi per pekerja.
6. Tandai setiap sel dengan label bukti.

**Contoh isi (Batam; data dari tim dan riset ini):**

| Aktor | Manfaat | Beban | Suara dalam proses | Status data |
|---|---|---|---|---|
| Operator/penyewa (DayOne, EGSB/RangeIDC, Gaw, Firmus, BW Digital, NeutraDC) | Pendapatan sewa; insentif KEK (PPh badan, PPN tidak dipungut, bea masuk); listrik bersubsidi | Kewajiban SWRO (pernyataan pejabat, belum aturan tertulis) | Penuh (pemrakarsa) | campuran: terkonfirmasi/pers |
| Pengembang kawasan (Citramas di NDP; pengelola Kabil) | Penjualan dan sewa lahan; status KEK | — | Mengesahkan RKL-RPL rinci penyewa (PP 22/2021) | terkonfirmasi (aturan) |
| Pemodal (INA, Coatue/Hillhouse, I Squared, bank DBS/UOB) | Imbal hasil | Risiko reputasi (Equator Principles) | Lewat syarat pinjaman | terkonfirmasi/pers (`deals.md`) |
| Negara/pembayar pajak | Investasi tercatat; PDB | Subsidi listrik ±Rp8 triliun (perhitungan awal PLN); pajak yang dilepas | Pembuat aturan | pers |
| Ibu-ibu Bakau Serip | — | Air mati >3 bulan; Rp125.000 untuk dua drum sehari | Tidak ada; blokade 5 Okt 2026 | pers (Kompas) |
| Nelayan Teluk Mata Ikan | — | Lumpur proyek EGSB (30 Nov 2026); laut keruh saat PDN dibangun (pendapatan turun 30–35%, pengakuan pokdarwis) | Tidak ada | pers (`bukti-lokal-pesisir.md`) |
| Pekerja lokal | 700–800 posisi profesional yang dijanjikan EGSB (proyeksi) | — | — | terkonfirmasi sebagai klaim dalam dokumen Pemkot |
| Generasi mendatang/atmosfer | — | 1,5–2,1 juta t CO₂/tahun (9 pusat data Nongsa, kapasitas penuh) | — | hitungan WALHI |

**Rasio contoh (hitungan):**
- EGSB: ±400 L/s = 34.560 m³/hari. Dibagi 750 pekerja yang dijanjikan = **±46 m³/hari per pekerja**. Dengan 200 L/orang/hari, itu setara kebutuhan domestik ±230 orang per pekerja, atau ±172.800 orang untuk seluruh proyek.
- Catatan: angka 400 L/s adalah kebutuhan menurut BP Batam di RDP DPR (pers). Sumbernya bisa SWRO, bukan waduk. Tulis "kebutuhan air", bukan "air waduk". SWRO juga punya beban sendiri (energi dan air garam pekat; lihat konteks).

---

## (d) Ekonomi politik di Indonesia

### (d)1. Siapa memiliki pusat data di Nongsa, Kabil, dan Jawa Barat

| Lokasi | Operator/pemilik | Asal modal | Peran negara | Status |
|---|---|---|---|---|
| KEK Nongsa (Nongsa Digital Park) | Kawasan milik **Citramas Group** | Indonesia (swasta) | KEK (PP 68/2021) | pers (milik Citramas); KEK: terkonfirmasi |
| NDP | **DayOne** (dulu GDS International), kampus ±72 MW IT; pinjaman Rp6,7 T dari DBS dan UOB | Pemegang saham terbesar: Coatue dan Hillhouse (Series C US$4,5 miliar) | **INA** sebagai mitra JV ekuitas (persentase tidak diketahui) dan investor Series C | terkonfirmasi/pers (`deals.md`) |
| NDP | **Golden Digital Gateway**: Gaw Capital (investor utama) + Sinar Primera (minoritas, terkait Sinar Mas) | Hong Kong + Indonesia | — | pers |
| NDP | **PDG BT1** (rencana 4×24 MW) | Singapura (Warburg Pincus, Stonepeak, Mubadala, OTPP) | — | pers |
| NDP | **BW Digital** (lahan >55.000 m²; rencana 80 MW) | Singapura/Australia (asal modal belum dicek) | — | pers |
| NDP | **PDN 2** (Pusat Data Nasional) | Negara | Pemilik | pers |
| Teluk Mata Ikan, Nongsa (30 ha) | **EGSB**, didukung **RangeIDC** (Bursa Shenzhen); US$5 miliar | Tiongkok | BP Batam "mengawal"; PJBTL PLN Batam 25–26 Mei 2026 | terkonfirmasi (Buletin Pemkot); pers |
| Batam | **Firmus "AI Factory"** 360 MW dengan Nvidia; dibangun DayOne | Australia/Singapura; pembiayaan belum jelas | — | belum terverifikasi (pembiayaan) |
| KI Kabil | **NeutraDC Nxera** BTM-1 18 MW, hingga 100 MW | Telkom (BUMN) mayoritas; Singtel dan Medco Power minoritas | **BUMN**; divestasi saham mayoritas NeutraDC sedang berjalan | pers |
| Kabil Industrial Tech Park | **DayOne** ±450 MW (511 MVA) | sama dengan DayOne di atas | BP Batam dan PLN Batam menandatangani pasokan (Apr 2026) | pers |
| Jatiluhur (Purwakarta) | **BDx CGK4**; Rp3,5 T; dihentikan Gubernur Jabar 28 Sep 2026 karena AMDAL/PBG belum terbit; Dirjen SDA: izin air tidak dikeluarkan | **I Squared Capital** (AS) melalui BDx; JV dengan Indosat (Ooredoo Hutchison) dan Lintasarta | — | terkonfirmasi/pers (`deals.md`, `das-citarum.md`) |
| Karawang | **DCI Indonesia** H2 (27 MW, bisa >600 MW); kredit BCA Rp17 T | Indonesia (Tbk) | — | pers |
| Jabodetabek | Lima pusat data PDG dijual ke **SMPlus Digital Investama** (Sinar Mas, lewat DSSA), diumumkan 21 Okt 2026. Lokasi: Jakarta Raya, Bandung, Surabaya, Pekanbaru; **bukan Batam** | Indonesia | — | pers (Indonesia Business Post, 23 Okt 2026) |

**Danantara (semua pers):**
- **27 Okt 2026, DTIIF:** MoU Telkom (induk NeutraDC), BPI Danantara, PLN, dan pengelola kawasan industri untuk "hub pusat data AI berbasis kawasan industri". Lokasi dan MW tidak disebut. Katadata, 30 Okt 2026.
- **Aturan "bring your own energy"** untuk pusat data >500 MW (22 Okt 2026).
- **Proyeksi nilai ekonomi >Rp30 T**; proyek akan diumumkan di New Asia Forum, Bali, 3–4 Des 2026, **yaitu besok dan lusa dari tanggal catatan ini**. Isi pengumumannya perlu dipantau.
- **CIO Danantara Pandu Sjahrir (13 Okt 2026, DBS Asia Future Forward):** "Kita harus berpikir mengenai risiko penting yang terjadi di sisi lingkungan dan masyarakat" dan "Kita bisa membuat data center, tetapi tiba-tiba penilaian lingkungan tidak berhasil" (Katadata, pers). **Kutipan ini bisa dipakai di opini**: dana negara sendiri mengakui risiko lingkungan.
- **INA ≠ Danantara.** Keduanya melapor langsung ke Presiden. CORE (Jul 2026) meminta pembagian peran keduanya diperjelas (Katadata, Kontan, pers). Telkom adalah BUMN, dan BUMN kini berada di bawah kewenangan Danantara (Jakarta Post, pers). Kaitan Danantara dengan NeutraDC Batam bersifat tidak langsung lewat Telkom. **Rumuskan hati-hati.**

### (d)2. Insentif KEK

- **PP 68/2021 tentang KEK Nongsa:** ditandatangani 8 Juni 2021; luas 166,45 ha; kegiatan "berbasis IT-digital dan pariwisata"; target investasi **Rp16 triliun** dan **16.500 tenaga kerja** (Setkab, terkonfirmasi sebagai rilis resmi; teks PP tidak terunduh). Sumber lain menyebut Rp39,9 T hingga 2040 (belum terverifikasi). Realisasi hingga triwulan III 2025: Rp4,27 T dan 1.807 tenaga kerja (cuplikan, **belum terverifikasi**). Ini untuk seluruh KEK, bukan hanya pusat data.
- **PP 40/2021 tentang Penyelenggaraan KEK** (terkonfirmasi, teks dibaca):
  - Pasal 71 ayat (1): fasilitas perpajakan, kepabeanan, cukai, lalu lintas barang, ketenagakerjaan, keimigrasian, pertanahan dan tata ruang, serta perizinan berusaha.
  - Pasal 73 ayat (1): PPh, PPN/PPnBM, bea masuk dan PDRI, cukai.
  - Pasal 75 ayat (1): "pengurangan Pajak Penghasilan badan" untuk penanaman modal pada kegiatan utama.
  - Pasal 78 ayat (1): bila tidak mendapat pengurangan PPh badan, ada fasilitas lain: pengurangan penghasilan neto hingga 30% dari nilai investasi, penyusutan dipercepat, PPh dividen 10%, dan kompensasi kerugian 10 tahun.
- **PMK 237/PMK.010/2020** (abstrak resmi JDIH Kemenkeu, terkonfirmasi):
  - PPN/PPnBM tidak dipungut atas berbagai penyerahan dan impor ke KEK, termasuk "pemanfaatan… Jasa Kena Pajak dari luar Daerah Pabean".
  - "Menteri melakukan evaluasi terhadap pemberian fasilitas… paling sedikit 5 tahun sekali." **Ini celah tekanan**: KEK Nongsa ditetapkan 2021, jadi evaluasi lima tahunannya jatuh sekitar 2026.
  - Besaran pengurangan PPh badan 100% selama 10/15/20 tahun untuk investasi minimal Rp100 miliar: **pers** (Bisnis, DDTC; jenjang 20 tahun hanya disebut satu sumber).
- Batam juga berstatus KPBPB (kawasan bebas), dengan fasilitas PPN sendiri. Fasilitas mana yang dipakai tiap pusat data belum diketahui (celah).

### (d)3. Lapangan kerja langsung dibandingkan air dan listrik

- **JLARC, *Data Centers in Virginia*, Report 598, 9 Des 2024** (https://jlarc.virginia.gov/pdfs/reports/Rpt598.pdf, **terkonfirmasi**):
  - "a typical 250,000-square-foot data center may have approximately 50 full-time workers… About half… are contract workers" (hlm. 13).
  - "at the height of construction, approximately 1,500 workers are on site" (hlm. 13–14).
  - "Most of these economic benefits derive from the construction phase rather than data centers' ongoing operations" (ringkasan).
  - Tabel 2-2: setiap $1 pengecualian pajak kembali **48 sen** ke kas negara bagian. Insentif ini "does not pay for itself" (hlm. 22–23).
- **Batam:** belum ditemukan angka resmi jumlah pekerja tetap pusat data yang sudah beroperasi. Yang ada hanya proyeksi EGSB 700–800 profesional (Buletin Statistik Kota Batam Vol. 42, 10 Jun 2026, mengutip Batam Pos/Bisnis; **terkonfirmasi sebagai isi dokumen Pemkot**).
  - Buletin yang sama mengutip survei AWS–Strand Partners: 57% pelaku usaha menyebut kekurangan tenaga ahli sebagai hambatan terbesar. Artinya klaim "tenaga lokal" butuh syarat pelatihan yang mengikat.
- **Tolok ukur industri** (pers, belum dicek ke sumber primer): 20–40 staf tetap per 100 MW pada kampus berskala sangat besar. Jangan dipakai sebagai angka utama.
- **Hitungan ilustratif DayOne Kabil 450 MW** dengan tolok ukur 20–40 per 100 MW: ±90–180 pekerja tetap untuk beban 450 MW, sekitar tiga kali selisih daya mampu dan beban puncak Batam saat ini (±143 MW). **Label: hitungan berbasis tolok ukur pers.** Di opini cukup ditulis "puluhan sampai ratusan pekerja tetap".

---

## Implikasi bagi tiga produk

**Opini (register kampanye):**
- Pertanyaan Lehuedé "whose lived experience and well-being counts in debates on AI extinction" adalah jembatan alami ke judul. Jawabannya: kepunahan yang nyata bukan robot, melainkan air dan anggaran karbon yang habis bagi orang yang tidak pernah ditanya.
- Pakai kutipan Pandu Sjahrir (Danantara) untuk menunjukkan bahwa pemerintah sendiri tahu risikonya.
- Pakai rasio "air per pekerja yang dijanjikan" dan "emisi setara jatah ±1 juta orang". Keduanya hitungan, jadi beri keterangan.

**Brief (register hukum, 1.500–2.000 kata):**
- Satu kalimat metode: "Dampak kumulatif tidak bisa dinilai tanpa ambang (IFC 2013). Ambang itu adalah daya dukung dan daya tampung (UU 32/2009 Pasal 12)." Kalimat ini memperkuat pesan utama dan rekomendasi KLH untuk menetapkan DDDTLH.
- Rumus rasio cekaman air bulanan (ambang 40%/80%) sebagai syarat izin, dengan data lokal. Ini sejalan dengan rumusan "kebutuhan yang ada ditambah yang dijanjikan tidak melebihi air musim kemarau".
- Insentif: Menteri Keuangan wajib mengevaluasi fasilitas KEK paling sedikit lima tahun sekali (PMK 237/2020). Usul: masukkan syarat air dan emisi dalam evaluasi itu. Rekomendasi kecil yang konkret untuk Kemenkeu dan Dewan Nasional KEK.
- **Hindari** di brief: ekstraktivisme, *sacrifice zones*, kolonialisme data, oligarki.

**Paper (register teoretis):**
- Bab kerangka: Schlosberg/Walker (empat dimensi), dengan padanan hukum Indonesia.
- Bab literatur: Hogan → Brodie → Lehuedé → Tironi & Albornoz → Michel & Dammann. Posisikan Batam/Jabar sebagai celah empiris dari "majority world".
- Bab metode: CIA enam langkah, penurunan batas planet (Häyhä tiga dimensi), rumus Aqueduct dengan data lokal, dan matriks untung/tanggung.
- Bab ekopol: tabel kepemilikan, insentif KEK, lapangan kerja, peran Danantara dan INA.
- Akui keterbatasan metode (pilihan etis normatif; Aqueduct tidak cocok untuk Batam; data pengambilan air tertutup).

---

## Celah yang belum terjawab

1. **Nilai Aqueduct 4.0 untuk sub-DAS Citarum** (cekaman dasar dan proyeksi 2030/2050) belum diambil. Perlu unduhan data atau akses Earth Engine.
2. **Teks PP 68/2021** (badan usaha pengelola KEK Nongsa, zona) tidak terunduh; peraturan.go.id dan BPK gagal. Nama badan usaha (PT Citra Sinar Global atau nama lain) **belum terverifikasi**.
3. **Fasilitas pajak yang benar-benar diterima** tiap operator (KEK atau KPBPB, besaran, jangka waktu) tidak ditemukan. Bisa diminta ke Dewan Nasional KEK atau DJP lewat permohonan informasi. Besaran 100%/10–20 tahun di PMK 237 baru berstatus pers.
4. **Jumlah pekerja tetap pusat data Batam yang sudah beroperasi** tidak ditemukan. Realisasi tenaga kerja KEK Nongsa hanya dari cuplikan, dan mencakup semua usaha, bukan hanya pusat data.
5. **Persentase saham INA** di JV DayOne Batam belum diketahui (sudah tercatat di `deals.md`).
6. **Pengumuman Danantara di New Asia Forum (3–4 Des 2026)** belum terjadi. Pantau apakah ada proyek di Batam atau Jabar.
7. **Asal modal BW Digital** dan pembiayaan Firmus–Batam belum diverifikasi.
8. **Isi lengkap Walker 2012, Schlosberg 2004, McDermott dkk. 2013, dan Duinker & Greig 2006** belum dibaca (hanya metadata dan abstrak). Jangan mengutip kalimat atau halaman dari karya-karya ini sebelum dibaca.
9. **Crawford 2021**: nomor halaman bab "Earth" tidak dicek. Jangan beri halaman.
10. **Artikel jurnal tentang pusat data di Batam atau Johor** tidak ditemukan. Preprint An Ha (SSRN 2026) belum dibaca.
11. **Penyebut neraca air Batam**: hitungan rasio 98% memakai kapasitas pasokan (3.700 + 80 L/s), bukan air terbarukan tersedia. Perlu data air andalan bulanan per waduk dari BP Batam/PT Air Batam Hilir untuk penerapan rumus yang benar.
12. **Ambang aliran lingkungan** untuk Citarum hilir dan waduk Batam belum ada. Bisa memakai standar praduga Richter dkk. sebagai sementara, tetapi perlu dicek apakah ada ketentuan Kementerian PU tentang debit pemeliharaan sungai.
