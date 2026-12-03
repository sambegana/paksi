# R1 — Pusat data/AI, emisi, anggaran karbon 1,5°C, dan pangan

Catatan riset untuk tim penulis WALHI (opini, brief v3, policy paper). Disusun 2 Desember 2026.

**Label status**
- **terkonfirmasi**: sumber primer dibuka dan teksnya dibaca.
- **terkonfirmasi (cuplikan)**: teks dari halaman resmi lembaga terbaca lewat cuplikan mesin pencari. Halamannya sendiri menolak akses langsung (HTTP 403), jadi konteks penuh belum dibaca. Sebelum terbit, minta satu orang membukanya manual di peramban.
- **pers**: media, rilis universitas, atau sumber sekunder.
- **belum terverifikasi**: belum ada sumber yang terbaca.
- **hitungan**: hitungan tim dari angka bersumber, bukan kutipan.

Situs yang menolak WebFetch (403) dan tidak dicari jalan pintasnya: iea.org, science.org, pubmed, bps.go.id, halaman HTML ipcc.ch. PDF resmi IPCC bisa diunduh dari ipcc.ch dan sudah dibaca. repository.pertanian.go.id tidak terjangkau dari sesi ini.

---

## Ringkasan untuk penulis (baca ini dulu)

1. **Porsi pusat data kecil, pertumbuhannya cepat, dan anggaran karbonnya hampir habis.** Pada 2024 pusat data memakai ±415 TWh, sekitar 1,5% listrik dunia. IEA memproyeksikan ±945 TWh pada 2030, lalu memperbaruinya menjadi 485 TWh (2025) → 950 TWh (2030). Emisinya sekitar 180 Mt CO₂, atau 0,5% emisi pembakaran. Sisa anggaran karbon 1,5°C (peluang 50%) adalah **130 Gt CO₂ dihitung sejak awal 2026**, setara sedikit lebih dari 3 tahun emisi saat ini (42 Gt/tahun). Per Desember 2026, sisanya tinggal sekitar dua tahun emisi (hitungan). Argumen yang tahan diperiksa: pertumbuhan dan penguncian fosil di anggaran yang tinggal sedikit. Argumen "pusat data menyebabkan 1,5°C terlewati" tidak tahan.
2. **Jangan menulis "dunia sudah melewati 1,5°C".** 2024 adalah tahun kalender pertama di atas 1,5°C (1,55 ± 0,13°C, WMO). Namun target Paris diukur sebagai rata-rata jangka panjang (biasanya 20 tahun). Pemanasan jangka panjang masih sekitar 1,34–1,41°C (WMO, 2025), dan pemanasan akibat manusia pada 2025 sekitar 1,37°C (Forster dkk. 2026). Rumusan yang aman: "WMO memperkirakan peluang 75% rata-rata lima tahun 2026–2030 melewati 1,5°C".
3. **Kalimat pangan terkuat untuk Indonesia ada di IPCC SR1.5 SPM B.5.3, bukan AR6.** Membatasi pemanasan pada 1,5°C dibanding 2°C diproyeksikan menghasilkan penurunan hasil panen jagung, padi, dan gandum yang lebih kecil, "terutama di … Asia Tenggara" (*high confidence*). AR6 WGII SPM B.4.3 menambahkan bahwa risiko ketahanan pangan naik dari sedang ke tinggi antara 1,5°C dan 2°C, dan pemanasan meningkatkan tekanan hama dan penyakit (*medium confidence*).
4. **Deutsch dkk. 2018 sering salah dikutip.** Yang naik 10–25% per °C adalah *kehilangan hasil panen akibat serangga*, bukan hasil panennya. Penulisnya sendiri menyebut peningkatan terbesar terjadi di wilayah beriklim sedang. Di daerah tropis, tempat sebagian besar padi tumbuh, kenaikannya lebih kecil. Jangan menulis "panen padi turun 10–25% per derajat".
5. **Rantai "pemanasan → wereng meledak di pantura" rapuh.** Ledakan wereng 2010–2011 di Jawa dikaitkan dengan La Niña dan penyalahgunaan insektisida. Satu skripsi IPB dengan model CLIMEX untuk Subang Utara justru memproyeksikan kesesuaian iklim bagi wereng *menurun* pada 2050-an. Gunakan bingkai "variabilitas iklim yang makin ekstrem dan sulit diprediksi", jangan "pemanasan menambah wereng".
6. **Produksi padi tidak sedang "terus anjlok".** Produksi turun pada 2023 (El Niño) dan 2024, lalu naik 13,29% pada 2025 menjadi 60,21 juta ton GKG (BPS). Yang tahan diperiksa adalah **kerentanan terhadap guncangan iklim** dan **persaingan lahan dan air**, bukan tren penurunan.
7. **Angka air per kueri jangan dijadikan inti argumen.** Angka Google (0,24 Wh; 0,03 g CO₂e; 0,26 mL per prompt teks median) dan angka Li dkk. (500 mL per 10–50 respons GPT-3) mengukur hal yang berbeda. Ahli akan mudah menyerang yang mana pun. Kekuatan WALHI ada di **agregat lokal**: liter per detik dari waduk tertentu pada musim kemarau. Satu temuan Li dkk. justru mendukung WALHI: kebutuhan air pendingin per kWh naik ketika suhu bola basah naik. Di Batam yang panas dan lembap, pemanasan menaikkan kebutuhan air pendingin, sehingga efek gunting terjadi di dua sisi.

---

## (a) IEA *Energy and AI* (April 2025) dan pembaruannya (2026)

| Klaim | Angka | Sumber | Status |
|---|---|---|---|
| Konsumsi listrik pusat data 2024 | ±415 TWh, ±1,5% konsumsi listrik global | IEA, *Energy and AI*, Executive Summary. https://www.iea.org/reports/energy-and-ai/executive-summary | terkonfirmasi (cuplikan). Kutipan: "around 415 terawatt hours (TWh), or about 1.5% of global electricity consumption in 2024" |
| Proyeksi 2030 (Base Case) | ±945 TWh, "just under 3%" listrik global | idem | terkonfirmasi (cuplikan) |
| Pendorong pertumbuhan | Tiongkok dan AS ±80% pertumbuhan global hingga 2030 | idem | terkonfirmasi (cuplikan) |
| Asia Tenggara | permintaan listrik pusat data "expected to more than double by 2030", sebagian karena hub Singapura–Johor | IEA, bab *Energy demand from AI*. https://www.iea.org/reports/energy-and-ai/energy-demand-from-ai | terkonfirmasi (cuplikan) |
| Emisi CO₂ pusat data saat ini | ±180 Mt CO₂ tidak langsung (dari listrik), **belum termasuk genset cadangan**, setara 0,5% emisi pembakaran (35.000 Mt pada 2024) | IEA, bab *AI and climate change*. https://www.iea.org/reports/energy-and-ai/ai-and-climate-change | terkonfirmasi (cuplikan). Kutipan: "Data centres account for around 180 Mt of indirect CO2 emissions today … 0.5% of combustion emissions today" |
| Emisi ke depan (Base Case) | puncak ±320 Mt sekitar 2030, lalu turun landai ke ±300 Mt pada 2035, ±1% emisi pembakaran | IEA, bab *Energy supply for AI* | terkonfirmasi (cuplikan) untuk 320/300 Mt; porsi 1% dari cuplikan |
| Kasus pertumbuhan tinggi | "Emissions from electricity consumption in data centres could rise to 500 Mt, or 1.5% of total energy emissions" (2035) | Slide IEA (S. Singh) di simposium ITU Feb 2026, hlm. 6–7. https://www.itu.int/en/ITU-T/climatechange/symposia/202602/Documents/Siddharth%20Singh%20PPT.pdf | terkonfirmasi (PDF dibaca). Skenarionya tidak disebut di slide; cuplikan laporan menyebut 1,4% pada *Lift-Off Case*. **Jangan pakai 500 Mt sebagai angka utama.** |
| Pembaruan 2026 | 485 TWh (2025) → ±950 TWh (2030); permintaan listrik pusat data naik 17% pada 2025; pusat data yang dioptimalkan untuk AI naik tiga kali lipat 2025–2030 | IEA, *Key questions on energy and AI* (April 2026). https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary ; slide IEA 11 Juni 2026 (ADB Asia Clean Energy Forum). https://asiacleanenergyforum.adb.org/wp-content/uploads/2026/06/Key-questions-on-energy-and-AI.pdf | 485/950 TWh: terkonfirmasi (cuplikan). Slide dibaca: "data centre electricity demand grew by almost 20% in 2025"; "our central data centre demand outlook to 2030 remains close to the trajectory set out in our 2025 report"; belanja modal lima perusahaan teknologi "is now larger than global investment in oil and natural gas production" |
| Energi per kueri | Slide IEA 2026: pembangkitan teks sederhana memakai energi sangat kecil (skala sumbu <0,4 Wh); mode agentik jauh lebih besar (sumbu hingga puluhan Wh) | slide IEA 11 Juni 2026, hlm. 5–6 | terkonfirmasi untuk pesan kualitatif. Angka per batang tidak terbaca (grafik), **jangan dikutip sebagai angka** |
| Turbin gas | pesanan turbin gas global melonjak; 47 GW pembangkit gas di lokasi pusat data sedang direncanakan di AS | slide IEA 2026, hlm. 10 | terkonfirmasi (PDF). Relevan untuk argumen penguncian fosil: pola "bawa pembangkit sendiri" berbasis gas adalah tren global |

**Pembanding Asia Tenggara (Ember, think tank, bukan IEA).** Ember, *From AI to emissions: Aligning ASEAN's digital growth with energy transition goals* (27 Mei 2025; penulis utama Shabrina Nadhila). https://ember-energy.org/app/uploads/2025/05/Report-From-AI-to-emissions-ASEAN.pdf. **Status: terkonfirmasi (PDF dibaca), tetapi ini proyeksi think tank.**
- Konsumsi listrik pusat data Indonesia diproyeksikan naik 6,7 TWh (2024) → 26 TWh (2030).
- Emisi sektor listrik pusat data Indonesia "expected to quadruple (+13 MtCO2e)".
- Kapasitas operasi Indonesia 307 MW (Februari 2025). Ember menyebut Batam sebagai "Indonesia's secondary data centre hub".
- Faktor emisi jaringan JAMALI 0,78 → 0,70 t CO₂e/MWh (2019 → 2030), turun hanya 9,4%.
- Emisi pusat data di jaringan JAMALI naik ke 19 Mt CO₂e pada 2030. Angka 2024-nya tidak terbaca di PDF karena masalah glif.

**Implikasi bagi tulisan**
- Jujur soal porsi, karena kejujuran ini justru memperkuat argumen. Pusat data ±0,5% emisi pembakaran global. Rumusan yang tahan: "kecil hari ini, tumbuh paling cepat, dan setiap pembangkit baru yang dibangun untuknya akan hidup lebih lama dari sisa anggaran karbon".
- Angka 180 Mt belum termasuk genset cadangan. IEA sendiri menyebutnya, jadi angka itu batas bawah.
- Hitungan pembanding (hitungan): 180 Mt ÷ 42.000 Mt ≈ 0,43% dari total CO₂ tahunan, termasuk lahan. Bila emisi pusat data 2026–2035 rata-rata ±300 Mt/tahun (Base Case IEA), kumulatifnya ±3 Gt, atau ±2–2,5% dari 130 Gt sisa anggaran. Angka ini kecil tetapi nyata, dan kenaikannya terjadi justru ketika semua sektor lain harus turun.

---

## (b) Sisa anggaran karbon 1,5°C: Forster dkk., *Indicators of Global Climate Change 2025* (ESSD, 2026)

**Sumber.** Forster, P. M., Walsh, T., Smith, C., Lamb, W. F., Lamboll, R., dkk. (2026). *Indicators of Global Climate Change 2025: annual update of key indicators of the state of the climate system and human influence*. *Earth System Science Data*, 18, 3889–3933. Terbit 11 Juni 2026. https://essd.copernicus.org/articles/18/3889/2026/ — **terkonfirmasi (teks artikel dibaca)**. Ini pembaruan tahunan keempat. Edisi sebelumnya (ESSD 2025) memakai angka 130 Gt yang sama, dihitung sejak awal 2025.

| Klaim | Angka | Status |
|---|---|---|
| Sisa anggaran karbon (RCB) 1,5°C, peluang 50% | **130 Gt CO₂ dihitung sejak awal 2026**. Kutipan: "the RCB estimate of 130 GtCO2 (50 % likelihood) would be exhausted in a little more than 3 years" | terkonfirmasi |
| Laju emisi pembanding | 42 Gt CO₂/tahun ("from Table 1 with additional accounting for cement carbonation sink") | terkonfirmasi |
| CO₂ fosil dan industri | 38,6 ± 3,1 Gt (2024); proyeksi 2025: 38,9 ± 3,1 Gt | terkonfirmasi |
| Emisi GRK total | rata-rata 2015–2024 "at an all-time high of 54.6 ± 5.5 GtCO2e yr−1" | terkonfirmasi |
| Pemanasan teramati 2016–2025 | 1,26 [1,13–1,36]°C, dengan 1,24 [1,0–1,5]°C akibat manusia | terkonfirmasi |
| Pemanasan akibat manusia tahun 2025 | 1,37°C, naik 0,27 [0,2–0,4]°C per dekade | terkonfirmasi |
| RCB peluang 66%/83% dan untuk 1,6–2,0°C | ada di Tabel 8 (gambar), **tidak terbaca** | belum terverifikasi |

**Dinyatakan dalam tahun emisi saat ini (hitungan).** 130 ÷ 42 ≈ 3,1 tahun sejak 1 Januari 2026. Pada akhir 2026, sekitar 42 Gt sudah terpakai, sehingga sisa ±88 Gt ≈ **±2 tahun emisi sejak awal 2027**. Tulis "sekitar dua tahun emisi dunia pada laju sekarang", jangan "dua tahun lagi kiamat". RCB adalah estimasi probabilistik dengan ketidakpastian besar, bukan tenggat tetap.

**Implikasi (sesuai logika yang disepakati).** "Anggaran karbon = daya tampung atmosfer" sejalan dengan UU 32/2009 Pasal 1 angka 8, karena keduanya berlogika beban kumulatif. Contoh hitungan untuk opini atau paper: sembilan pusat data Nongsa menghasilkan 1,5–2,1 juta t CO₂ per tahun (hitungan WALHI sebelumnya). Selama umur pembangkit 30 tahun, totalnya 45–63 juta t. Bandingkan dengan ±88 Gt sisa anggaran global: porsinya sangat kecil secara global (±0,05–0,07%). **Jangan memakai perbandingan ini untuk menakut-nakuti.** Pakai untuk menunjukkan logikanya: setiap izin mengambil jatah dari anggaran yang sudah hampir habis, persis seperti kuota beban kumulatif per kawasan.

---

## (c) WMO: 2024 di atas 1,5°C dan bedanya dengan target Paris

| Klaim | Sumber | Status |
|---|---|---|
| 2024: 1,55 ± 0,13°C di atas rata-rata 1850–1900, kemungkinan tahun kalender pertama di atas 1,5°C | WMO, *State of the Global Climate 2024*, rilis 19 Maret 2025. https://wmo.int/media/news/wmo-report-documents-spiralling-weather-and-climate-impacts | terkonfirmasi |
| Pemanasan jangka panjang "between 1.34 and 1.41 °C compared to the 1850-1900 baseline" | idem | terkonfirmasi |
| Satu tahun di atas 1,5°C tidak berarti target jangka panjang Paris tak tercapai. Sekjen WMO Celeste Saulo menyebutnya "a wake-up call" | idem | terkonfirmasi (parafrase dari halaman WMO) |
| 2025: ±1,43 ± 0,13°C, tahun terpanas kedua atau ketiga; 2015–2025 adalah 11 tahun terpanas | WMO, *State of the Global Climate 2025*, 23 Maret 2026. https://wmo.int/node/38410 ; ringkasan 1 halaman: https://wmo.int/sites/default/files/2026-03/State%20of%20the%20Climate%202025_1%20pager_final.pdf | terkonfirmasi untuk 1,43°C; rincian lain dari cuplikan |
| Peluang 75% ("likely") rata-rata lima tahun 2026–2030 >1,5°C; peluang 91% setidaknya satu tahun >1,5°C. "The 1.5°C (and 2.0°C) levels specified in the Paris Agreement refer to long-term warming sustained over an extended period, typically assessed over 20 years." | WMO/Met Office, *Global Annual to Decadal Climate Update 2026–2035*, 28 Mei 2026. https://wmo.int/media/news/new-report-suggests-more-global-temperature-records-ahead | terkonfirmasi |

**Implikasi.** Rumusan yang tahan untuk opini: "Tahun 2024 sudah melewati 1,5°C. Rata-rata jangka panjangnya, yang dipakai Persetujuan Paris, belum, tetapi WMO menaksir peluang 75% rata-rata 2026–2030 akan melewatinya." Jangan menulis "Bumi sudah melewati batas Paris", karena klimatolog akan langsung mengoreksinya.

---

## (d) IPCC: hasil panen, ketahanan pangan, dan hama pada 1,5°C vs 2°C

Semua kutipan di bawah dibaca dari PDF resmi IPCC (**terkonfirmasi**).

1. **IPCC SR1.5 (2018), SPM paragraf B.5.3, hlm. SPM-9 (berkas SPM):** "Limiting warming to 1.5°C compared with 2°C is projected to result in smaller net reductions in yields of maize, rice, wheat, and potentially other cereal crops, particularly in sub-Saharan Africa, **Southeast Asia**, and Central and South America, and in the CO2-dependent nutritional quality of rice and wheat (*high confidence*)." Rujukan bab: {3.4.6, 3.5.4, 3.5.5, Box 3.1, CCB 6 Bab 3, CCB 9 Bab 4}.
   - SR1.5 SPM B.5.1: kelompok berisiko tinggi mencakup "local communities dependent on agricultural or coastal livelihoods" (*high confidence*). Membatasi pada 1,5°C dibanding 2°C dapat mengurangi jumlah orang yang terpapar risiko iklim dan rentan miskin "by up to several hundred million by 2050" (*medium confidence*).
   - PDF: https://www.ipcc.ch/site/assets/uploads/sites/2/2022/06/SPM_version_report_LR.pdf
2. **IPCC AR6 WGII (2022), SPM paragraf B.4.3** (berkas SPM WGII; buku lengkap SPM hlm. 3–33): "Climate change will increasingly put pressure on food production and access, especially in vulnerable regions … (*high confidence*). … will increase risks to food security … in vulnerable regions **from moderate to high between 1.5°C and 2°C** global warming level, with no or low levels of adaptation (*medium confidence*). … Global warming will progressively weaken soil health and ecosystem services such as pollination, **increase pressure from pests and diseases** … (*medium confidence*)." Catatan: wilayah yang disebut paling parah pada ≥2°C adalah Afrika Sub-Sahara, Asia Selatan, Amerika Tengah dan Selatan, serta Pulau Kecil. Asia Tenggara tidak disebut eksplisit di kalimat ini.
   - AR6 WGII SPM B.1.3 (teramati): produktivitas pertanian global naik, tetapi perubahan iklim "has slowed this growth over the past 50 years globally (*medium confidence*)". Dampak terbesar pada kerawanan pangan akut teramati antara lain di Asia (*high confidence*), dan dampaknya terutama mengenai "small-scale food producers and low-income households".
   - PDF: https://www.ipcc.ch/report/ar6/wg2/downloads/report/IPCC_AR6_WGII_SummaryForPolicymakers.pdf
3. **IPCC AR6 WGII Bab 5 (*Food, Fibre and Other Ecosystem Products*)**. PDF: https://www.ipcc.ch/report/ar6/wg2/downloads/report/IPCC_AR6_WGII_Chapter05.pdf
   - Ringkasan Eksekutif, **hlm. 718**: sebaran hama, gulma, dan penyakit akan berubah dan "their control will become costlier (*medium confidence*)".
   - §5.2.1, **hlm. 724**: pemanasan antropogenik menekan hasil tiga tanaman pokok rata-rata 5,3% sepanjang 1961–2017 (padi 4,2%; Moore 2020). Pemanasan juga memperlambat pertumbuhan produktivitas faktor total pertanian sebesar 21% (Ortiz-Bobea dkk. 2021).
   - §5.4.3.2, **hlm. 735**: "most simulations do not fully account for responses to pests, diseases…". Bagian ini mengutip Deutsch dkk. (2018): kehilangan hasil padi, jagung, dan gandum diproyeksikan naik 10–25% per °C. Juga mencatat risiko gagal panen jagung serentak naik dari 6% ke 40% pada 1,5°C dan 54% pada 2°C (Gaupp 2019).
   - hlm. 742: meta-analisis global memperkirakan kehilangan hasil 3–7% per °C (Zhao dkk. 2017).
4. **IPCC AR6 SYR (2023), SPM**
   - A.2.4: perubahan iklim "has reduced food security" (*high confidence*).
   - B.2.2: risiko "higher for global warming of 1.5°C than at present, and even higher at 2°C (*high confidence*)".
   - **B.2.3**: kerawanan pangan akibat iklim berinteraksi dengan "competition for land between urban expansion and food production" (*high confidence*). Kalimat ini relevan untuk pusat data di lahan sawah Jawa Barat.
   - Catatan Gambar SPM.3: model hasil panen "do not represent pests, diseases…". Inilah alasan Deutsch dkk. dipakai sebagai pelengkap.
   - PDF: https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_SPM.pdf

**Implikasi.** Rantai iklim–pangan yang tahan diperiksa: "IPCC menilai, dengan keyakinan tinggi, bahwa menahan pemanasan di 1,5°C alih-alih 2°C berarti penurunan hasil padi yang lebih kecil, terutama di Asia Tenggara." Kalimat ini yang paling langsung relevan untuk Indonesia. Jangan menempelkan angka persentase global ke Indonesia.

---

## (e) Deutsch dkk. 2018, *Science*

**Sumber.** Deutsch, C. A., Tewksbury, J. J., Tigchelaar, M., Battisti, D. S., Merrill, S. C., Huey, R. B., & Naylor, R. L. (2018). Increase in crop losses to insect pests in a warming climate. *Science*, 361(6405), 916–919. DOI 10.1126/science.aat3466. Abstrak dibaca lewat Europe PMC (**terkonfirmasi**). Situs science.org menolak (403). PDF di halaman penulis juga 403.

- Abstrak: "Global yield losses of these grains are projected to increase by 10 to 25% per degree of global mean surface warming. Crop losses will be most acute in areas where warming increases both population growth and metabolic rates of insects. These conditions are **centered primarily in temperate regions**, where most grain is produced."
- Rilis University of Washington (30/8/2018, **pers**): pada +2°C, median kenaikan kehilangan akibat serangga 31% (jagung), **19% (padi)**, 46% (gandum). Di tropis, suhu "already at optimal conditions" untuk serangga, jadi pemanasan tidak mendongkrak aktivitasnya sebesar di wilayah beriklim sedang. https://www.washington.edu/news/2018/08/30/climate-change-insects-crops/
- AR6 WGII Bab 5 hlm. 735 mengutipnya (terkonfirmasi).

**Cara mengutip yang benar.** "Kehilangan panen akibat serangga diproyeksikan bertambah 10–25% untuk setiap derajat pemanasan global (Deutsch dkk., 2018)." Artinya *bagian panen yang dimakan hama bertambah*, bukan *panen turun 10–25%*. Untuk padi tropis efeknya lebih kecil. Ahli entomologi akan langsung mematahkan versi yang salah.

---

## (f) Ortiz-Bobea dkk. 2021, *Nature Climate Change*

**Sumber.** Ortiz-Bobea, A., Ault, T. R., Carrillo, C. M., Chambers, R. G., & Lobell, D. B. (2021). Anthropogenic climate change has slowed global agricultural productivity growth. *Nature Climate Change*, 11, 306–312 (daring 1 April 2021). DOI 10.1038/s41558-021-01000-1. Abstrak dibaca dari metadata halaman penerbit (**terkonfirmasi**).

- Kutipan: "ACC has reduced global agricultural TFP by about 21% since 1961, a slowdown that is equivalent to losing the last 7 years of productivity growth. The effect is substantially more severe (a reduction of ~26–34%) in warmer regions such as Africa and Latin America and the Caribbean."
- Versi pracetak arXiv menyebut "9 years" dan "~30–33%". **Pakai angka versi terbit: 7 tahun; 26–34%.**
- AR6 WGII Bab 5 hlm. 724 mengutipnya (terkonfirmasi).

**Cara mengutip yang benar.** Yang diukur adalah *produktivitas faktor total* (output per seluruh input), bukan hasil panen per hektare, dan dibandingkan dengan dunia kontrafaktual tanpa perubahan iklim antropogenik. Rumusan aman: "produktivitas pertanian dunia sekitar 21% lebih rendah daripada seandainya tidak ada pemanasan akibat manusia sejak 1961, setara kehilangan tujuh tahun kemajuan". Studi ini tidak memuat angka khusus Indonesia.

---

## (g) Bukti Indonesia

### g1. Produksi padi dan El Niño 2023 (BPS)
| Klaim | Sumber | Status |
|---|---|---|
| 2022: 54,75 juta t GKG. Angka sementara 2023: 53,63 juta t, turun 1,12 juta t (−2,05%) | BPS, rilis 16 Okt 2023. https://www.bps.go.id/id/pressrelease/2023/10/16/2037/luas-panen-dan-produksi-padi-di-indonesia-2023--angka-sementara-.html | terkonfirmasi (cuplikan; situs 403) |
| Angka tetap 2023: luas panen 10,21 juta ha, produksi 53,98 juta t GKG, beras 31,10 juta t | BPS, rilis 1 Mar 2024 dan ringkasan eksekutif Mei 2024. https://www.bps.go.id/id/publication/2024/05/06/69834d72f7ef1c32eee5c4b6/ | terkonfirmasi (cuplikan). Selisih dengan 2022 bila 2022 tidak direvisi: −0,77 juta t (−1,4%) (hitungan) |
| 2024: 53,14 juta t GKG, turun 838,27 ribu t (−1,55%); penurunan terjadi pada Januari–April | BPS, rilis 3 Feb 2025. https://www.bps.go.id/id/pressrelease/2025/02/03/2414/ | terkonfirmasi (cuplikan); keterangan Januari–April dari Antara (pers) |
| **2025: 60,21 juta t GKG, naik 13,29%; luas panen 11,32 juta ha (+12,69%); beras 34,69 juta t** | BPS, rilis 2 Feb 2026. https://www.bps.go.id/id/pressrelease/2026/02/02/2545/ ; publikasi 3 Agustus 2026 | terkonfirmasi (cuplikan) |
| BPS mengaitkan penurunan 2023 (±650 ribu t beras) dengan El Niño | dari cuplikan pencarian | **belum terverifikasi** di teks BPS |
| Mentan: produksi turun ±5%, kekeringan mengenai 870.000 ha; Plt Mentan/Kepala Bapanas: El Niño memangkas 1,2 juta t | Tempo English; Bangkok Post | pers (pernyataan pejabat, proyeksi pertengahan 2023) |
| FAO GIEWS: produksi padi 2023 di bawah rata-rata (±53,3 juta t), terutama karena tanam berkurang akibat hujan langka Agustus–November 2023 | FAO GIEWS country brief Indonesia | pers/sekunder (dari cuplikan; halaman berpindah, belum dibaca) |

**Implikasi.** El Niño 2023 adalah contoh guncangan iklim nyata terhadap pangan. Namun data 2025 menunjukkan pemulihan kuat. Bingkai yang tahan: **"kerentanan"**, yaitu sekali kemarau panjang menghapus sekitar satu juta ton. Jangan memakai bingkai "tren penurunan". Kaitan ke pusat data harus lewat **air dan lahan yang sama** (Jatiluhur mengairi ±240.000 ha sawah pantura), bukan lewat emisi Indonesia yang "menyebabkan" El Niño.

### g2. Iklim dan wereng/OPT
| Klaim | Sumber | Status |
|---|---|---|
| Luas serangan wereng di Jawa 137.768 ha (2010) dan 223.656 ha (2011); 36.065 ha puso (2011) | Thorburn, C. (2015). The Rise and Demise of Integrated Pest Management in Rice in Indonesia. *Insects*, 6(2), 381–408. https://doi.org/10.3390/insects6020381 (PMC4553486) | metadata terkonfirmasi (Crossref/Europe PMC: Craig Thorburn, *Insects* 6(2):381–408, 17 Apr 2015); angka tabel dari cuplikan, artikel belum dibaca penuh |
| Wereng coklat adalah "insecticide-induced resurgent pest"; dukungan PHT melemah setelah 1998 | idem | pers (cuplikan) |
| Heong (IRRI): penyalahgunaan insektisida penyebab penting ledakan wereng di Thailand, Indonesia, Filipina | IRRI *Rice Today*, "Letting nature manage its battles". https://ricetoday.irri.org/letting-nature-manage-its-battles/ | pers |
| Ledakan wereng terjadi pada periode La Niña 2010–2011 | Antara; pernyataan dosen UGM | pers |
| Skripsi IPB (Fathurohman, Koesmaryono, Sugiarto, 2021), model CLIMEX, Subang Utara: indeks ekoklimatik (EI) baseline 2011–2020 = 62 (sesuai untuk wereng). El Niño menurunkan EI menjadi 46 (2015) dan 43 (2019). Proyeksi 2050-an: EI **turun** menjadi 45/39 (CCSM4) dan 55/50 (MIROC5) | https://repository.ipb.ac.id/handle/123456789/107650 | terkonfirmasi (abstrak dibaca). **Bobot bukti rendah karena skripsi S1**, tetapi arahnya berlawanan dengan narasi "pemanasan = wereng naik" |
| Ledakan wereng musim kemarau 1998 di Jawa Barat dikaitkan dengan suhu, hujan, dan kelembapan (La Niña) | makalah Balitbangtan (repository.pertanian.go.id) | belum terverifikasi (host tidak terjangkau dari sesi ini) |
| Studi lapangan 2018 (*Jurnal Agrikultura*, Unpad): suhu, kelembapan, dan hujan tidak berpengaruh signifikan pada fluktuasi populasi wereng di lokasinya | https://journals.unpad.ac.id/agrikultura/article/download/19250/8965 | pers (cuplikan) |
| Data resmi Kementan tentang luas serangan OPT per musim (Ditjen Tanaman Pangan / Ditlin) | — | belum terverifikasi (belum ditemukan) |

**Implikasi.** Ahli hama akan mematahkan "pemanasan → wereng meledak di pantura". Literatur Indonesia menunjuk dua penyebab: **insektisida** (resurgensi) dan **anomali basah La Niña**, bukan kenaikan suhu rata-rata. Rumusan yang tahan: "IPCC menilai pemanasan menambah tekanan hama dan membuat pengendaliannya makin mahal. Di Indonesia, ledakan wereng 2010–2011 terjadi di tahun La Niña, dan petani harus menanggung biaya pengendalian yang makin tinggi." Dari sini sudut ekopol bisa masuk: risiko iklim ditanggung petani kecil, keuntungan pusat data dinikmati operator.

### g3. Proyeksi iklim Jawa Barat dan Kepulauan Riau
| Klaim | Sumber | Status |
|---|---|---|
| BMKG menyediakan peta proyeksi suhu dan curah hujan CMIP6 (ansambel 19 GCM, downscaling 25 km × 25 km, skenario SSP245/SSP370/SSP585, periode 2021–2050 dan 2071–2100, baseline 1981–2010). **Tidak ada angka per provinsi dalam teks**; data provinsi diminta ke Direktorat Perubahan Iklim BMKG | https://www.bmkg.go.id/iklim/proyeksi-perubahan-curah-hujan ; https://www.bmkg.go.id/iklim/proyeksi-perubahan-suhu-udara | terkonfirmasi (metode). Angka Jabar/Kepri belum terverifikasi |
| BMKG (Februari 2026): suhu Indonesia dapat naik hingga 1,6°C pada 2021–2050; wilayah utara lebih basah hingga 8%, wilayah selatan lebih kering hingga −9% | pemberitaan (Metro TV dll.) | pers |
| DAS Citarum Hulu: gabungan perubahan tutupan lahan dan iklim (CMIP5, RCP6 dan RCP8.5, 2030–2050) "may result in a significant decrease of low flow" | Kuntoro, A. A., Cahyono, M., & Soentoro, E. A. (2018). *Journal of Engineering and Technological Sciences*, 50(3). DOI 10.5614/j.eng.technol.sci.2018.50.3.4 | terkonfirmasi (abstrak). Besarannya tidak ada di abstrak. Ini hulu Saguling, bukan inflow Jatiluhur langsung |
| Studi lain (HadCM3 + WEAP) justru memproyeksikan ketersediaan air DAS Citarum **naik** pada 2050-an/2080-an | Santikayasa, Babel & Shrestha. https://core.ac.uk/download/276620227.pdf | pers (cuplikan; belum dibaca) |
| Pada tahun kekeringan ekstrem, aliran keluar minimum kaskade Citarum <50 m³/detik | Boer dkk., presentasi AIM workshop. https://www-iam.nies.go.jp/aim/AIM_workshop/aimws_12/presentation/s03_boer_ppt.pdf | pers (cuplikan) |
| Pesisir Jakarta (bukan Jabar): kenaikan suhu baseline 1,1°C; proyeksi +0,5–1°C (2050) dan +1–3°C (2100); hujan ekstrem periode ulang 100 tahun naik 15–26% | Suwarman, R., dkk. (2022). *Buletin Oseanografi Marina*, 11(1), 99–110. DOI 10.14710/buloma.v11i1.42749 | terkonfirmasi (abstrak dibaca). Hanya pembanding wilayah |
| Batam (Waduk Duriangkang, metode F.J. Mock): debit andalan tahun basah/normal/kering 5,76 / 4,32 / 3,25 m³/detik; pada tahun kering neraca **defisit pada September** | *Sigma Teknika* (Unrika), 2022. https://journal.unrika.ac.id/index.php/sigmateknika/article/download/4136/pdf | pers (cuplikan; belum dibaca) |
| Proyeksi iklim (CMIP6) khusus Batam/Kepri | — | **belum terverifikasi: tidak ditemukan studi** |

**Implikasi.** Untuk Jatiluhur dan Batam belum ada proyeksi iklim resmi tingkat lokal yang bisa dikutip. Sinyal proyeksi untuk Citarum juga **tidak sepakat**: satu studi menunjukkan debit rendah turun, satu lagi menunjukkan ketersediaan air naik. Rumusan yang tahan: "Kemarau ekstrem seperti El Niño 2023 sudah membuat Waduk Jatiluhur dan Waduk Nongsa menyusut. Ilmu iklim memproyeksikan kejadian ekstrem makin sering (IPCC). Izin pusat data harus dihitung terhadap air musim kemarau terburuk, bukan rata-rata." Rumusan ini juga mendukung syarat izin di brief ("air musim kemarau"). Jangan menulis "BMKG memproyeksikan Jabar makin kering" tanpa angka resmi.

---

## (h) Jejak air dan energi AI per kueri beserta kritik metodenya

### h1. Li, Yang, Islam & Ren, "Making AI Less 'Thirsty'"
**Sumber.** Li, P., Yang, J., Islam, M. A., & Ren, S. (2025). Making AI Less 'Thirsty': Uncovering and addressing the secret water footprint of AI models. *Communications of the ACM*. DOI 10.1145/3724499. Pracetak arXiv 2304.03271 (2023). PDF versi CACM dibaca: https://crystal.uta.edu/~mislam/pdfs/2025_CACM.pdf (**terkonfirmasi**). Volume dan nomor CACM belum dicek.

- "training GPT-3 in Microsoft's U.S. datacenters can consume a total of 5.4 million liters of water, including 700,000 liters of scope-1 onsite water consumption."
- "GPT-3 needs to 'drink' (that is, consume) a 500ml bottle of water for roughly 10–50 medium-length responses, depending on when and where it is deployed." Angka ini **mencakup air scope-2** (air pembangkit listrik), bukan hanya air pendingin di lokasi.
- Proyeksi: pengambilan air (withdrawal) scope-1 + scope-2 AI global 4,2–6,6 miliar m³ pada 2027. Konsumsi (yang menguap) 0,38–0,60 miliar m³.
- Konsep kunci: **withdrawal ≠ consumption**. Pusat data menguapkan ±1–9 L/kWh energi server (1 L/kWh rata-rata tahunan Google; 9 L/kWh pusat data besar di musim panas Arizona). Air pembangkit di AS rata-rata: withdrawal 43,8 L/kWh, konsumsi 3,1 L/kWh. Scope-2 Meta 3,7 L/kWh (2023).
- **Penting untuk Batam:** WUE di lokasi "increases significantly for cooling towers when the outside wet bulb temperature increases". Di iklim panas dan lembap, dan makin parah dengan pemanasan, air pendingin per kWh naik. Ini dukungan ilmiah untuk efek gunting dari sisi permintaan.
- Sebagian besar jejak air AI adalah *blue water* (sungai, danau, air tanah), yang langsung bersaing dengan kebutuhan manusia.

**Kritik metode.** Angka per respons sangat bergantung pada lokasi, waktu, model (GPT-3, 2020), dan asumsi perangkat keras. Model baru lebih efisien per token, tetapi pemakaiannya jauh lebih banyak. Media sering salah mengutip, misalnya "sebotol per email". Google membandingkan angka 0,26 mL-nya dengan estimasi ±50 mL dari karya Ren. Ren membantah perbandingan itu karena angkanya memasukkan air pembangkit (pers, The Verge/TechRadar).

### h2. Luccioni dkk.
- Luccioni, A. S., Jernite, Y., & Strubell, E. (2024). Power Hungry Processing: Watts Driving the Cost of AI Deployment? *ACM FAccT '24*, Rio de Janeiro. arXiv 2311.16863 (**terkonfirmasi**, teks HTML dibaca).
  - Rata-rata energi per 1.000 inferensi: pembangkitan gambar **2,9 kWh**; klasifikasi teks **0,002 kWh**; pembangkitan teks ±0,047 kWh (Tabel 2; teks makalah tidak konsisten 0,042/0,05).
  - Model gambar paling boros memakai 11,49 kWh per 1.000 gambar, setara 522 kali pengisian ponsel.
  - "multi-purpose, generative architectures are orders of magnitude more expensive than task-specific systems."
  - Batasan: diukur di satu node A100 di satu region AWS (us-west-2); "not representative of all deployment contexts".
- Luccioni, A. S., Viguier, S., & Ligozat, A.-L. (2022/2023). Estimating the Carbon Footprint of BLOOM, a 176B Parameter Language Model. arXiv 2211.02001 (**terkonfirmasi**, abstrak). Pelatihan menghasilkan ±24,7 t CO₂e (daya dinamis saja) atau 50,5 t bila termasuk pembuatan perangkat dan konsumsi operasional. Venue terbit (JMLR) belum dicek.
- Luccioni, S., Gamazaychikov, B., Alves da Costa, T., & Strubell, E. (2025). Misinformation by Omission: The Need for More Environmental Transparency in AI. arXiv 2506.15572 (**terkonfirmasi**, abstrak). Transparensi menurun ketika model makin besar. Mitos dampak lingkungan AI lahir dari estimasi "inaccurate or de-contextualized". Penulis menuntut keterbukaan data, sejalan dengan tuntutan keterbukaan data WALHI.

### h3. Google (Agustus 2025)
**Sumber.** Elsworth, C., Huang, K., Patterson, D., Schneider, I., dkk. (2025). Measuring the environmental impact of delivering AI at Google Scale. arXiv 2508.15734, 21 Agustus 2025 (**terkonfirmasi**, abstrak dan teks HTML dibaca).

- Median prompt teks Gemini Apps: **0,24 Wh; 0,03 g CO₂e; 0,26 mL air** ("five drops"). Dalam 12 bulan, energi turun 33 kali dan jejak karbon turun 44 kali.
- Batas sistem: akselerator aktif, host, kapasitas mesin menganggur, dan overhead pusat data. Dengan batas sempit ("existing approach"), angkanya hanya 0,10 Wh.
- Emisi memakai **faktor market-based**: lokasi 345 g/kWh dikurangi kredit energi bersih 251 g/kWh menjadi faktor bersih 94 g CO₂e/kWh (2024).
- Air dihitung **hanya dari pendingin di lokasi** (WUE 1,15 L/kWh). Air pembangkit listrik tidak masuk.
- Pelatihan model dikecualikan ("We leave the measurement of AI model training to future work").
- Statistik yang dipakai median, dengan alasan distribusinya miring.
- **Kritik** (MIT Technology Review, 21/8/2025, pers): Luccioni mencatat jumlah total kueri harian tidak dibuka, sehingga dampak total tidak bisa dihitung, dan "This is not a replacement or proxy for standardized comparisons". Laporan hanya mencakup teks; gambar dan video jauh lebih boros. Ren dan Alex de Vries-Gao mengkritik perbandingan median Google dengan angka rata-rata mereka serta pengecualian air pembangkit (pers, TechRadar/The Verge).

**Implikasi untuk tulisan.** Angka per kueri **tidak mendukung** argumen WALHI, karena satu prompt teks memang kecil. Debat "sebotol vs lima tetes" adalah perangkap. Pakai tiga kalimat ini:
1. "Yang menentukan bukan satu kueri, tetapi miliaran kueri dan kapasitas ratusan megawatt yang dibangun di satu waduk."
2. "Angka resmi perusahaan memakai batas yang mereka pilih sendiri: air pembangkit tidak dihitung, emisi dihitung setelah kredit energi bersih, dan jumlah total kueri tidak dibuka."
3. "Kebutuhan air pendingin naik di iklim panas dan lembap (Li dkk.)."

Ketiganya mengarah ke tuntutan **keterbukaan data per fasilitas**, dan tuntutan ini juga diusung peneliti arus utama (Luccioni dkk. 2025).

---

## Rantai argumen: mana yang tahan, mana yang akan dipatahkan

| Rantai/klaim | Penilaian | Rumusan aman |
|---|---|---|
| Konsumsi listrik pusat data dunia berlipat dua pada 2030 | **Tahan** (IEA) | "IEA memperkirakan konsumsi listrik pusat data dunia berlipat dua, dari ±415 TWh (2024) menjadi ±945 TWh (2030)." |
| Pusat data penyebab dunia melewati 1,5°C | **Patah** (porsinya ±0,5%) | "Kecil hari ini, tumbuh paling cepat, di anggaran yang tinggal ±2 tahun emisi." |
| Sisa anggaran 1,5°C ±3 tahun emisi | **Tahan**, sebutkan titik awal 2026 dan peluang 50% | "Sejak awal 2026, sisa anggaran 130 Gt CO₂, sedikit lebih dari tiga tahun emisi dunia (Forster dkk. 2026)." |
| Dunia sudah melewati 1,5°C | **Patah** untuk ukuran Paris | "2024 tahun pertama di atas 1,5°C; rata-rata jangka panjang belum, tetapi peluang 75% rata-rata 2026–2030 melewatinya (WMO)." |
| Penguncian fosil: pembangkit baru hidup 30–40 tahun | **Tahan secara logika**, butuh sumber umur pembangkit dan data PLN Batam (riset lain) | Rujuk RUPTL/PLN Batam; IEA 2026 mencatat lonjakan pesanan turbin gas untuk pusat data |
| 1,5 vs 2°C → panen padi Asia Tenggara | **Tahan** (SR1.5 B.5.3, *high confidence*) | Kutip apa adanya, tanpa angka persen |
| Hama naik 10–25% per °C → panen padi Indonesia turun | **Patah** bila dipersonalisasi ke padi tropis | "Kehilangan panen akibat serangga diproyeksikan bertambah 10–25% per derajat secara global; terbesar di wilayah beriklim sedang." |
| Pemanasan → wereng di pantura | **Rapuh/dipatahkan** (literatur menunjuk insektisida dan La Niña; skripsi CLIMEX Subang berarah sebaliknya) | "Iklim makin ekstrem dan pengendalian hama makin mahal (IPCC); petani yang menanggung." |
| El Niño 2023 menurunkan produksi padi | **Tahan** sebagai guncangan (BPS −1,4% s.d. −2%; pejabat menyebut El Niño) | Jangan klaim tren; sebut pemulihan 2025 bila ditanya |
| Iklim menyusutkan waduk saat kebutuhan pusat data naik (efek gunting) | **Tahan sebagian**: penyusutan waduk teramati (riset lain), atribusi ke perubahan iklim untuk tahun tertentu belum ada; proyeksi Citarum tidak sepakat | "Kemarau ekstrem makin sering; izin harus dihitung terhadap air kemarau terburuk." Tambah sisi permintaan: WUE naik saat suhu bola basah naik (Li dkk.) |
| AI makan sebotol air per email | **Patah/menyesatkan** | Tidak dipakai; ganti dengan agregat lokal (l/detik) |
| Persaingan lahan kota/industri dengan pangan memperburuk risiko | **Tahan** (SYR B.2.3) | Kaitkan dengan konversi sawah untuk pusat data di Jabar, bila data lahan tersedia (riset lain) |

## Metode dari jurnal yang bisa diadopsi atau diadaptasi (untuk paper)
1. **Bagian dari anggaran karbon** (Forster dkk.): emisi kumulatif fasilitas sepanjang umur pembangkitnya ÷ sisa RCB. Hasilnya porsi yang diambil tiap izin. Ini analog langsung dengan kuota beban kumulatif per kawasan.
2. **Jejak air operasional** (Li dkk.): air = energi server × WUE lokasi (scope-1) + energi total × EWIF jaringan (scope-2). Bedakan *withdrawal* dan *consumption*. Untuk Batam, scope-2 berasal dari pembangkit gas. Angka EWIF Indonesia perlu dicari, karena 3,1 L/kWh adalah angka AS dan tidak boleh dipakai mentah.
3. **Kontrafaktual iklim** (Ortiz-Bobea dkk.): bandingkan dunia dengan dan tanpa pemanasan. Untuk paper, ini dasar argumen "kerugian yang sudah terjadi" pada petani, bukan sekadar proyeksi.
4. **Unit fungsional per 1.000 inferensi** (Luccioni dkk.): bila ingin membandingkan layanan AI, pakai unit dan batas sistem standar. Tuntut pelaporan per fasilitas dan per jenis tugas.
5. **Uji kemarau terburuk**: debit andalan tahun kering (metode Mock, seperti studi Duriangkang) sebagai dasar neraca air dalam KKPR atau izin penggunaan air. Ini sejalan dengan syarat izin di brief.

## Celah yang belum terjawab
- Teks penuh IEA *Energy and AI* (iea.org menolak akses). Angka 180/300/320 Mt hanya dari cuplikan halaman resmi. Definisi skenario untuk 500 Mt juga belum dicek.
- Forster dkk. 2026, Tabel 8: RCB 66%/83% dan RCB untuk 1,6–2,0°C (berupa gambar, belum terbaca).
- Teks BPS asli untuk 2023 (alasan El Niño) dan konfirmasi angka tetap 2022 (situs 403).
- Data resmi Kementan/Ditlin tentang luas serangan OPT/wereng 2010–2025 dan kaitannya dengan iklim. Makalah Balitbangtan tidak terjangkau.
- Proyeksi iklim BMKG tingkat provinsi untuk Jawa Barat dan Kepulauan Riau. Perlu permintaan data ke Direktorat Perubahan Iklim BMKG.
- Proyeksi inflow Jatiluhur berbasis CMIP6. Studi yang ada (CMIP5/HadCM3) tidak sepakat arahnya.
- Atribusi kekeringan atau penyusutan waduk 2023 dan 2026 terhadap perubahan iklim (studi atribusi kejadian) belum ditemukan.
- Faktor air pembangkit (EWIF) untuk sistem kelistrikan Batam dan Indonesia.
- Volume dan nomor CACM untuk Li dkk.; venue terbit studi BLOOM.
- Angka Deutsch dkk. untuk Asia Tenggara/padi tropis dari teks penuh dan suplemen, karena PDF penulis menolak akses.
- Angka JAMALI 2024 di laporan Ember tidak terbaca (glif PDF).
