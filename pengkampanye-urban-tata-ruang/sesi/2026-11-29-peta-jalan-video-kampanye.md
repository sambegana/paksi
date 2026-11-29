---
jenis: sesi
tanggal: 2026-11-29
sumber: https://claude.ai/code/session_01HPqUVJbyQDbnaDWEEffnYj
isu: [komunikasi, sampah, data-center, advokasi]
tag: [roadmap-belajar, video-pendek, satire, dunia-ngonten, skill-claude, multi-agen, transkrip]
---

# Peta jalan video pendek untuk isu keadilan ruang: dari skill Claude, satire Dunia Ngonten, dan enam riset

## Tujuan
Pengguna minta (1) mempelajari folder Google Drive "Skill claude + Bonus" (skill Claude untuk video
3D); (2) mengecek skill/model video 3D lain yang sedang ramai; (3) mempelajari kursus dan video
Dunia Ngonten ("menurutku salah satu best practice-nya"), termasuk transkrip; (4) riset multi-agen
soal teori, psikologi, neurosains, behavioural & social marketing, kampanye, data audiens Indonesia;
lalu (5) menjadikannya **peta jalan** di vault, "seperti diskusi kita soal data center, sampah, tata
ruang", bukan modul HTML dulu.

## Yang dikerjakan
- Paket Drive diunduh, diaudit (skrip tidak berbahaya; installer Node dari Drive jangan dipakai;
  skill bonus tidak lengkap) → [[skill-dan-alat-video-claude]].
- 3 video Drive ditonton penuh (Whisper + lembar bingkai). 4 video YouTube contoh di halaman kursus
  tidak bisa diunduh (YouTube memblokir server cloud); pengguna mengunggah 3 video → transkrip
  per kata + bedah → [[video-rujukan-dunia-ngonten]].
- 6 agen riset paralel (psikologi & neurosains; persuasi & satire; behavioural & social marketing;
  audiens Indonesia; hukum & etika; produksi). Hasil diringkas ke ±40 catatan konsep/regulasi baru.
- Isu baru `isu-komunikasi-kampanye` didaftarkan di `_alat/gabung.py` dan `_alat/hub.py`.
- Folder baru `rujukan/` dan catatan [[peta-jalan-video-kampanye]].

## Keputusan
- Akun **independen**, bukan kanal WALHI/Sampan; isu hangat untuk edukasi → perhatian → aksi
  gerakan sosial (kata pengguna).
- Konten dibedakan per tahap corong; sebagian boleh mengejar tayangan/pengikut (usul pengguna,
  disetujui dengan pagar). AIDA dimodifikasi menjadi Lihat → Paham → Yakin bisa → Bertindak → Bergabung.
- Silabus Sekolah Ngonten (0–8) dipakai sebagai tulang punggung jalur produksi; ditambah fondasi,
  etika/hukum, dan pengukuran.
- Transkrip video pihak ketiga dikutip lengkap dengan atribusi untuk kritik (UU Hak Cipta Ps. 44);
  materi kursus berbayar tidak masuk repo publik.

## Temuan & jalan buntu
- **Paket Drive** tampaknya berasal dari kursus Sekolah Ngonten; kedua skill turunan
  mromidev/claude-animated-shorts (MIT); skill utama tanpa kredit/lisensi. (diverifikasi)
- **Video contoh skill (`final.mp4`) menyisipkan "like and subscribe" di dtk 6–16** padahal riset gaya
  repo asalnya: 20/20 video rujukan tanpa CTA. (diverifikasi)
- **Laju tutur**: narasi Dunia Ngonten 2,37–2,50 kata/dtk ≈ ±5 suku kata/dtk ≈ setara 3,7 kata/dtk
  bahasa Inggris; patokan skill tidak berlaku untuk bahasa Indonesia. (diverifikasi, pengukuran sesi)
- **Video sawit menyamakan luas area terbakar (9,5 juta ha, MapBiomas 2000–2024) dengan luas kebun
  sawit** — contoh garis fakta–fiksi yang tergelincir. Saya sempat salah baca "lantai empat" dan
  "9,5 juta ha kebun sawit" dari bingkai; transkrip mengoreksi: "lantai 40", dan angka = area terbakar. (dikoreksi)
- **Draf "Server Haus" dari agen produksi memakai "32 juta L/hari, 10 data center"**; vault mencatat
  ±29 juta L/hari untuk 9 data center KEK Nongsa 2032 → draf dikoreksi. (dikoreksi)
- **Hukum (per laporan agen, PDF MK dibaca langsung untuk 105, 115, 170, 282)**: lembaga/korporasi/
  kelompok tidak bisa menjadi korban pencemaran (MK 105/2024); "kerusuhan" = fisik (MK 115/2024,
  MK 170/2026); KUHP 240–241 dibatalkan (MK 282/2025, 28 Agu 2026); Pasal 218–219 hanya atas aduan
  Presiden/Wapres (MK 275/2025, amar belum dibaca). (diverifikasi sebagian)
- **Remotion berbayar untuk organisasi >3 orang** (US$25/kursi/bulan); gratis untuk perorangan. (diverifikasi, halaman lisensi)
- Kuota pencarian dua agen (audiens, hukum) habis sebelum semua butir terverifikasi; daftar di
  peta jalan §10.

## Belum selesai / langkah berikutnya
- [ ] Pengguna memutuskan: akun anonim atau terbuka; ke mana orang diarahkan untuk Bertindak/Bergabung; nama & karakter.
- [ ] Unggah 3 video Dunia Ngonten lain (Blokir, Raja Kokop, Adik Serakah) untuk dibedah.
- [ ] Riset biaya politik & utang politik (isu pemilu) dan data gambut/karhutla yang aman dikutip.
- [ ] Mulai Fase A peta jalan; versi HTML peta jalan bila diminta.
- [ ] Pilot pasangan: satire PSEL + "Cara kerja PSEL & kenapa solusi palsu".

## Terkait
- [[isu-komunikasi-kampanye]] · [[peta-jalan-video-kampanye]] · [[video-rujukan-dunia-ngonten]] · [[skill-dan-alat-video-claude]]
- Sebelumnya: [[2026-11-17-roadmap-belajar-data-center-fgd]] (sumber angka air Batam), [[2026-11-06-advokasi-kebijakan-hariadi-dan-sampah]] (bahasa konkret, siaran pers)
