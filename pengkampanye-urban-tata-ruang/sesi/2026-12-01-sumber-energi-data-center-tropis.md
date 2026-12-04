---
jenis: sesi
tanggal: 2026-12-01
sumber: https://claude.ai/code/session_01HPqUVL79rZjynLjgaaHJ9E
isu: [data-center, iklim-kota, tata-ruang, air, advokasi]
tag: [energi, panas-bumi, nuklir, surya, baterai, uji-energi-hijau]
---

# Sumber listrik paling sedikit melukai untuk Indonesia di tengah lonjakan data center

## Pertanyaan / tujuan
Pengguna bertanya sumber energi apa yang "paling tepat dan stabil" untuk negara tropis seperti
Indonesia, terutama dengan maraknya data center. Setelah jawaban pertama, pengguna meminta
analisis mendalam per model (geotermal dan nuklir disebut "juga problematik"), peluang ke depan,
dalam HTML, dengan syarat "riil green, minim cost, banyak benefit".

## Yang dihasilkan
- Artefak **Uji Energi Hijau Riil**: https://claude.ai/artifact/P9QCe3Pke6dGuC7ca23crW (privat,
  1 Des 2026). Isi: tangga verdict, matriks dampak 13 baris × 7 kriteria (emisi, ruang hidup, air,
  ekstraksi, keselamatan, biaya/waktu, kendali), grafik emisi siklus hidup, 11 kartu model,
  hitungan 100 MW, tabel peluang 2026–2035, 8 tuntutan, tabel "jangan diklaim", ±33 sumber.
- Tidak ada berkas di repo; sesi tidak menjalankan `/catat-sesi`.
- Catatan: sebagian besar angka sesi ini diambil dari cuplikan hasil pencarian web dan ringkasan
  sekunder, bukan dari dokumen primer yang dibaca utuh.

## Pokok pembelajaran
1. **Kestabilan adalah sifat sistem, bukan sifat satu pembangkit.** Pertanyaan yang benar: kombinasi apa
   yang memasok listrik bersih 24 jam, dan siapa yang menanggung biayanya. Beban data center hampir
   datar 24 jam, jadi titik lemah klaim hijau adalah malam hari → [[additionality]].
2. **Tangga minim dampak** ([[tangga-energi-minim-dampak]]): (1) kurangi dan geser beban
   ([[fleksibilitas-beban]]); (2) PLTS di permukaan terbangun (atap, parkir, kawasan industri);
   (3) PLTS terapung di waduk lama, bersyarat; (4) baterai LFP, bukan nikel ([[baterai-lfp-bebas-nikel]]);
   (5) PLTA lama dan PLTA pompa sebagai penyeimbang; (6) angin di titik berangin; (7) panas bumi
   hanya di lapangan yang sudah beroperasi ([[panas-bumi-bersyarat]]). Ditolak: panas bumi wilayah
   baru tanpa [[fpic]], bendungan besar baru, gas baru khusus DC, nuklir, batu bara/[[pltu-captive]],
   bioenergi/co-firing, PLTSa.
3. **Karbon bukan pembeda di antara sumber "bersih"** ([[emisi-siklus-hidup]]): surya, angin, PLTA,
   panas bumi, nuklir 10–100× lebih rendah dari batu bara. Pembedanya ruang hidup, keselamatan,
   ekstraksi, biaya, dan kendali.
4. **Nuklir ditolak dengan argumen non-karbon** ([[nuklir-untuk-data-center]]): emisinya 5,1–6,4 g
   (terendah). Argumen yang tahan uji: paling cepat 2032 padahal gelombang DC 2026–2030; LCOE 2–4×
   surya; gempa; limbah tanpa tempat; kendali terpusat dan tertutup.
5. **Celah waktu adalah ancaman utama**: DC dibangun 2–3 tahun, panas bumi bertahun-tahun, PLTN ≥2032;
   celahnya diisi gas dan batu bara (termasuk captive) lalu terkunci. Dari vault: ±20 GW permintaan DC
   di luar RUPTL 69,5 GW → [[ruptl-2025-2034]], [[perpres-112-2022]].
6. **Listrik bersih bisa "dikapling" dari warga** ([[kapling-listrik-bersih]]): pilot PGE 5 MW dari PLTP
   Kamojang untuk DC dicatat berdampak pada pasokan PLN; DC berlabel hijau, jaringan warga makin fosil.
7. **Panas bumi = garis depan ekstraksi baru**: hyperscaler mencari listrik bersih 24 jam; di Indonesia
   jawabannya panas bumi, sehingga tekanan pindah ke gunung, hutan, wilayah adat ([[poco-leok]],
   [[sorik-marapi]], [[dieng]]). Per Des 2026 baru kajian/pembicaraan, belum kontrak → jendela masuk lebih dulu.
8. **Jejak ruang energi** ([[jejak-ruang-energi]]): DC 100 MW TI yang mau 24 jam dari surya butuh ±730 MWp
   (±700–1.000 ha di darat) dan ±1,4 GWh baterai dikuras tiap malam; atap gedungnya hanya ±1%. Ruang
   energinya puluhan kali gedungnya dan berada di tempat lain → [[zona-pengorbanan]], [[keadilan-spasial]].
9. **Kimia baterai adalah soal keadilan**: NMC menyeret nikel Halmahera–Sulawesi
   ([[kawasan-nikel-halmahera-sulawesi]]); LFP tanpa nikel/kobalt, paket stasioner ±US$70/kWh (BNEF 2025).
10. **Penghambat surya adalah kuota PLTS atap PLN, bukan sumber daya** ([[aturan-plts-atap]]).
11. **Benturan dengan sekutu**: menyebut "panas bumi jawaban untuk DC" berhadapan dengan [[jatam]] dan
    simpul [[walhi]] yang mendampingi warga penolak PLTP.

## Keputusan & sikap
- Rumusan aman untuk forum: *"Indonesia punya sumber bersih yang cukup. Masalahnya, data center ingin
  listrik bersih 24 jam dengan cepat dan murah, dan biayanya dipindahkan ke warga: ke kampung di sekitar
  PLTU kalau fosil, ke wilayah adat kalau panas bumi. Syaratnya harus additional, dicocokkan per jam,
  dan tidak mengambil ruang hidup orang lain."*
- Delapan tuntutan berurutan: (1) transparansi MWh per jam, PUE, WUE, sumber listrik; (2)
  [[moratorium-bersyarat]]: tidak ada sambungan baru tanpa rencana pasokan bersih additional, di jaringan
  sama, dicocokkan per jam (usulan sesi ≥70% → ≥90%, **bukan angka rujukan**); (3) surya di permukaan
  terbangun dulu; (4) LFP atau nikel yang bisa diaudit; (5) panas bumi hanya lapangan lama, wilayah baru
  wajib FPIC dengan hak menolak + pemantauan H₂S independen; (6) fleksibilitas beban sebagai syarat izin;
  (7) tutup pintu belakang fosil (hapus pengecualian captive Perpres 112/2022, tanpa PLTG khusus DC, PLTSa
  dan co-firing tidak dihitung EBT); (8) listrik bersih yang sudah ada tidak dikapling untuk DC.
- Izin diukur terhadap [[sisa-kapasitas]] jaringan setempat; proyek panas bumi untuk DC tunduk pada
  [[kajian-kumulatif]].
- Matriks dampak = **penilaian analitis sesi**, alat diskusi FGD, bukan angka studi.

## Koreksi penting
- "Nuklir emisinya tinggi" → **salah**; 5,1–6,4 gCO₂e/kWh (UNECE 2021 via ringkasan sekunder). [dikoreksi]
- "Data center bisa 100% surya dari atapnya" → atap ±1% untuk 100 MW (hitungan sesi). [dikoreksi]
- "Ada kontrak panas bumi untuk data center" → per Des 2026 baru kajian/pembicaraan (PGE, Star Energy,
  Cakrawala–Baker Hughes). [dikoreksi]
- "Baterai = nikel" → stasioner dan mobil listrik kini mayoritas LFP. [dikoreksi]
- LCOE Lazard = konteks AS; pembanding lokal tarif Cirata 5,8 sen US$/kWh. [dikoreksi]
- ⚠️ Inkonsistensi internal: jawaban akhir sesi bilang "kerja paksa polisilikon" dan "SMR NuScale batal
  2023" **jangan dipakai** (dari ingatan, tidak dicek), tetapi artefak masih memuat keduanya. Artefak perlu
  direvisi sebelum dibagikan.
- ⚠️ Sesi menyebut kontrak BDx–PLN 1,2 GW "belum ada di vault"; padahal [[pln]] di vault sudah memuat
  "BDx 1,2 GW (CGK4 788 MVA)". Statusnya tetap satu sumber (DCD).

## Belum selesai / langkah berikutnya
- [ ] Revisi artefak: hapus atau verifikasi klaim polisilikon Xinjiang dan NuScale–UAMPS 2023.
- [ ] Cek ke laporan asli UNECE 2021 sebelum angka emisi siklus hidup dikutip di rilis.
- [ ] Verifikasi faktor kapasitas surya tropis (sesi memakai 14,6% per MWp dari data Cirata; jawaban awal
      menyebut 15–18% dari ingatan).
- [ ] Verifikasi batas luas PLTS terapung di waduk, jadwal PLTA pompa Upper Cisokan, rincian kasus Sorik
      Marapi/Poco Leok/Dieng.
- [ ] Selaraskan basis hitungan MW (MW TI × PUE vs MW kontrak/fasilitas) dengan hitungan lain di vault.
- [ ] Bagikan artefak ke peserta FGD (masih privat).

## Terkait
- [[isu-data-center]] · [[isu-iklim-kota]] · [[isu-tata-ruang]] · [[isu-air]] · [[isu-advokasi-kebijakan]]
- [[additionality]] · [[pltu-captive]] · [[solusi-palsu]] · [[transisi-berkeadilan]] · [[pue]] · [[beban-rata-rata]]
