---
jenis: sesi
tanggal: 2026-12-02
sumber: https://claude.ai/code/session_01HPqUVNihKWNJxf7zGNgpTi
isu: [advokasi, iklim-kota, tata-ruang, data-center, sampah]
tag: [komunikasi, perhatian-publik, framing, bencana-sumatera, wikipedia-pageview]
---

# Apakah isu lingkungan kurang menarik? Data headline, survei, dan jejak perhatian riil

## Pertanyaan / tujuan
Pengguna membagikan Google Doc berisi artikel Kompas (analisis sentimen 339 headline Harian Kompas 2025)
dan bertanya apakah isu lingkungan "tidak semenarik itu", serta apakah perlu digabung dengan isu yang
lebih ramai (ekonomi, bencana). Lanjutan: bagaimana membuktikan ke mana perhatian *sungguhan* pergi
(waktu baca, share, aksi), bukan headline atau ucapan di survei.

## Yang dihasilkan
- Dua jawaban analitis (tanpa artefak).
- Data harian pageview Wikipedia bahasa Indonesia (21 artikel, 699 hari, Jan 2025–Nov 2026), ditarik dari
  Wikimedia Pageviews API, disimpan sebagai CSV di scratchpad sesi itu
  (`.../scratchpad/wiki/pageviews_harian_idwiki_2025-2026.csv`). **Tidak disimpan ke repo**; kemungkinan
  sudah hilang.
- Pengguna minta link sesi; diberi https://claude.ai/code/session_01HPqUVNihKWNJxf7zGNgpTi. `/catat-sesi`
  dipicu tetapi tidak dijalankan.

## Pokok pembelajaran
1. **Data headline Kompas tidak membuktikan lingkungan kurang menarik.** Ia mengukur pilihan redaksi halaman
   satu, bukan minat publik; porsi topik lingkungan tidak disebut (ekonomi 24,2%, politik 20,1%,
   internasional 16,2%, sisanya <10%); pengodean menenggelamkan lingkungan ke rubrik "bencana"/"ekonomi";
   metode pengodean sentimen tidak dijelaskan. [diverifikasi-di-sesi, teks artikel di Google Doc]
2. **Yang berguna dari Kompas:** saat lingkungan muncul, >50% bersentimen negatif dan >separuh bernada
   khawatir/marah. Marah mendorong partisipasi bila disertai keyakinan bisa menang → [[ancaman-dan-efikasi]],
   [[emosi-moral-dan-berbagi]].
3. **Bingkai "ekonomi" dikuasai lawan**: 38% responden Indonesia setuju pembatasan BBM fosil lebih merugikan
   ekonomi daripada perubahan iklim (global 27%) (Ipsos 2025). Pakai **ekonomi rumah tangga dan siapa yang
   membayar**, bukan PDB → [[bingkai-ekonomi-rumah-tangga]], [[manfaat-terpusat-biaya-tersebar]].
4. **Bingkai "bencana" punya dua jebakan**: naturalisasi ("bencana alam" menghapus pelaku → [[bencana-ekologis]])
   dan respons infrastruktur ([[maladaptasi]]). Bahan dan tuntutan harus siap **sebelum** bencana berikutnya.
5. **Siklus perhatian isu** ([[siklus-perhatian-isu]], Downs 1972): banjir Sumatera → izin 28 perusahaan dicabut
   dan KLH menggugat → perhatian surut → Mei 2026 PLTA [[batang-toru]] dipercepat ESDM.
6. **Pembingkaian ulang punya batas** ([[batas-pembingkaian-ulang]]): mengemas ulang isu iklim nyaris tidak
   menambah dukungan kebijakan (Bernauer & McGrath 2016); yang mengunci adalah pengorganisasian dan tuas
   institusional ([[uu-kip]], gugatan, RDTR).
7. **Lima lapis bukti perhatian** ([[lima-lapis-bukti-perhatian]]): pasokan → ucapan → mencari/membaca →
   membagikan → bertindak. *Share* bukan bukti dibaca (59% tautan dibagikan tanpa diklik, Gabielkov dkk. 2016).
8. **Pembeda perhatian adalah objek bernama, bukan topik** ([[objek-bernama-penarik-perhatian]]): puncak harian
   [[toba-pulp-lestari]] (35.959, 4 Des 2025) setara Pembunuhan Affan Kurniawan (36.742); artikel kategori
   (PHK, deforestasi, PLTSa, pusat data) sepi. Orang mencari **siapa yang bertanggung jawab**.
9. **Perhatian habis dalam hari; tuntutan menang bila dikunci di dalam jendela** ([[jendela-kebijakan]]):
   [[raja-ampat]] (4 dari 5 IUP dicabut 10 Jun 2025, saat perhatian tinggi) vs Sumatera (izin dicabut 7 minggu
   setelah puncak, lalu sebagian ditinjau ulang). Baru dua kasus → **hipotesis**.
10. **Orang cepat menolong korban, lambat untuk tuntutan struktural**: donasi Rp10,37 M dalam 24 jam vs petisi
    Tutup TPL 32.828 sejak 2021 → [[tangga-keterlibatan]].

## Keputusan & sikap
- Posisikan lingkungan sebagai **penyebab** di balik berita ekonomi dan bencana, bukan topik yang bersaing.
  Pola pesan: akibat yang sudah ramai (biaya hidup, banjir) → siapa yang memutuskan (izin, RDTR, PSN) →
  siapa yang membayar → satu tuntutan konkret yang bisa dimenangkan dalam 1–2 minggu.
- Saat bencana: kebutuhan korban dan kritik respons pemerintah dulu, baru penyebab (urutan etis).
- Contoh rumusan (sesi): *"Anggaran KLH dipotong 30%, tapi negara siap membeli listrik PSEL selama 30 tahun"*
  (cek dulu US$0,20/kWh di angka-kunci); *"Subsidi listrik Rp245,58 T, sementara data center ikut menyedot
  jaringan yang dibiayai APBN"*.
- Kaitkan isu urban ke objek bernama yang perhatiannya stabil: [[danantara]] (322 ribu pembaca, stabil) adalah
  pihak yang mengambil alih kontrak PSEL tanpa tender ulang.

## Koreksi penting
- Bappenas "Rp544 T" adalah **proyeksi potensi kerugian tanpa intervensi 2020–2024**, bukan kerugian yang sudah
  terjadi; sering salah kutip. [dikoreksi]
- Angka pemangkasan BMKG −50,35% dibantah Istana → jangan dipakai sebagai angka tunggal. [belum-diverifikasi]
- Kerugian banjir Sumatera beda antarsumber (CELIOS Rp68,6 T vs Bank Mandiri Rp32,6 T) → sebut sumber dan tanggal.
- Usulan awal "gabung dengan ekonomi" diperbaiki sesi sendiri setelah data pageview: kaitkan dengan **objek
  bernama yang sedang disorot**, bukan dengan topik ekonomi umum.

## Belum selesai / langkah berikutnya
- [ ] Simpan CSV pageview + skrip ke repo (berkas di scratchpad sesi lama, kemungkinan sudah hilang → tarik ulang).
- [ ] Jalankan Google Trends dari laptop (server cloud diblokir 429): entitas "Topik", Indonesia, 2025–2026,
      satu istilah jangkar sama di tiap batch (mis. Danantara), rincian per provinsi.
- [ ] Ukur kanal sendiri: save/share/retensi, lama baca, konversi petisi; uji A/B iklan Meta dua bingkai
      ("biaya rumah tangga" vs "siapa pelakunya") dengan metrik **biaya per tanda tangan**.
- [ ] Minta tabel lengkap porsi topik ke Tim Jurnalisme Data Kompas.
- [ ] Cek pemicu lonjakan TPL 3–4 Des 2025 dan status peninjauan ulang pencabutan izin Sumatera.
- [ ] Cek apakah data pengaduan Ombudsman/LAPOR! dan permohonan PPID terbuka per topik.

## Terkait
- [[isu-advokasi-kebijakan]] · [[isu-komunikasi-kampanye]] · [[isu-iklim-kota]] · [[isu-tata-ruang]] · [[isu-sampah]] · [[isu-data-center]]
- [[sumatera-pascabencana]] · [[kementerian-lh]] · [[metrik-empat-lapis]] · [[narasi-pengganti]]
