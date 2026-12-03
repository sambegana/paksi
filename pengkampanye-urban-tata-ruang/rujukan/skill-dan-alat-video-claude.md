---
jenis: rujukan
diperbarui: 2026-11-29
isu: [isu-komunikasi-kampanye]
tag: [produksi, claude, remotion, blender, skill]
---

# Skill dan alat produksi video dengan Claude (per Nov 2026)

Terkait: [[isu-komunikasi-kampanye]] · [[peta-jalan-video-kampanye]] · [[video-rujukan-dunia-ngonten]]

## Paket Drive "Skill claude + Bonus" (dipelajari 29 Nov 2026)

Folder publik Google Drive berisi:

| Berkas | Isi | Catatan |
|---|---|---|
| `SKILL CLAUDE.zip` → `3d-story-shorts.zip` | Skill: fakta nyata jadi "film mini" 45–65 dtk, karakter 2D di dunia 3D, caption satu kata; Remotion 4.0.242 + three.js 0.169 | Utuh. Skrip `render.bat/.sh`, `prepare_voice.py` diperiksa: tidak berbahaya |
| `Panduan 3D Story Shorts.pdf` | Terjemahan cara pasang & render | Tabel halaman 1 rusak (kode Python mentah) |
| `final.mp4` | Contoh "The Skyscraper Fixed in Secret" (Citicorp 1978), 720×1280, 63 dtk | Menyisipkan ajakan "like and subscribe" di dtk 6–16 — bertentangan dengan riset gaya skill asalnya (20/20 video rujukan tanpa CTA) |
| `node-v26.13.1-x64.msi` | Installer Node.js | **Jangan dipasang dari sini**; unduh dari nodejs.org |
| `Bonus/SKILL.md` (`cartoon-audio-short`) | Varian 1080×1920, musik & SFX sintetis di 50% level suara, 10 ide, naskah ±3,7 kata/dtk | **Tidak lengkap**: butuh folder `kit/` yang tidak ada di Drive; mengkredit mromidev (MIT) |
| `Tonton dulu.mp4` | Tutorial pasang (44 dtk, bahasa Indonesia) | Tanpa pelajaran konten |
| `Bonus/gimli_glider_short.mp4` | Contoh 2D datar "Gimli Glider" (1983), 60 dtk | Struktur rapi: fakta ganjil → "But how could this happen?" dtk 17 → timbangan pon vs kg → julukan sebagai twist; fakta (69 orang, Kapten Pearson) cocok catatan sejarah |

## Asal-usul: mromidev/claude-animated-shorts

github.com/mromidev/claude-animated-shorts — MIT, ±5,4 ribu bintang, ±1,1 ribu fork, hanya 2 commit
(Nov 2026). Dipasang sebagai `cartoon-3d-short`. Turunan: pastoral/cartoon-3d-short (jalur
HyperFrames), wunexx, tozen123. `references/STYLE_BIBLE.md` merangkum 20 Shorts dari satu kanal
rujukan (tidak disebut namanya; video rujukan untuk studi pribadi, tidak boleh diunggah):

- 1080×1920, 30 fps, 31–78 dtk (median ±60); suara mulai frame 1–4; tanpa intro, logo, outro, CTA.
- Struktur di 20/20 video: hook paradoks (10–16 kata) → setting 1–2 baris → eskalasi 3–6 beat
  (orang lain mengejek) → satu "Wait…?" → pivot **"You see,"** (14/20) ke mekanisme dengan analogi
  sehari-hari → twist ironis, video berakhir di kata terakhir.
- Narator laki-laki tunggal 3,5–4,1 kata/dtk (median 3,7), jeda total <1 dtk; −14 LUFS, LRA ±2,4;
  musik & SFX 5–10 dB di bawah suara.
- Kamera diam ±80% bingkai dengan dorongan pelan, gerakan berupa ledakan ease-out; potongan
  keras 0–1 per video; transisi berupa gerakan kamera kontinu atau crossfade 6–8 bingkai.

**Untuk bahasa Indonesia** patokan 3,7 kata/dtk tidak berlaku: pakai 2,3–2,6 ([[laju-tutur-indonesia]]);
`prepare_voice.py --wpm 170` perlu diubah.

**Standar fakta skill** ("dua sumber independen") lebih longgar dari klaimnya: peta fakta contoh
Citicorp memakai Wikipedia + blog ringkasan (Indie Hackers, ringkasan Veritasium). Untuk kampanye,
standarnya [[angka-kunci]] berstatus terverifikasi.

## Lanskap alat

| Jalur | Alat | Kekuatan | Kelemahan / catatan |
|---|---|---|---|
| Kode → render | mromidev, skill resmi Remotion (`npx skills add remotion-dev/skills`) | Teks/angka di layar persis; murah; bisa diulang | **Lisensi Remotion**: gratis untuk perorangan & perusahaan ≤3 orang; selebihnya US$25/kursi/bulan (remotion.dev/docs/license/pricing). Akun independen = gratis; atas nama organisasi besar perlu lisensi |
| HTML → video | HyperFrames (HeyGen; Apache 2.0, tanpa biaya per render; `npx skills add heygen-com/hyperframes`; connector Claude butuh akun & kredit HeyGen) | Caption kinetik, adaptor three.js, motion graphic data | Tanggal rilis dari blog pihak ketiga |
| Blender + Claude | Blender MCP (ahujasid, kini "mcp-for-blender") atau Claude menulis skrip Python | 3D penuh — paling dekat estetika Dunia Ngonten | README: eksekusi kode bebas, socket tanpa autentikasi → `BLENDER_MCP_SAFE_MODE=1`, batasi localhost; rigging & animasi karakter tetap butuh keterampilan; Claude lemah di animasi kamera (laporan kreator) |
| Model generatif | Veo 3.1, Kling 3.0, Seedance 2.x (versi antar-sumber bertentangan) | Visual paling realistis | Teks & angka di layar sering kacau; fakta tidak terkendali — hanya untuk b-roll suasana |

Perkiraan waktu per video 60 dtk (perkiraan agen produksi, **belum diuji**; catat waktu nyata):
HP (CapCut, suara sendiri, 2D/kolase) 3–6 jam; PC ringan (Claude + HyperFrames/Remotion) 1–2 hari
setelah video ke-3 (video pertama 3–5 hari); PC 3D penuh (Blender) 3–7 hari untuk pemula, butuh GPU.
Suara AI: ElevenLabs Multilingual v2 mendukung bahasa Indonesia; harga ±US$6–22/bulan [cek ulang].

## Kursus Motion Format (dipelajari 29 Nov 2026, dari halaman jual)

motionformat.com/motion-course — Rp249 ribu sekali bayar, 22 video di LMS, skill Claude Code
`motion-format`, 50+ prompt, "Racik Prompt", plugin ElevenLabs. Butuh Claude Code berbayar dan akun
ElevenLabs. Tanpa refund.
- **Alur kerja:** brief 5 hal (apa, untuk siapa, durasi, format) → Claude menawarkan **3 konsep visual**,
  pengguna memilih 1 → naskah per adegan (satu adegan satu ide) → suara & efek suara (ElevenLabs)
  **sebelum** animasi → animasi & render MP4 → revisi lewat satu kalimat. Klaim: urutan yang salah
  membuat hasil meleset.
- **Katalog contoh:** 107 video YouTube di halaman, 76 dari kanal Motionformat. Kategori: sains,
  sejarah, Islami, cerita rakyat, anatomi, peta, astronomi, dan seri **"Dibongkar"**: "Kenapa AC Netes
  Air? Ternyata dari Udara Kamarmu", "Minyak Jelantah Dibuang ke Wastafel? Ini Akibatnya",
  "Kenapa Listrik Rumah Njeglek? MCB Dibongkar", "Air Bendungan Jadi Listrik, Caranya? PLTA Dibongkar",
  "Isi Rumah Dibongkar: Dari Atap sampai Pondasi", "Siram Kloset Tanpa Ditutup? Semburannya 1,5 m".
  Juga berita dijelaskan: "Penjara Rasa Vila? Kasus Lapas Premium Cibinong", "Kota termacet bukan
  Jakarta?". Seri bernomor: Seri Tubuh Manusia #1–9, Seri Dongeng Nusantara.
- **Gaya (dari sampul):** motion graphic sinematik gelap, potongan penampang (cutaway) mesin dan
  bangunan, kartu judul tipografis besar dengan "eyebrow" kecil ("EKSPERIMEN DAPUR · JANGAN DITIRU",
  "No. 02") yang sekaligus menjadi sampul; gaya dijaga konsisten oleh skill.
- **Penilaian:** format "Dibongkar" cocok sekali untuk pilar cara kerja Meowlawan (PSEL, data center,
  saluran kota, gambut dibongkar). Kelemahan: topik netral tanpa sisi kritis; tidak ada data tayangan di
  halaman (hanya karya sendiri); pipeline penuh AI + suara ElevenLabs berisiko terbaca sebagai konten AI
  bertemplat ([[kebijakan-platform-konten-sintetis]]). Video belum ditonton penuh (YouTube memblokir unduhan
  dari cloud); perlu diunggah pengguna.
- **Dikesampingkan (kata pengguna, 29 Nov):** "kureng, dia ga rame" — rujukan utama tetap Dunia Ngonten.
  Yang dipertahankan hanya gagasan format "Dibongkar" (penampang) untuk pilar cara kerja; contoh
  pilar itu diambil dari video yang terbukti ramai (rumah Belanda, tambak udang).

## Frameflux Studio (dipelajari 29 Nov 2026, dari halaman jual)

frameflux.id/studios-page — skill Claude Code, Rp149 ribu (promo; normal Rp249 ribu), sekali bayar; butuh langganan
Claude dan ElevenLabs; SFX disediakan. **Desainnya relevan untuk skill Meowlawan nanti:** "Kepala Studio Pak Raka"
mengoordinasi **delapan kru AI** yang masing-masing memegang satu tahap — Mbak Sasa (brief & gaya), Bang Dimas
(konsep), Kak Nala (naskah per adegan), Mas Ojan (voiceover), Kak Tari (animasi), Pak Gun (render), Rini (rapih &
revisi), kru teknis — dengan tiga alternatif konsep sebelum naskah. Untuk Meowlawan, tiap peran membaca aturan kerjanya
sendiri dari vault (mis. peran naskah membaca [[templat-naskah-satire-kampanye]] dan [[fabel-konsep-kita]], peran
pemeriksa membaca [[takaran-keberanian-satire]] dan [[uji-tetangga]]). Contoh video di kanal mereka (13 judul: kucing
muntah bulu, Perang Dunia I, kulkas isometrik, "Jebakan Pemecah Belah", dll.) bertopik netral; data tayangan tidak
ditampilkan.

## Apa yang bisa dikerjakan sesi Claude cloud

Bisa: riset & cek fakta, naskah, SHOTS, proyek Remotion, still pemeriksaan (20–40 dtk per bingkai),
transkripsi (faster-whisper) dan pembacaan bingkai video rujukan yang diunggah. Tidak bisa: mengunduh
dari YouTube (diblokir), mendengar audio langsung (perlu transkrip), render penuh secara efisien
(±6 dtk/bingkai di cloud — render di PC pengguna).
