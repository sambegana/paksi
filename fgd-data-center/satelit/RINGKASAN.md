# Ringkasan analisis citra satelit terbuka: waduk & lokasi pusat data (Batam, Jatiluhur)

Tanggal analisis: 27 November 2026. Data citra: Copernicus Sentinel-2 L2A (koleksi `sentinel-2-l2a`, Element84 Earth Search STAC, COG, dibaca per jendela/*window* lewat HTTPS, bukan unduh scene penuh). Tutupan pohon: Hansen/UMD Global Forest Change v1.12 (2000–2024), ubin `10N_100E`, dibaca per jendela. Semua angka di bawah berasal dari file CSV/JSON di folder ini. Tidak ada angka yang dikarang. Bagian yang gagal atau ambigu disebutkan apa adanya.

## 1. Koordinat dan kotak yang dipakai

Poligon waduk diambil dari OpenStreetMap lewat Nominatim (`data/osm/lookup.geojson`). Overpass API (kumi.systems dan overpass-api.de) gagal karena *timeout* atau *connection reset*, jadi poligon dan geometri jalan diambil dari Nominatim.

| Objek | Sumber | Titik pusat (lat, lon) | Kotak/area analisis |
|---|---|---|---|
| Waduk Duriangkang (Sei Beduk, Batam) | OSM relation 1640666, luas poligon 2.162 ha | 1,0617 LU; 104,0779 BT | Poligon + buffer 300 m (4.126 ha). Kotak baca 1,0235–1,0998 LU; 104,027–104,117 BT |
| Waduk Nongsa (Nongsa, Batam) | OSM way 314064449, luas poligon 22,6 ha | 1,1681 LU; 104,0989 BT | Poligon + buffer 250 m (151 ha). Buffer dibuat besar karena bentuk tepi waduk berubah pada 2025. Kotak baca 1,1574–1,1787 LU; 104,0904–104,1156 BT |
| Waduk Jatiluhur (Purwakarta) | OSM relation 6495627, luas poligon 7.131 ha | 6,5843 LS; 107,3011 BT (bendungan: OSM way 450204505, 6,5228 LS; 107,3884 BT) | Poligon + buffer 300 m (10.975 ha). Kotak baca 6,6824–6,4861 LS; 107,2726–107,4185 BT |
| Nongsa Digital Park | OSM way 1180363171 (1,1842–1,1880 LU; 104,0969–104,1030 BT; hanya sebagian kampus) | 1,1861 LU; 104,1015 BT | Kotak 1,172–1,196 LU; 104,088–104,112 BT (724 ha) |
| Kawasan Industri Kabil | OSM way 1471507717 "Kabil Integrated Industrial Estate" | 1,1098 LU; 104,1376 BT | Kotak = batas poligon OSM, 1,0942–1,1250 LU; 104,1267–104,1555 BT (1.115 ha). **Persil kampus DayOne tidak diketahui. Yang dianalisis adalah seluruh kotak kawasan.** |
| Lokasi BDx "AI Campus 2", Jl. Ir. H. Juanda, Jatiluhur | Nominatim: ruas Jl. Ir. H. Juanda 6,5453–6,5273 LS; 107,4159–107,4244 BT | – | **Persil pasti tidak diketahui.** Yang dianalisis adalah kotak koridor jalan 6,552–6,520 LS; 107,405–107,435 BT (1.196 ha), sekitar 2,5–5 km di timur/tenggara bendungan |

## 2. Metode

**A. Luas permukaan air waduk (2019-01 s/d 2026-11)** (`scripts/a1_reservoir_scenes.py`, `scripts/a2_reservoir_area.py`)

1. Semua scene Sentinel-2 L2A yang memotong kotak dicari: Duriangkang/Nongsa 1.208 scene (ubin 48NUG dan 48NVG), Jatiluhur 596 scene (48MYT).
2. Penyaringan awan memakai SCL. Piksel kelas 0, 1, 3, 8, 9, dan 10 dianggap tidak valid. Fraksi piksel valid dihitung di dalam area analisis (poligon + buffer). Syarat: minimal 80% valid.
3. Tiap bulan dipilih satu scene. Di antara kandidat yang ≥80% valid, dipilih scene dengan median reflektansi biru (B02) terendah, yaitu yang paling sedikit kabutnya. Alasannya, SCL tidak menangkap kabut atau awan tipis.
4. Indeks air: NDWI = (B03−B08)/(B03+B08) dan MNDWI = (B03−B11)/(B03+B11). B11 (20 m) diresampel ke 10 m. Ambang yang dipakai: NDWI>0 (**utama**), NDWI>0,1, MNDWI>0, dan MNDWI>0,1. Luas = jumlah piksel × 100 m², lalu dikonversi ke hektar.
5. **Pengisian celah awan**: piksel tak valid pada scene terpilih dihitung sebagai air bila frekuensi kemunculan airnya ≥50% di semua scene terpilih. Luas mentah (tanpa pengisian) juga ada di CSV (`*_ha_raw`).
6. **Uji konsistensi "inti air permanen"**: piksel yang tergolong air pada ≥90% scene dianggap inti. Scene yang mendeteksi <80% inti ditandai, lalu diperiksa secara visual (`qa/`, `qa/qa_keputusan.csv`). Ada 10 scene yang dibuang dari statistik, misalnya awan atau kabut yang tidak tertandai SCL. Scene ini tetap tercantum di CSV dengan kolom `use=False`.
7. **Koreksi teknis penting**: di Earth Search, item dengan *processing baseline* ≥04.00 memuat `offset −0,1` di metadata, padahal DN-nya sudah dikoreksi (`earthsearch:boa_offset_applied=True`). Ini sudah dicek langsung: DN hijau di atas air sekitar 300–900. Karena itu offset **tidak** diterapkan lagi. Untuk sekitar 3% item, *flag*-nya bernilai False tetapi koreksinya tidak konsisten. Item ini dikeluarkan.
8. Musim kemarau yang dipakai adalah **asumsi**: Jatiluhur Juni–Oktober (pola kemarau Jawa Barat); Batam Juni–September. Batam beriklim ekuatorial dengan musim kemarau yang lemah. Karena itu perbandingan per bulan yang sama (2026 vs median 2019–2025) juga diberikan di `A_ringkasan_statistik.json`.

**B. Perubahan lokasi** (`scripts/b_site_change.py`)

- *Snapshot* warna asli (B04, B03, B02) dibuat dari scene 2026 terakhir yang ≥98% valid dan paling sedikit kabutnya, dipilih dari 4 scene jernih terakhir. Pembandingnya adalah scene 2019 yang jernih dan paling dekat hari-dalam-tahunnya, supaya bias musim berkurang.
- Kriteria perubahan **vegetasi → terbuka/terbangun**: NDVI awal ≥0,5, NDVI turun >0,3, dan pada 2026 bukan air (MNDWI ≤0). Angka **utama** memakai median NDVI per piksel dari semua scene 2019 vs 2026 yang ≥60% valid. Angka pasangan *snapshot* juga dilaporkan, tetapi lebih rentan terhadap musim, panen, dan kabut.

**C. Kehilangan tutupan pohon** (`scripts/c_hansen_loss.py`)

- Buffer 3 km di sekitar poligon OSM Waduk Duriangkang dan Waduk Nongsa. Buffer ini termasuk badan waduk, yang tutupan pohonnya 0.
- Kehilangan dihitung pada piksel dengan `treecover2000 ≥30%` dan `lossyear` 1–24 (2001–2024). Luas piksel dihitung secara geodesik.
- **Buffer 3 km ini hanya proksi untuk daerah tangkapan air atau hutan sekitar waduk. Batas resmi hutan lindung tidak dipakai.**

## 3. Angka kunci

### A. Luas permukaan air (NDWI>0, setelah pengisian celah; hanya scene yang lolos QA)

| Waduk | Bulan dengan citra valid | Min (bulan) | Maks (bulan) | Median 2019–2026 | Rata-rata kemarau 2026 vs median kemarau 2019–2025 |
|---|---|---|---|---|---|
| Duriangkang | 40 dari 95 (54 tanpa citra ≥80% valid; 1 dibuang QA) | 1.434 ha (2020-05) | 2.105 ha (2024-05) | 1.761 ha | 1.905 ha (Agu & Sep 2026 saja) = **97%** dari 1.957 ha. Sensitivitas: MNDWI>0 92%; NDWI>0,1 79% |
| Nongsa | 57 dari 95 (34 tanpa citra; 4 dibuang QA) | 10,3 ha (2026-08) | 21,0 ha (2020-10) | 18,9 ha | 13,2 ha (Jul & Agu 2026) = **71%** dari 18,5 ha. Sensitivitas: MNDWI>0 75%; NDWI>0,1 72% |
| Jatiluhur | 64 dari 95 (26 tanpa citra; 5 dibuang QA) | 4.679 ha (2022-01) | 7.165 ha (2025-06) | 6.248 ha | 5.788 ha (Jun–Okt 2026, 5 bulan) = **90%** dari 6.432 ha. Minimum 2026: 5.129 ha (Okt) = 80%. Sensitivitas: MNDWI>0 91%; NDWI>0,1 87% |

- **Duriangkang**: median tahunan 1.747 ha (2019), 1.546 (2020), 1.659 (2021), 1.698 (2022), 1.971 (2023), 2.102 (2024), 1.997 (2025), dan 1.909 ha (2026, 3 bulan). Luas 2026 masih di atas median 2019–2025 (1.753 ha), tetapi lebih rendah dari 2024–2025. Data 2026 sangat tipis: hanya Maret, Agustus, dan September yang punya citra valid. Pada Sep 2026, NDWI>0,1 dan MNDWI>0,1 turun tajam (1.004 dan 566 ha) sementara NDWI>0 tetap 1.901 ha. Secara visual airnya tampak sangat keruh atau pucat. Penurunan itu adalah efek warna air, **bukan** bukti bahwa permukaan menyusut.
- **Nongsa**: setiap bulan 2026 yang punya data berada di bawah median bulan yang sama pada 2019–2025, yaitu 60–97% (Jan 73%, Mar 83%, Apr 74%, Mei 67%, Agu 60%). Scene Sep dan Okt 2026 dibuang QA (7,7 dan 7,8 ha). Pada kedua scene itu interior waduk tampak terang dengan B11 sekitar 0,11–0,21, jadi bukan spektrum air terbuka biasa. Kemungkinannya dasar waduk yang terbuka atau berlumpur, air sangat keruh, atau kilau matahari. **Perlu cek lapangan.** Citra 2025 juga menunjukkan tepi waduk dibuka atau dibentuk ulang (muncul "lengan" baru dan lahan terbuka di sekelilingnya). Artinya bentuk waduk ikut berubah, bukan hanya muka airnya.
- **Jatiluhur**: pola musimannya jelas, dengan luas terendah pada Okt–Jan. Luas 2026 per bulan dibanding median bulan yang sama: Mei 91%, Jun 92%, Jul 92%, Agu 90%, Sep 95%, Okt 97%, Nov 86%. Rata-rata kemarau per tahun: 2019 6.056; 2020 6.425; 2021 5.340; 2022 6.195; 2023 6.463; 2024 6.400; 2025 6.805; 2026 5.788 ha. Kemarau 2026 lebih rendah dari median, tetapi masih di atas 2021. NDWI cenderung **meremehkan** luas Jatiluhur karena area keramba jaring apung (KJA) dan air hijau/eutrofik sering tidak terdeteksi sebagai air. Itu sebabnya angka MNDWI lebih tinggi.

### B. Perubahan lokasi (median NDVI 2019 vs 2026)

| Lokasi (kotak) | Scene median 2019/2026 | Vegetasi → terbuka/terbangun | Terbuka → vegetasi | Luas vegetasi (NDVI≥0,5) 2019 → 2026 | *Snapshot* (tanggal; ha turun) |
|---|---|---|---|---|---|
| Nongsa Digital Park (724 ha) | 27 / 21 | **94,5 ha** | 14,0 ha | 428 → 346 ha | 2019-06-05 vs 2026-05-24; 86,6 ha |
| Kawasan Industri Kabil (1.115 ha) | 57 / 54 | **45,7 ha** | 12,1 ha | 120 → 95 ha | 2019-08-19 vs 2026-10-01; 42,1 ha |
| Koridor Jl. Ir. H. Juanda, Jatiluhur (1.196 ha) | 36 / 39 | **21,2 ha** | 8,9 ha | 638 → 618 ha | 2019-08-18 vs 2026-08-28; 28,6 ha |

- Di NDP, pembukaan lahan terbesar terlihat pada blok besar di bagian timur laut kotak dan di koridor jalan selatan.
- Kabil sudah didominasi lahan industri atau terbuka sejak 2019 (rata-rata NDVI sekitar 0,12, dan kotaknya mencakup laut). Perubahan terutama terjadi di tepi barat laut.
- Di Jatiluhur, perubahan kecil dan tersebar (pabrik, jalan, jalur kereta). **Tidak ada pembukaan besar** yang terlihat di kotak ini sampai Agustus 2026.
- Uji awal dengan pasangan Maret 2019 vs September 2026 di Jatiluhur menghasilkan 513 ha "penurunan NDVI". Angka itu efek musim dan kabut, sehingga metode diganti ke median dan pencocokan musim.

### C. Kehilangan tutupan pohon (Hansen v1.12, tutupan 2000 ≥30%)

| Buffer 3 km | Luas buffer | Tutupan pohon 2000 | Total hilang 2001–2024 | Tahun puncak | 2019–2024 |
|---|---|---|---|---|---|
| Waduk Duriangkang | 14.440 ha | 6.758 ha | **3.063 ha** (45% dari tutupan 2000) | 2002 (629 ha), 2005 (451 ha), 2015 (240 ha) | 321 ha |
| Waduk Nongsa | 3.853 ha | 1.804 ha | **903 ha** (50%) | 2014 (145 ha), 2015 (124 ha), 2005 (111 ha) | 103 ha |

Rincian per tahun ada di `C_hansen_loss_tahunan.csv`. Kolom `loss_ha_any_cover` menghitung kehilangan tanpa ambang tutupan.

## 4. Keterbatasan

- **Luas permukaan ≠ volume atau cadangan air.** Untuk waduk bertepi curam, penurunan muka air yang besar hanya mengubah sedikit luas permukaan. Data tinggi muka air dari BP Batam, PJT II, atau BBWS diperlukan untuk menyimpulkan cadangan.
- **Celah awan.** Batam sangat berawan: Duriangkang hanya punya 40 bulan valid dari 95, dan kemarau 2026 hanya diwakili Agustus–September. Perbandingan 2026 untuk Duriangkang dan Nongsa bertumpu pada 2–3 bulan. SCL melewatkan sebagian kabut dan awan tipis. Uji inti air dan QA visual mengurangi masalah ini, tetapi tidak menghilangkannya.
- **Piksel 10 m** (B11 20 m). Waduk Nongsa kecil (sekitar 20 ha, atau sekitar 2.000 piksel), jadi galat di tepi relatif besar. Pengisian celah memakai frekuensi historis, sehingga bisa bias ke kondisi "normal".
- **Ambang tetap** (0 dan 0,1). Air keruh, eutrofik, area KJA, eceng gondok, dan kilau matahari memengaruhi hasil. Variasi antar-ambang dilaporkan sebagai sensitivitas.
- **Definisi Hansen.** "Tree cover loss" berarti hilangnya tutupan kanopi ≥5 m, termasuk panen kebun atau hutan tanaman dan kebakaran. Ini **bukan** deforestasi permanen dan bukan perubahan status kawasan. Metode Hansen berubah antar-versi, sehingga perbandingan antar-periode perlu hati-hati. Buffer 3 km **bukan** batas hutan lindung atau DAS resmi.
- **Lokasi persil pusat data** (DayOne di Kabil, BDx di Jatiluhur) tidak diketahui pasti. Yang dianalisis adalah kotak kawasan. Perubahan di kotak bisa berasal dari proyek lain.
- **Tidak ada atribusi sebab-akibat.** Analisis ini tidak menunjukkan bahwa pusat data mengambil air dari waduk-waduk ini atau menyebabkan perubahan luas air maupun hutan.
- Musim kemarau Batam (Jun–Sep) adalah asumsi analisis, bukan definisi resmi BMKG.

## 5. Klaim yang aman

1. "Citra Sentinel-2 menunjukkan sekitar 95 ha lahan bervegetasi di kotak Nongsa Digital Park (724 ha) berubah menjadi lahan terbuka atau terbangun antara 2019 dan 2026 (median NDVI, piksel 10 m)."
2. "Dalam radius 3 km dari Waduk Duriangkang, data Hansen GFC v1.12 mencatat sekitar 3.060 ha kehilangan tutupan pohon pada 2001–2024, atau sekitar 45% dari tutupan pohon tahun 2000. Di sekitar Waduk Nongsa angkanya sekitar 900 ha (sekitar 50%), dengan puncak pada 2014–2015."
3. "Luas permukaan air Waduk Jatiluhur yang terdeteksi satelit pada kemarau 2026 (Jun–Okt) rata-rata sekitar 90% dari median kemarau 2019–2025, lebih rendah dari median tetapi bukan yang terendah sejak 2019 (2021 lebih rendah)."
4. "Pada 2026, luas air Waduk Nongsa yang terdeteksi lebih kecil dari median bulan yang sama pada 2019–2025 di setiap bulan yang punya data (60–97%). Bentuk tepi waduk juga berubah sejak 2025. Penyebabnya belum diketahui dan perlu verifikasi."
5. "Pada citra yang tersedia untuk Agustus–September 2026, luas permukaan Waduk Duriangkang (sekitar 1.900 ha) tidak menunjukkan penyusutan luar biasa dibanding 2019–2025."

## 6. Klaim yang harus dihindari

1. "Pusat data menyebabkan waduk menyusut atau mengering." Tidak ada data pengambilan air, dan tidak ada atribusi sebab.
2. "Cadangan atau volume air Duriangkang/Jatiluhur turun X%." Yang diukur adalah luas permukaan, bukan volume.
3. "Hutan lindung seluas X ha dibabat untuk pusat data." Buffer 3 km bukan batas hutan lindung, Hansen tidak membedakan panen dan deforestasi, dan persil pusat data tidak dipetakan.
4. "Lahan BDx/DayOne seluas X ha sudah dibuka." Persilnya tidak diketahui. Angka 21 ha dan 46 ha berlaku untuk kotak kawasan, bukan persil proyek.
5. "Waduk Nongsa kering pada Sep–Okt 2026." Scene tersebut ambigu (kilau, air keruh, atau dasar terbuka) dan dibuang dari statistik.

## 7. Daftar file

- **Skrip** (`scripts/`): `common.py`, `a1_reservoir_scenes.py`, `a2_reservoir_area.py`, `b_site_change.py`, `c_hansen_loss.py`, `qa_scene.py`. Urutan jalan: `a1 <waduk>`, lalu `a2 duriangkang nongsa jatiluhur`, lalu `b_site_change.py`, lalu `c_hansen_loss.py`.
- **A**: `A_luas_air_{duriangkang,nongsa,jatiluhur}.csv`, `A_grafik_luas_air_*.png`, `A_peta_frekuensi_air_*.png` (QA area), dan `A_ringkasan_statistik.json`. JSON ini memuat semua statistik termasuk sensitivitas, perbandingan per bulan 2026, dan daftar bulan tanpa citra.
- **B**: `B_perubahan_situs.csv`, `B_ringkasan_situs.json`, `B_<lokasi>_perbandingan.png`, dan `B_<lokasi>_<tanggal>_truecolor.png` (6 *snapshot*).
- **C**: `C_hansen_loss_tahunan.csv`, `C_hansen_ringkasan.json`, `C_hansen_loss_batam.png`.
- **QA**: `qa/qa_keputusan.csv` dan gambar `qa/qa_*.png`. Data antara ada di `data/` (cache STAC, inventaris scene, masker air terkompresi, jendela Hansen; sekitar 26 MB).
