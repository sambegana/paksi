---
jenis: sesi
tanggal: 2026-12-01
sumber: https://claude.ai/code/session_01HPqUVJanxtsD8MgXv3zeQP
isu: [sampah, iklim, advokasi]
tag: [lanjutan, wawancara-media, psel-tahap-2, jawaban-tertulis, epr, tps3r, bank-sampah, koreksi-klaim]
---

# Lanjutan: jawaban wawancara "PSEL tahap 2" — dari draf galak ke draf yang tahan cek fakta

Lanjutan dari [[2026-11-15-kampanye-sampah-zero-waste-psel]]. Log lama berhenti di modul khusus
sampah organik (16 Nov 2026, 08:16 UTC). Sesi baru dilanjutkan 1 Des 2026, 07:15–08:48 UTC, dan
seluruhnya berisi satu tugas: menyusun jawaban tertulis untuk wartawan. Modul 2 Hari 3 (pemulung
& rantai nilai daur ulang) **belum** dikerjakan.

## Pertanyaan / tujuan
Pengguna diwawancarai seusai konferensi pers Menko Pangan, Pemprov DKI, KLH, dan Danantara: PSEL
masuk **tahap 2** (Medan, Lampung, Serang, Kota & Kab. Bekasi, Bogor, Yogyakarta, Surabaya,
Semarang; target selesai akhir 2027); untuk Bantargebang disebut anggaran **Rp5–6 triliun**
[kata-pengguna, dari pertanyaan wartawan]. Dua pertanyaan: (1) apakah dana sebesar itu bisa lebih
efisien bila pemilahan rumah tangga diterapkan? (2) apakah pengelolaan hulu tetap perlu
diperhatikan? Pengguna minta jawaban mengikuti sudut pandang vault, lalu menulis ulang sendiri
berkali-kali dengan gaya "raw dan klasik", dan minta Claude mengisi data serta mengecek.

## Yang dihasilkan
- Halaman **Jawaban PSEL Tahap 2** (≥12 versi, stabilo perubahan, tombol salin) —
  https://claude.ai/artifact/HmbmFZy4irokz3832aUJkq (berkas hanya di scratchpad sesi; tidak ada commit).
- Bahan yang dibaca dari repo: vault di branch `claude/laughing-pasteur-zx0zy6`; catatan riset
  `research_notes/Kebijakan sampah hulu hilir Indonesia/` (`posisi_walhi.md`,
  `rilis_walhi_agustus_oktober_2026.md`, `putri_cempo_bali_dan_abu.md`, `tpa_gambut_karhutla.md`)
  dan `docs/Framework rilis WALHI - gaya …md` di `claude/riset-advokasi-sampah`; skill
  `menulis-indonesia` (gaya Tempo) di `claude/sweet-thompson-hpo3oo`.
- Pengguna juga menempelkan jawaban wawancaranya yang lain (media gaya hidup: kesadaran vs kondisi
  lingkungan, memilah, transportasi, greenwashing, prioritas tindakan; serta tanya-jawab plastik/saset)
  dan artikel Kompas "Sisa Makanan Warung" (16 Nov 2026) yang mengutipnya.

## Pokok pembelajaran
1. **Senjata utama = kata-kata pemerintah sendiri.** Menteri LH mengakui bila pemilahan berhasil,
   PSEL hanya kebagian 15–20% sampah, dan sudah meminta Danantara tak memakai volume hari ini sebagai
   dasar hitungan (Katadata, 16 Jul 2026) [diverifikasi-di-sesi lewat pemberitaan]. Disandingkan dengan
   syarat pasokan ≥1.000 t/hari di [[perpres-psel]] → kontradiksi: makin berhasil memilah, makin besar
   risiko pemda membayar. Opsi "perluas wilayah layanan, angkut truk dari jauh" (Katadata, 23 Jul 2026)
   justru memperjelas [[lock-in-psel]]: sampah kota lain didatangkan agar tungku tetap makan.
2. **Jebakan dalam pertanyaan.** "Bisa lebih efisien?" mengandaikan PSEL tetap dibangun; "pemilahan
   rumah tangga" menyempitkan hulu ke warga. Jawaban menggeser ke *arah anggaran* dan memperluas hulu ke
   produsen dan regulasi ([[hulu-hilir-sampah]], [[individualisasi-tanggung-jawab]]).
3. **Siapa menanggung**: hitungan WALHI (rilis 28 Sep 2026 "89 Triliun untuk 33 PSEL") — PSEL 36 MW,
   CF 80% → 252,29 juta kWh/th × selisih Rp1.800/kWh (beli ±Rp3.300 vs BPP ±Rp1.500) ≈ **Rp454 miliar/th**,
   ±Rp13,6 T/30 th. Aritmetika dicek; ini **batas atas** (dokumen WALHI lain memakai CF 18%). Jawaban
   cadangan: "Kalau beroperasi penuh, beban PLN besar; kalau rendah, proyek rugi dan tetap butuh subsidi."
4. **Logika "kenapa negara wajib membiayai" dibangun dari yang hidup vs yang mati**: bank sampah/TPS3R
   mati karena pengurus relawan dan hasil rongsok tak cukup menggaji (Yogyakarta 180 dari 565 bank
   sampah pernah tinggal papan nama; Medan, pengelola bank sampah induk nombok ±Rp20 juta/bulan);
   yang bertahan ada di perumahan menengah-atas, perkantoran, kawasan wisata (riset UI). Kesimpulan:
   hidup-matinya ditentukan **ada tidaknya yang membayar**, bukan kesadaran → bila diserahkan ke pasar,
   layanan hanya ada untuk yang mampu ([[ketimpangan-insentif-psel-tps3r]], [[privatisasi-layanan-dasar]],
   [[keadilan-spasial]]). Insentif = "bayaran untuk layanan yang mengurangi beban negara, bukan sedekah".
5. **"Insentif untuk apa", bukan "perlu insentif atau tidak"**: PSEL sudah disubsidi tiga lapis (lahan
   dari daerah, pasokan dijamin, listrik dibeli mahal 30 tahun). Kalimat kunci tetap: *"Negara menjamin
   pendapatan untuk membakar sampah, tapi membiarkan pengolahannya mati pelan-pelan."*
6. **Hulu = produsen dan regulasi, dibuka dengan sepakat** ("Kami sepakat, hulu harus jadi perhatian
   utama, terutama perusahaan dan regulasinya"), lalu bukti "negara memilih tidak menyentuh hulu"
   lewat *kecepatan yang timpang*: PSEL selesai dalam bulan; EPR wajib sejak UU 18/2008 Ps. 15, aturan
   teknis baru 2019 tanpa sanksi, 28 dari 842 produsen melapor, kewajiban penuh baru 2028, cukai plastik
   dibahas sejak 2016 tak berlaku, petrokimia pernah dapat tax holiday ([[tanggung-jawab-produsen-diperluas]],
   [[peta-jalan-pengurangan-sampah-produsen]], [[cukai-plastik]], [[insentif-petrokimia]]).
7. **Tuntut celah di janji, bukan yang sudah dijanjikan** ([[peta-janji-pemerintah]]): KLH sudah janji EPR
   wajib; yang dituntut = buka rancangan aturan EPR, iuran dan sanksi nyata, dan **pembakaran tidak dihitung
   sebagai pemenuhan kewajiban produsen** ([[kepatuhan-semu-epr]]).
8. **Siapa dihukum**: 343 TPA milik pemda disanksi, produsen tidak. Tungku butuh plastik sebagai bahan
   bakar → tungku membebaskan produsen ([[dilema-psel]], [[nilai-kalor-sampah]]). Penutup bisa dikutip:
   *"Pemda dan warga dihukum, produsen dibiarkan, tungku dijamin. Hulu dibiarkan, hilir dibakar."*
9. **Membiarkan angka tanpa sumber itu sah; klaim keliru tidak.** Pengguna sengaja memotong sumber agar
   wartawan mengecek sendiri. Garisnya: angka tanpa atribusi boleh, tetapi kalimat yang keliru akan
   tercatat sebagai pernyataan WALHI.
10. **Pakem menulis yang dipakai**: gaya Tempo (vonis di depan, kutipan pejabat sebagai senjata, satu angka
    per kalimat, penutup terkuat) + framework rilis senior WALHI (ironi, "siapa untung siapa menanggung",
    bantah penjelasan resmi, tuntutan menyebut alamat). Lihat [[siaran-pers-walhi]], [[bahasa-konkret-advokasi]].
    Kata lunak "seharusnya" diganti "kami mendesak"; jangan menuduh niat ("kontradiksi yang disengaja" →
    "dua kebijakan yang saling meniadakan").
11. **Tagline konsisten pengguna** di beberapa wawancara: *"bukan krisis kesadaran, tapi krisis layanan dan
    tanggung jawab"* — dipertahankan sebagai ciri khas.

## Keputusan & sikap
- Struktur jawaban akhir: kontradiksi (Menteri vs Perpres) → siapa menanggung (PLN/APBN, warga Putri
  Cempo, pemulung) → organik & nilai kalor → kenapa pengolahan organik mati → kenapa negara wajib
  membayar → insentif untuk apa → hulu (sepakat, lalu EPR) → berhenti menyalahkan warga (Palmerah,
  TPS3R, Kalbar) → siapa dihukum → tuntutan.
- Tuntutan selaras rilis WALHI 11 Agu & 28 Sep 2026: hentikan PSEL tahap 2, buka kontrak & kajian
  lingkungan tiap proyek, alihkan anggaran ke pengangkutan terpilah & pengolahan organik dengan biaya
  operasional dijamin, plus tuntutan EPR. Versi "hentikan sampai Perpres direvisi" dan usulan "bayar
  pengelola per ton yang dijauhkan dari TPA" **belum posisi resmi** → cek ke senior kampanye dulu.
- Angka Rp5–6 T Bantargebang **tidak diulang** (tak ditemukan di pemberitaan); cukup "triliunan".
- "Proyek puluhan tahun", bukan "kontrak 30 tahun pasokan" (30 tahun pasti hanya untuk PPA PLN).
- Pengalaman lapangan pengguna (program maggot di Tambakrejo/Semarang Utara: jalan selama ada insentif,
  mati saat biaya operasional habis) dipakai sebagai bukti personal [kata-pengguna] ([[tambakrejo-semarang]]).

## Koreksi penting
- **Kompas 16 Nov 2026 mengutip "sekitar 26% TPS3R tidak aktif"** → 26% itu angka **bank sampah**
  (SIPSN 2026); TPS3R tidak aktif ±32% (KLH) = "sekitar sepertiga". Disarankan kirim ralat ke wartawan.
- **"PLTSa Putri Cempo harus *mengambil* sampah dari Bali"** → kajian WALHI 2024 menulis PLTSa itu
  *menerima* sampah dari Bali, alasan menyeimbangkan komposisi masih **dugaan**; "harus" + "diduga" saling
  bertentangan.
- **"…karena di Bali pemilahannya lebih baik"** → tidak ada di kajian WALHI dan mudah dipatahkan: SIPSN
  2026 mencatat **Denpasar masih *open dumping*, pengelolaan ±11%**; kajian menyebut sampah Bali dikirim
  karena operator TPST Denpasar gagal mengolah.
- **Kalbar: "sisanya dibuang sembarangan termasuk ke sungai"** (menyiratkan ±21%) → dari ±21% sisa,
  **±16% dibuang sendiri ke TPS**; yang sembarangan/ke sungai hanya **±5%** (SKI 2023). Juga: data SKI soal
  *diangkut* (6,7%), bukan *dipilah*.
- **"Produsen kehilangan bahan baku daur ulang, jadi tak punya alasan berhenti memproduksi plastik
  virgin"** → yang kehilangan bahan baku adalah **industri daur ulang**, bukan produsen kemasan; "tak punya
  alasan" klaim mutlak. Versi aman: "Industri daur ulang juga kehilangan bahan bakunya, jadi plastik baru
  dari minyak bumi terus jadi pilihan."
- **"Banjir dan karhutla … terpantik pembakaran sampah"** → banjir tak terkait *membakar* sampah (baru
  sah bila lewat sampah dibuang ke sungai); kaitan karhutla yang terdokumentasi hanya kebakaran kecil
  ≤5 ha di Lamandau & Pekanbaru 2026 ([[gambut-lamandau-pekanbaru]]); dan garis karhutla WALHI menolak
  narasi menyalahkan warga, menunjuk konsesi korporasi. Versi aman: "…kebakaran lahan kecil di gambut …
  Itu bukan salah warga, tapi akibat layanan yang tidak pernah sampai."
- **"Ekonomi pemulung di Putri Cempo terganggu"** → tak ada bukti terverifikasi; diganti argumen umum
  (tungku butuh plastik & kertas yang dipungut pemulung).
- **"Berarti, satu PSEL … Rp454 miliar"** → "Hitungan WALHI…" (bukan turunan langsung tarif; asumsi CF 80%).
- **Rp5–6 T "Bantargebang"** → PSEL di Kec. Bantar Gebang adalah **PSEL Kota Bekasi** (Ciketing Udik,
  ±Rp3 T), berbeda dari TPST Bantargebang milik DKI; PSEL Jakarta (±8.000 t/hari) diperkirakan ±US$1 miliar.
- **Membuka bagian hulu dengan "meluruskan pertanyaan"** → terkesan menuduh wartawan; diganti pembuka sepakat.
- **Dicatat dari jawaban lama pengguna**: "perusahaan harus produksi plastik terus dong" terlalu melompat;
  "saset harus dilarang" → lebih tahan bantahan "dibatasi bertahap dengan tenggat + isi ulang harga setara".
- **Belum dikoreksi di sesi (temuan impor):** draf final pengguna (08:47) dan draf Claude masih menulis
  pemda **"didenda"** bila pasokan kurang. Vault sudah mencatat koreksi **"denda" → "kompensasi"**
  (Perpres 109/2025 Ps. 17(2)e, teks dibaca; lihat [[perpres-psel]]); sesi video justru memakai
  "kompensasi" ([[2026-11-29-peta-jalan-video-kampanye-lanjutan]]). Ganti sebelum terbit.
- **Belum dicek (temuan impor):** jawaban gaya hidup pengguna menyebut "di desa cuma sekitar 6% yang
  diangkut"; vault mencatat 6,7% untuk **Kalbar** (SKI 2023) dan 4,65% untuk **desa nasional**
  (Susenas 2017). Jangan dicampur.

## Belum selesai / langkah berikutnya
- [ ] Pengguna mengganti tiga kalimat wajib (Bali, Kalbar ±5%, industri daur ulang) + kalimat karhutla +
  "didenda" → "membayar kompensasi" sebelum mengirim. Sesi berakhir sebelum konfirmasi terkirim.
- [ ] Kirim ralat angka 26% (bank sampah, bukan TPS3R) ke wartawan Kompas.
- [ ] Cek ke senior kampanye: tuntutan "hentikan tahap 2 sampai Perpres direvisi" dan usulan "bayar per ton
  yang dijauhkan dari TPA".
- [ ] Verifikasi: kewajiban penuh EPR 2028 ke dokumen KLH terbaru; status rancangan aturan EPR (iuran,
  sanksi); BPP ±Rp1.500/kWh; tahun data Yogyakarta 180/565 (kemungkinan ±2019); durasi kewajiban pasokan
  daerah di teks Perpres; tax holiday petrokimia (baru satu contoh: Chandra Asri 2020 via Bisnis).
- [ ] Lanjut Modul 2 Hari 3 (pemulung & rantai nilai daur ulang) dan M3–M15 (tertunda sejak 16 Nov).

## Terkait
- [[isu-sampah]] · [[isu-advokasi-kebijakan]] · [[isu-iklim-kota]]
- [[perpres-psel]] · [[uu-pengelolaan-sampah]] · [[peta-jalan-pengurangan-sampah-produsen]] · [[cukai-plastik]] · [[insentif-petrokimia]] · [[pp-81-2012]]
- [[lock-in-psel]] · [[dilema-psel]] · [[ketimpangan-insentif-psel-tps3r]] · [[tanggung-jawab-produsen-diperluas]] · [[kepatuhan-semu-epr]] · [[peta-janji-pemerintah]] · [[hulu-hilir-sampah]] · [[individualisasi-tanggung-jawab]] · [[privatisasi-layanan-dasar]] · [[siaran-pers-walhi]]
- [[danantara]] · [[kementerian-lh]] · [[pln]] · [[walhi]] · [[bappenas]] · [[chandra-asri]] · [[pemulung]]
- [[bantargebang]] · [[solo-putri-cempo]] · [[denpasar-bali]] · [[kalimantan-barat]] · [[gambut-lamandau-pekanbaru]] · [[tambakrejo-semarang]] · [[yogyakarta]] · [[bekasi-cikarang-karawang]]
- Sebelumnya: [[2026-11-15-kampanye-sampah-zero-waste-psel]] · Terkait: [[2026-11-09-wawancara-kontan-sampah-plastik]], [[2026-11-06-repo-riset-sampah]], [[2026-11-06-advokasi-kebijakan-hariadi-dan-sampah]]
