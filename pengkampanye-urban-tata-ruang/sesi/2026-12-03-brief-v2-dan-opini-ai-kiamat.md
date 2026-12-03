---
jenis: sesi
tanggal: 2026-12-03
rentang: 2026-11-25 s.d. 2026-12-03
proyek: fgd-data-center
sumber: https://claude.ai/code/session_01HPqUVJyCMG22CmDwQrwUcX
isu: [data-center, advokasi, komunikasi, tata-ruang, iklim, air]
tag: [brief-v2, pusat-data, revisi-senior, perpres-pusat-data, dua-jalur, opini, ai-kiamat, multi-agen, persona, ekosida, rantai-beban, keadilan, bahasa-kritis, bahasa-indonesia]
---

# Brief v2 pusat data dan opini "Akankah AI Memunahkan Manusia?" (25 Nov–3 Des 2026)

Lanjutan sesi yang sama dengan [[2026-11-17-roadmap-belajar-data-center-fgd]] (log lama itu tidak diubah;
catatan ini mencakup kerja sesudah FGD 25 Nov 2026).

## Tujuan
Setelah FGD tata kelola pusat data, pengguna minta: (1) brief kebijakan diperbaiki karena "terbaca seperti
terjemahan" dan dijadikan pakem (skill) WALHI; (2) revisi brief dari senior ditinjau; (3) logika "beban ekologis"
dipertajam tanpa membuang istilah hukum; (4) opini pembuka berjudul pertanyaan retoris ala Jakarta Post
("Akankah AI Memunahkan Manusia?"), ditulis lewat alur persona berlapis ("rancang lagi workflow berlapis … riset
dulu beberapa kali tulis tesis antitesis pertanyakan tulisannya paragraf per paragraf … kalau bisa 10x pun ga
masalah"); (5) pengetahuan menulisnya masuk vault.

## Yang dikerjakan
- **Skill brief WALHI** di `.claude/skills/brief-kebijakan-walhi/` (SKILL.md + `references/` struktur, gaya-bahasa,
  bahasa-indonesia, aturan-bukti, daftar-periksa) → [[pakem-brief-kebijakan-walhi]], [[bahasa-indonesia-alami]].
- Modul belajar brief P1–P7 dan riset regulasi R0–R4 (HTML) di `fgd-data-center/modul-brief/`; riset dasar di
  `fgd-data-center/riset/modul-brief/` (efektivitas, Tempo, bahasa Indonesia, proses perpres, policy paper,
  **leksikon bahasa kritis**) → [[leksikon-bahasa-kritis-walhi]].
- **Brief v2 pusat data selesai**: empat halaman isi + halaman metode dan rujukan, PDF dan DOCX
  (`fgd-data-center/brief-desain/Policy-Brief-WALHI-Pusat-Data-v2.{pdf,docx}`, sumber `brief_v2.md`, 2 Des 2026),
  judul "Izin Pusat Data Jangan Melampaui Daya Dukung Lingkungan" → [[pesan-utama-brief-v2-pusat-data]].
- **Revisi senior ditinjau**: 9 perbaikan dan 5 pertanyaan strategis (rinci di bawah).
- **Lini waktu rancangan Perpres pusat data** disusun → [[rancangan-perpres-pusat-data]].
- **Strategi dua jalur** dirumuskan → [[strategi-dua-jalur-kebijakan-pusat-data]].
- **Opini putaran 1** (alur `opini-ai-beban-ekologis`, 42 agen, ±7,4 juta token, ±2,7 jam): 4 riset, 2 produser,
  1 penulis, 5 putaran review (29 review), 5 revisi, 1 pemeriksa akhir. Naskah 999 kata, 39 klaim berlabel, layak
  secara fakta; **ditolak pengguna karena kaku**. Berkas: `fgd-data-center/riset/opini-ai-kiamat/putaran-1/`
  (opini-final, laporan-final, changelog, arahan publik/elite) → [[metode-alur-persona-penulisan]],
  [[review-beramai-ramai-mematikan-suara]].
- **Opini putaran 2** (alur `opini-bernyawa-ai-kiamat`, suara sastrawi) **sedang berjalan**: riset R5–R10 (film,
  keruntuhan peradaban, jejak AI, kerajinan esai, berita terbaru, mitos Nusantara) + R11 ekosida; dua sutradara,
  antitesis, interogasi per paragraf, review ≤10 putaran dengan kurator → [[suara-opini-yang-hidup]].
- Draf skill bahasa kritis di tab Claude Docs "Skill Bahasa Kritis (draf)" (dok "Air Warga Dulu"), nama kerja
  `bahasa-keadilan-ekologis`.
- Tiga buku WALHI diunggah pengguna dan **sedang dibedah** (sesi/agen lain; hasil di `rujukan-walhi/`):
  *Bencana Ekologis: Mereduksi Risiko, Memulihkan Indonesia* (2025, ed. Parid Ridwanuddin); *Ecocide: Memutus
  Impunitas Korporasi* (Mei 2019); riset persepsi *Kejahatan Ekosida dan Korporasi* (2020).

## Keputusan
- Pesan utama Brief v2: "Undang-undang sudah mewajibkan pemanfaatan sumber daya alam berdasarkan daya dukung dan
  daya tampung lingkungan hidup. Tunda izin pusat data baru sampai kewajiban itu dijalankan: beban kumulatifnya
  dihitung sebelum izin terbit." → [[pesan-utama-brief-v2-pusat-data]]
- "Beban" = bingkai, "daya dukung dan daya tampung" = ukuran hukum, selalu berpasangan; energi dan emisi masuk daya
  tampung; tidak ada "daya dukung listrik" → [[daya-dukung-daya-tampung]]
- "Jalankan kewajiban yang ada sekarang, lalu kunci dalam aturan khusus"; brief agnostik terhadap proses perpres
  → [[strategi-dua-jalur-kebijakan-pusat-data]]
- Peta jalan: PPID → opini pembuka → policy paper → Brief v3 → [[peta-jalan-advokasi-pusat-data]]
- Review: koreksi fakta selalu diterima, saran gaya hanya bila lebih hidup, penjaga suara punya veto
  → [[review-beramai-ramai-mematikan-suara]]
- Ekosida: di opini "hati-hati" (bukan "hindari"), diarahkan ke **keserampangan negara**; di brief tetap dihindari
  → [[leksikon-bahasa-kritis-walhi]]

## Temuan & jalan buntu
**Revisi senior: yang dihormati** (keputusan strategis): regulasi khusus lintas kementerian dikoordinasikan Kemenko
Perekonomian; kuota beban kumulatif per kawasan; kawasan tertutup; larangan air PDAM dan air tanah untuk
pendinginan; FPIC; moratorium + evaluasi izin lama + sanksi pencabutan; Irlandia CRU (80% EBT tambahan); UE
pelaporan 500 kW.

**Revisi senior: 9 yang dibetulkan**: (1) Singapura **tidak** punya batas air 1,8 l/kWh (hanya target WUE 2,0 tak
mengikat; 1,8 itu Johor, *pers*); (2) New York "50 MW, satu tahun" belum terverifikasi (yang ada: moratorium negara
bagian pertama, Juli 2026, *pers*); (3) "lebih dari 200 pusat data" dan "belum masuk PROPER" tanpa sumber;
(4) "tanpa menambah PLTU" membiarkan gas → "tanpa menambah pembangkit fosil"; (5) "kapasitas sistem listrik" di
kajian daya dukung → daya tampung; (6) klaim sebab "dampaknya telah dirasakan langsung" bertentangan dengan Catatan
Metode; (7) "belum diatur dalam peraturan" → "belum ditemukan dalam peraturan tertulis"; (8) "izin lokasi" → KKPR;
(9) format judul ganda di Rekomendasi.

**5 pertanyaan strategis untuk senior** (ditandai, tidak diputuskan sepihak): cakupan "pusat data AI" (tak ada
definisi hukum; usul semua pusat data di atas ambang); larangan pulau kecil (Batam ±415 km² = pulau kecil menurut
UU 1/2014 → efektif menuntut pencabutan izin di Batam bila digabung evaluasi izin lama); FPIC universal dengan hak
tolak mengikat vs partisipasi bermakna + hak keberatan untuk warga non-adat; bentuk aturan, alat penundaan, tenggat;
bingkai "belum ada regulasi" vs "kewajiban diabaikan".

**Arahan pengguna terbaru (3 Des, saat putaran 2 berjalan)**:
- Ekosida dikaitkan ("walhi sendiri juga punya buku soal ekosida"), lalu dipertegas: "ekosidanya bisa dialihkan ke
  keserampangan pemerintah" — tata ruang, izin, jalur cepat, dan pola pikir mengejar pertumbuhan, bukan pusat data
  atau pengguna AI. (kata pengguna)
- **Rantai beban**, tidak berhenti di air: tambang mineral → smelter berpembangkit batu bara captive → listrik gas
  (Batam) dan batu bara (Jawa-Bali) → air → lahan dan lumpur; ditulis sebagai satu montase, satu tulang punggung
  ("negara mengizinkan tanpa menghitung"), bukan daftar belanja isu. Angka masih diriset (R12). (kata pengguna)
- **Keadilan yang hilang**: antargenerasi, distributif, prosedural (dan pengakuan) → [[keadilan-ekologis]].

**Koreksi yang harus menjalar ke produk lain**:
- **Atribusi lumpur 30 Nov ke PT Equator Gate System Batam (EGSB) lemah** (dikoreksi): dua dari tiga laporan ditulis
  wartawan yang sama; warga (Ulasan.co 1 Des) menyebut pemilik lahan lain; ada laporan September soal *cut and fill*
  tanpa izin oleh perusahaan lain di kampung yang sama. Rumusan aman: "dari bukit yang sedang dipotong di kawasan
  proyek pusat data AI". Ketidakjelasan pemegang izin itu sendiri temuan.
- **DiNapoli dkk. 2021** (*Nature Communications*), bukan 2020 (dikoreksi).
- **Rapa Nui jangan dipakai sebagai contoh ekosida** (dikoreksi): bukti 2021–2024 membalik cerita "menghabisi pulau
  sendiri"; bencana demografis dari razia budak Peru dan cacar.
- Definisi ekosida panel 2021: "parah, dan meluas **atau** berjangka panjang"; WALHI mendorong ekosida masuk
  **UU Pengadilan HAM**, bukan KUHP; buku WALHI pertama 2005, bukan 2015 (terkonfirmasi dari katalog/teks;
  [[leksikon-bahasa-kritis-walhi]]).
- BDx Jatiluhur: pakai **384 l/detik** (*pers*, perkiraan Trend Asia), jangan "384–400" atau "≈200.000 orang".
- 3.600 MW tambahan PLN Batam jangan dipasangkan dengan "88% gas" (sumber yang sama memuat PLTS ±2.546 MWp).
- Kutipan ibu Bakau Serip "Uang yang harusnya beli beras dibelikan air" bersumber **Mongabay 10 Okt 2026**
  (bukan Kompas); Mongabay menulis "Sambau", nama kavling Bakau Serip dari media lain.

**Jalan buntu akses**: walhi.or.id (403/Cloudflare) sehingga dokumen nasional WALHI dan buku ekosida tidak terbaca
otomatis; tempo.co, ipcc.ch, pedoman opini Jakarta Post juga 403. Sesuai aturan, tidak dicari jalan memutar.

**Pelajaran metode**: lima putaran review membuat naskah benar tetapi mati; penyebabnya tidak ada penjaga suara dan
batas 1.000 kata memotong bagian deskriptif lebih dulu ([[metode-alur-persona-penulisan]]).

## Belum selesai / langkah berikutnya
- [ ] Opini putaran 2 (suara sastrawi) selesai dan diperiksa pengguna; lalu syarat terbit: nama & bio penulis (D1),
  persetujuan senior, syarat etis kepada warga Sambau dan Teluk Mata Ikan (D3).
- [ ] Versi The Jakarta Post: ditulis ulang (±700–850 kata, belum terverifikasi), bukan diterjemahkan; sudut pembeda
  dari editorial JP Okt 2026 (daya tampung atmosfer, kewajiban hukum yang ada, siapa menanggung).
- [ ] **Permohonan PPID** (BP Batam, Komdigi, PU, KLH): data air per pusat data, neraca air, amdal kawasan KEK Nongsa,
  draf rancangan perpres.
- [ ] **Policy paper** mendalam.
- [ ] **Brief v3** dari revisi senior + koreksi di atas; menunggu jawaban senior atas 5 pertanyaan strategis.
- [ ] **Finalisasi skill bahasa kritis** (`bahasa-keadilan-ekologis`) dan pemisahan skill `bahasa-indonesia-alami`
  dari skill brief; pengguna diminta mengunggah empat dokumen nasional WALHI yang belum terbaca.
- [ ] Bedah tiga buku WALHI (Bencana Ekologis 2025, Ecocide 2019, Persepsi Ekosida 2020) selesai; isinya belum boleh
  dikutip sebelum itu.
- [ ] Cek hasil Sidang Majelis Negara Pihak ICC ke-25 (s.d. 7 Des 2026) soal usulan ekosida Vanuatu.

## Terkait
[[isu-data-center]] · [[isu-komunikasi-kampanye]] · [[isu-advokasi-kebijakan]] · [[policy-brief]] · [[daya-dukung-daya-tampung]] ·
[[keadilan-ekologis]] · [[humor-dan-persuasi]] · [[ancaman-dan-efikasi]] · [[garis-fakta-fiksi]] · [[bp-batam]] ·
[[kek-nongsa]] · [[jatiluhur-purwakarta]] · [[kementerian-komdigi]] · [[uu-pplh]] · [[kuhp-2023]]
