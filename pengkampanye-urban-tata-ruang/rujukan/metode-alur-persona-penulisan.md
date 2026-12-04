---
jenis: rujukan
diperbarui: 2026-12-03
isu: [isu-komunikasi-kampanye, isu-advokasi-kebijakan]
tag: [multi-agen, workflow, persona, review, pemeriksaan-fakta, metode]
---

# Metode alur persona multi-agen untuk menulis opini (putaran 1 dan 2, Des 2026)

Terkait: [[review-beramai-ramai-mematikan-suara]] · [[suara-opini-yang-hidup]] · [[pakem-brief-kebijakan-walhi]] · [[2026-12-03-brief-v2-dan-opini-ai-kiamat]]

Desain alur kerja Claude (Workflow tool) yang dipakai untuk opini "Akankah AI Memunahkan Manusia?". Skrip aslinya
ada di direktori proyek Claude sesi itu (`workflows/scripts/opini-ai-beban-ekologis-wf_….js` dan
`opini-bernyawa-ai-kiamat-wf_….js`; di luar repo, bisa hilang). Keluaran putaran 1 disalin ke
`fgd-data-center/riset/opini-ai-kiamat/` (konteks, arahan pengguna, riset R1–R4, `putaran-1/`).

## Prinsip bersama
- **Konteks bersama dibaca semua agen** (`konteks.md`): logika yang sudah disepakati, pakem, angka kunci, dan "jangan dibongkar tanpa alasan kuat".
- Verifikasi web ke sumber primer; **situs yang menolak akses tidak dicari jalan memutar**, klaimnya ditandai belum terverifikasi.
- Jangan mengarang angka, kutipan, judul jurnal, atau adegan film.
- Agen mengembalikan JSON terstruktur (skema riset, berkas, review) supaya orkestrator bisa menghitung skor dan masalah kritis.

## Putaran 1: `opini-ai-beban-ekologis` (2 Des 2026)
Riset paralel → produser → penulis → review bergilir → pemeriksa akhir.

| Tahap | Agen | Isi |
|---|---|---|
| Riset | 4 | R1 iklim-pangan, R2 energi-hitung, R3 ekopol-metode, R4 bencana-audiens |
| Arahan | 2 | produser publik (Kompas/Tempo/Mongabay, WhatsApp) dan produser elite (pejabat, DPR, investor, Jakarta Post): pembaca, tujuan pikir–rasa–lakukan, 3 judul, 3 pembuka, ketukan dengan anggaran kata |
| Tulis | 1 | penulis utama (pengkampanye WALHI), draf 1, 900–1.100 kata |
| Review | 29 | 5 putaran: 8, 8, 5, 4, 4 persona |
| Revisi | 5 | satu per putaran, dengan changelog diterima/ditolak + alasan |
| Final | 1 | pemeriksa akhir: naskah final + laporan klaim |

**Persona review**: ahli iklim & agrometeorologi · analis energi-kuantitatif (hitung ulang tiap angka) · peneliti
ekologi politik (leksikon kritis) · insinyur ML & pengguna AI berat · mahasiswi manajemen Bandung semester lima ·
Pak RT Bakau Serip (52 th, beli air tangki) · editor opini senior (pakem WALHI, Tempo) · pemeriksa fakta adversarial ·
produser publik (putaran 5).

**Skor**: P1 semua 7 (fakta 6,5), 0 layak · P2 7,5–8, 0 layak · P3 8–8,5, 2/5 layak · P4 8–8,5, 3/4 layak ·
P5 8,5, 4/4 layak. Naskah final 999 kata (batas keras 1.000), 25 paragraf.

**Biaya**: 42 agen, sekitar 7,4 juta token, sekitar 2,7 jam (kata pengguna/orkestrator).

**Hasil**: layak secara fakta (39 klaim, tidak ada yang belum terverifikasi di badan naskah), **ditolak pengguna
karena kaku** ([[review-beramai-ramai-mematikan-suara]]).

## Putaran 2: `opini-bernyawa-ai-kiamat` (3 Des 2026, selesai: 1.249 kata + versi panjang)
Riset berlapis → dua sutradara + pembela setan → produser ketua → esais → antitesis → sintesis → interogasi per
paragraf → review hingga 10 putaran dengan kurator → pemeriksa akhir.

| Tahap | Agen | Isi |
|---|---|---|
| Riset | 6 (+ tambahan) | R5 film & fiksi kiamat, R6 sains keruntuhan peradaban, R7 jejak AI terbaru, R8 kerajinan esai & sains emosi, R9 berita 29 Nov–3 Des, R10 mitos kiamat Nusantara; ditambah dari sesi utama saat berjalan: R11 ekosida & WALHI (selesai), R12 rantai beban & keadilan dan R13 bedah tiga buku WALHI (sedang dikerjakan per 3 Des) |
| Arahan | 4 | Sutradara A (setia struktur usulan pengguna), Sutradara B (struktur alternatif), pembela setan struktur, produser ketua → peta adegan final dengan kurva emosi (−5 s.d. +5), kelas panjang paragraf, teknik, klaim |
| Tulis | 1 | esais (kolumnis Tempo + Catatan Pinggir + reporter lapangan), 1.100–1.250 kata, keras 1.300 |
| Tesis–antitesis | 2 | penulis tandingan 500–700 kata dari tiga posisi (tekno-optimis/industri, pejabat BP Batam, sejarawan skeptis) + 10 serangan terurut; lalu sintesis |
| Interogasi | 4 + 1 | tiap interogator mengambil seperempat paragraf: fungsi? emosi tercapai? show/tell? bukti? kata mati/kalke? transisi? bila dibuang? + versi alternatif; lalu revisi |
| Review | ≤10 putaran | **kurator** tiap putaran memilih 5–7 persona dari kolam, boleh **menambah persona baru** dan **≤2 riset baru** (berkas `RX{r}-…`); review → revisi |
| Final | 1 | pemeriksa akhir membuka ulang ≥12 sumber, laporan dengan riwayat skor |

**Kolam persona putaran 2**: penjaga_suara (esais/sastrawan; **wajib tiap putaran, punya veto**) · pemeriksa_fakta
(**wajib**) · sutradara_emosi (kurva, EPPM) · editor_pakem · redaktur_kompas · ahli_iklim · analis_energi ·
peneliti_ekopol · insinyur_ml · sejarawan_arkeolog (Diamond & kritiknya) · kritikus_film · budayawan_agama ·
ahli_hukum_lingkungan · pembaca awam (mahasiswi_bandung, pak_rt_bakau_serip, ibu_petani_karawang,
genz_pengguna_ai; minimal satu per putaran) · juru_bicara_industri (pembaca bermusuhan) · produser_publik.

**Aturan revisi**: koreksi fakta selalu diterima; saran gaya hanya bila lebih hidup; dengarkan veto penjaga suara;
jangan potong bagian sastrawi kecuali salah fakta; jaga variasi paragraf dan kurva emosi.
**Aturan berhenti**: setelah putaran ≥6, bila dua putaran berturut-turut semua persona menyatakan layak, nol masalah
kritis, dan rata-rata skor ≥8,8.

## Skema pemeriksaan klaim
- Label per klaim: **terkonfirmasi** (sumber primer dibaca) · **pers** (media/sekunder) · **hitungan** (asumsi ditulis) · **belum terverifikasi** (tidak boleh masuk badan naskah). Tanda ✓ = dibuka ulang sendiri oleh pemeriksa akhir.
- Lampiran tidak terbit: tabel klaim (klaim, paragraf, status, sumber), peta emosi per paragraf, panjang kata per paragraf (`wc -w` di antara penanda `<!-- ISI MULAI -->`/`<!-- ISI SELESAI -->`), catatan keputusan.
- Changelog per putaran: tabel usulan (kode persona, diterima/ditolak, alasan), neraca kata, "yang dipertahankan karena disebut kuat", catatan untuk putaran berikut.
- Daftar **D** = keputusan manusia yang menahan atau tidak menahan terbit (D1 nama & bio penulis; D3 syarat etis: beri tahu RT bahwa kampungnya dikutip dan cek keadaan keran; D4 angka PJT II; D5 definisi 1.152 MW; dst.).

## Yang berhasil
- Pemeriksa fakta adversarial menangkap kesalahan nyata: "384–400 l/detik" (dua angka beda jenis) → 384 dengan pembanding PDAM Purwakarta; 3.600 MW PLN Batam ditempel ke "88% gas" padahal sumbernya juga memuat PLTS; atribusi kutipan warga "kepada Kompas" → Mongabay; kalimat amdal kawasan KEK Nongsa dijadikan bersyarat; tanggal Inpres 8/2018.
- Persona warga (Pak RT) memunculkan syarat etis D3 yang tidak terpikir analis.
- Changelog mencegah reviewer mengulang usulan yang sudah ditolak.
- Riset paralel dengan label status menghasilkan bank fakta yang bisa dipakai ulang untuk Brief v3 dan versi Jakarta Post.

## Yang gagal
- **Suara mati**: tanpa penjaga suara, setiap putaran menggeser naskah ke prosa aman; batas 1.000 kata memaksa pemotongan bagian deskriptif lebih dulu.
- Persona yang sama berulang (fakta & editor di semua putaran) memperkuat satu selera.
- Mahal untuk opini 1.000 kata: ±7,4 juta token.
- Sebagian sumber penting tak terbaca (walhi.or.id, tempo.co, ipcc.ch, pedoman Jakarta Post: 403); arahan "jangan cari jalan memutar" membuat beberapa klaim tetap *pers*.
- Arahan pengguna berubah saat alur berjalan (ekosida, rantai beban, buku WALHI): riset tambahan harus disuntik dari sesi utama lewat berkas `arahan-user.md`, bukan lewat skrip.

## Kapan dipakai
Untuk naskah publik yang harus tahan diperiksa ahli dan pihak yang dikritik. Untuk naskah pendek atau internal,
cukup satu penulis + satu pemeriksa fakta + satu penjaga suara.

## Sesudah putaran 2: satu agen, skill `opini-bernyawa` (4 Des 2026)
Urutan kerja kedua putaran diringkas menjadi skill `.claude/skills/opini-bernyawa/` yang dijalankan satu agen
dengan berganti topi. Uji iterasi 1–2 menambahkan dua hal:
- pemilihan bingkai bersama pengguna dan uji kursi tertuduh ([[bingkai-opini-dipilih-pengguna]]);
- peringatan KAKU otomatis.

Rincian: [[2026-12-04-skill-opini-bernyawa-uji-bingkai]].
