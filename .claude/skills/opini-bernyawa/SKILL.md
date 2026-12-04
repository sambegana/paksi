---
name: opini-bernyawa
description: Menulis, merevisi, atau menilai opini, kolom, esai, dan feature advokasi berbahasa Indonesia yang hidup (adegan, satire, emosi naik-turun) sekaligus tahan uji fakta dan hukum — metode yang disaring dari 12 draf dan 9 putaran review multi-persona opini WALHI "Akankah AI Memunahkan Manusia?". Satu agen menjalankan seluruh lapisnya sendiri: riset berlapis, dua peta adegan, tesis-antitesis, interogasi per paragraf, review bergilir dengan penjaga suara dan pemeriksa fakta, pemeriksaan akhir dengan tabel klaim. Gunakan skill ini setiap kali pengguna meminta opini, artikel opini, kolom, esai, tulisan untuk Kompas/Tempo/Mongabay/The Jakarta Post, feature, narasi kampanye panjang, versi panjang untuk bahan policy paper, atau mengeluh tulisan "kaku", "kayak robot", "ga ada nyawanya", "kurang show don't tell" — juga bila mereka hanya bilang "tulisin opininya", "bikin artikelnya", atau "perbaiki tulisan ini biar enak dibaca". Untuk policy brief pakai skill brief-kebijakan-walhi; skill ini untuk tulisan yang harus dibaca sampai habis oleh publik.
---

# Opini bernyawa

Opini yang benar tetapi mati tidak dibaca; opini yang hidup tetapi keliru menghancurkan kredibilitas lembaga. Skill ini
menyatukan keduanya. Ia lahir dari dua percobaan nyata (Desember 2026):

- **Putaran 1**: 42 agen, 5 putaran review, 39 klaim terverifikasi — lalu **ditolak pengguna**: "terlalu kaku, masih
  kayak robot yang nulis, ga ada nyawanya". Review beramai-ramai mengampelas suaranya sampai rata.
- **Putaran 2**: riset berlapis, dua sutradara, tesis-antitesis, interogasi per paragraf, 9 putaran review dengan
  penjaga suara yang punya veto. Skor naik 7,5 → 9,14; pengguna: "menarik ini hasilnya".

Pelajarannya: mutu datang dari **urutan kerja dan aturan revisi**, bukan dari jumlah agen. Urutan itu bisa dijalankan
satu agen dengan berganti topi secara disiplin. Setiap tahap di bawah menggantikan satu tahap workflow, dan
menyebut apa yang dulu ditangkap tahap itu supaya kamu tahu kenapa ia tidak boleh dilewati.

## Sebelum mulai

1. **Baca konteks yang sudah ada.** Di repo ini: `pengkampanye-urban-tata-ruang/00-indeks.md`, `benang-merah.md`
   (bagian "Sambungan yang JANGAN dipakai"), hub isu yang relevan, dan `keputusan/` yang menyangkut topik. Jangan
   bertanya ulang hal yang sudah tercatat. Bila menulis atas nama WALHI, cek `rujukan-walhi/`.
2. **Tetapkan mode** dari permintaan dan tenggat (tanyakan bila tidak jelas, atau pilih *standar*):

   | Mode | Kapan | Tahap |
   |---|---|---|
   | **cepat** | tenggat hari ini/besok, naskah ≤900 kata | 0+0b dalam satu pesan, 1 dari vault + buka primer hanya untuk klaim di badan, 2 satu peta, 3, 6 satu putaran gabungan (penjaga suara + pemeriksa fakta + uji kursi tertuduh), 7 ringkas. Lewati 4 dan 5. Sasaran waktu ±¼ mode standar |
   | **standar** (bawaan) | opini koran 900–1.300 kata | semua tahap; 6 satu putaran, putaran kedua hanya bila ada masalah kritis |
   | **mendalam** | isu baru, banyak angka/hukum, risiko tinggi, atau pengguna minta "secantik kemarin" | semua tahap; riset dan sebagian review boleh diserahkan ke subagen; 6 sampai dua putaran tenang berturut-turut (maks. 5) |

   Workflow multi-agen penuh hanya bila pengguna memintanya; metodenya di `references/proses-dan-persona.md`.
3. **Buat folder kerja** di scratchpad (`kerja-opini/<slug>/`) dan simpan setiap tahap sebagai berkas. Berkas kerja
   membuat kamu jujur: kritik tertulis lebih sulit diabaikan daripada kritik di kepala, dan pengguna bisa memeriksa
   jejaknya.

## Alur kerja

### 0. Brief satu layar → `00-brief.md`
Pembaca utama dan media (batas kata media, lihat `references/arsitektur.md`), **satu pesan** (≤25 kata), apa yang
harus pembaca *pikir, rasakan, lakukan*, tuntutan dan pihak yang dituntut, posisi lembaga yang mengikat, larangan yang
sudah tercatat di vault, dan arahan pengguna **kata demi kata** (kutip; jangan ringkas — kritik pengguna adalah
spesifikasi paling berharga).

**Bila merevisi draf orang lain**, tulis juga daftar **isi yang dijaga**: setiap rekomendasi, tuntutan, dan posisi di
draf asli, satu baris masing-masing. Tugasmu menghidupkan tulisan, bukan mengganti sikap penulisnya. Rekomendasi asli
tetap ada di naskah (boleh dipertajam, digabung, atau diurutkan ulang). Bila kamu yakin salah satunya lemah atau
bertentangan dengan bingkai, **jangan buang diam-diam**: pertahankan di naskah, lalu ajukan perubahannya sebagai usulan
di laporan dengan alasan (uji iterasi 2: rekomendasi anggaran pengadaan lahan diganti "tagih dulu" dan disebut
"mimpi" tanpa bertanya).

### 0b. Bingkai dipilih bersama pengguna → `00-bingkai.md`
Pilihan bingkai adalah keputusan kampanye, bukan keputusan penulis (uji iterasi 1: cerita dinilai hidup, tetapi
bingkainya "cenderung nyalahin masyarakat"). Tawarkan **2–3 opsi bingkai**, masing-masing dalam empat fungsi Entman
(masalah, sebab/pelaku, penilaian moral, jalan keluar), adegan pembuka yang cocok, dan risikonya: siapa yang bisa
terseret ke kursi tertuduh, dan apa jawaban lawan. Tulis tiap opsi dengan **argumen terkuatnya dulu**, baru risikonya: opsi pelengkap yang
sengaja dibuat lemah bukan pilihan. Tandai satu sebagai rekomendasi dengan alasan dari posisi lembaga di
vault. **Tunggu pilihan pengguna sebelum menulis peta**; dalam mode cepat, kirim opsi bersama brief dan lanjutkan dengan
rekomendasi bila pengguna tidak menjawab, lalu sebut bingkai yang dipakai di baris pertama laporan. Bila pengguna sudah
memberi arah bingkai, tulis ulang arahnya dalam empat fungsi dan konfirmasi singkat. Bila tidak ada pengguna yang bisa
ditanya (tugas otomatis), pakai rekomendasi dan tulis opsi lain di laporan. Cara dan contoh: `references/bingkai.md`.

### 1. Riset berlapis → `01-bank-klaim.md`
Riset dengan beberapa lensa, bukan satu pencarian: (a) kabar lokal terbaru dan dokumen resmi; (b) angka global dari
sumber primer; (c) bahan sastra — film, mitos, sejarah, tradisi lokal — yang akurat sampai ke adegan; (d) hukum dan
wewenang (siapa menerbitkan izin, pasal yang masih berlaku); (e) argumen lawan terkuat; (f) warga: kutipan bersumber,
nama, risiko. Setiap butir masuk bank klaim dengan **status** (terkonfirmasi / pers / hitungan / belum terverifikasi)
dan sumber. Aturan bukti dan jebakan yang paling sering terjadi ada di `references/bukti-dan-fakta.md` — baca sebelum
riset, karena di sanalah putaran 1–9 paling banyak kehilangan poin. Hemat: mulai dari vault dan bank klaim yang sudah
ada; buka sumber primer untuk klaim yang **masuk badan naskah**, bukan untuk semua yang ditemukan.

### 2. Dua peta adegan → `02-peta.md`
Tulis **dua** peta yang berbeda sungguhan: Peta A setia pada struktur yang diusulkan pengguna; Peta B berani
menyusun ulang (misalnya satu disusun dari kurva emosi, satu dari rantai argumen — dua peta yang mirip hanya
menghasilkan *groupthink*). Tiap peta: tabel ketukan (fungsi, adegan/benda, emosi −5…+5, kelas panjang paragraf, teknik, klaim
yang dipikul). Lalu jadilah **pembela setan**: serang keduanya (di mana pembaca berhenti? puncak di mana? efikasi
cukup?), dan gabungkan menjadi peta final. Peta final menetapkan ketukan, **tiga motif** metafora, posisi tiga puncak emosi
(±45–50 %, 60–65 %, 85–90 %), gema yang ditanam untuk penutup, dan janji efikasi di paragraf dua — bukan cetakan
kalimat per paragraf. Setelah draf jadi, pakai peta lagi sebagai alat cek. Kenapa dua: peta tunggal mewarisi
kebiasaan pertamamu; peta gabungan mengambil bagian terbaik dari yang kalah. Kurva emosi, EPPM, pembuka, dan penutup:
`references/arsitektur.md`.

**Pembuka harus membuktikan sesuatu**, bukan sekadar terlihat. Tanyakan: apa yang dibuktikan gambar ini, dan siapa
yang duduk di dalamnya? Pembuka yang menang di uji iterasi 1 ("ada hutan yang tumbuh di atas sampah") langsung
membuktikan bahwa kota *bisa* bila mau; pembuka yang dinilai kaku dimulai dengan pertanyaan lalu deret tiga angka.
Lede berita bertanggal ("Pada 7 Oktober lalu, Menteri…") bukan adegan: taruh pembaca di tempat dulu, tanggal menyusul.
Adegan episodik menggeser tanggung jawab ke orang yang ada di dalamnya, jadi pilih adegannya sesuai bingkai 0b.

### 3. Draf 1 → `03-draf-01.md`
Tulis sekali jalan mengikuti peta, dengan suara di `references/suara.md` (baca **sebelum** menulis, bukan sesudah).
Format berkas: judul, dek, baris penulis, `<!-- ISI MULAI -->` … `<!-- ISI SELESAI -->`, lalu `## Lampiran (tidak
diterbitkan)` memakai `assets/templat-lampiran.md`. Jalankan:

```bash
python3 .claude/skills/opini-bernyawa/scripts/periksa_naskah.py <berkas> --batas <N>
```

Skrip mengukur kata, sebaran paragraf, kalimat pukulan, anggaran angka, kata rawan, dan **penanda kaku** yang membuat
pengguna menilai naskah "lebih kaku" di uji iterasi 1: pembuka pertanyaan atau deret angka, lede bertanggal, label yang
mengumumkan isi ("Di sini ironinya", "Kabar baiknya", "Mari berhitung", "ada empat hal"), tuntutan berbentuk
"Pertama… Kedua…", nama peraturan lengkap bernomor di badan, dan paragraf >110 kata yang padat angka atau pasal
(terjemahkan pasal jadi akibat yang bisa dibayangkan; nomor dan rincian ke lampiran). Ia tidak bisa mendengar suara
atau membaca bingkai; pakai sebagai alarm, bukan hakim.

### 4. Tesis–antitesis → `04-antitesis.md`, lalu draf 2
Tulis opini tandingan terkuat (400–600 kata) dari dua–tiga posisi bermusuhan yang **nyata** untuk isu itu (misalnya
industri, pejabat yang disebut, akademisi skeptis), dengan fakta yang benar — bukan orang-orangan sawah. Daftar 10
serangan paling mematikan, terurut, dengan paragraf yang diserang. Revisi: jawab atau antisipasi serangan terkuat
**di dalam naskah**, tanpa mengorbankan adegan; mengakui yang benar dari lawan menambah kredibilitas.

### 5. Interogasi per paragraf → `05-interogasi.md`, lalu draf 3
Untuk **setiap** paragraf, isi tabel dengan daftar pertanyaan di `references/interogasi-dan-revisi.md` (fungsi, emosi,
tunjukkan/beri tahu, bukti, kata mati, transisi, "bila dibuang?") dan tulis satu versi alternatif bila ada yang lebih
hidup dan tetap benar. Tahap ini menangkap hal yang tak terlihat dari jauh: rujukan yang putus setelah paragraf
dipindah, kalimat slogan, metafora yang menumpuk. Tutup dengan **uji kursi tertuduh** (`references/bingkai.md` §4):
daftar setiap pelaku dan kursinya; warga kecil, konsumen, atau pembaca di kursi penyebab, eksplisit atau tersirat dari
gambar, judul, dan sapaan, adalah masalah kritis.

### 6. Review bergilir → `06-review-rNN.md`, revisi → draf berikutnya
Tiap putaran pilih 4–6 persona dari perpustakaan di `references/proses-dan-persona.md`. **Wajib**: penjaga suara,
pemeriksa fakta, dan warga yang paling mungkin terseret ke kursi tertuduh (rumah tangga, pemulung, penghuni kampung,
pengguna sumur kecil) yang membaca dengan pertanyaan "apakah saya disalahkan?". Tambah minimal satu pembaca awam yang relevan dan satu pembaca bermusuhan; ganti persona lain tiap
putaran agar sudut baru masuk. Untuk tiap persona: baca naskah **dari awal** dengan daftar periksa persona itu, tulis
skor 1–10, layak/belum, masalah kritis, dan usulan konkret (kalimat lama → kalimat baru, neraca kata). Bila bisa
memakai subagen, review mendalam boleh diserahkan supaya pembacanya tidak terikat pada niat penulis.

Lalu revisi dengan **aturan yang menyelamatkan suara** (sebab kegagalan putaran 1):
- koreksi fakta dan hukum **selalu** diterima;
- saran gaya **hanya** diterima bila membuat naskah lebih hidup;
- penjaga suara punya **veto** atas revisi yang membuat kaku;
- jangan menyelesaikan masalah dengan memotong bagian sastrawi kecuali salah fakta — perbaiki faktanya, pertahankan adegannya;
- setiap tambahan dibayar potongan yang disebut letaknya (neraca kata); **setelah setiap pemangkasan, cek atribusi**
  — memotong "kata X" memindahkan klaim ke mulut penulis (penyebab lonjakan masalah kritis 7 → 18 di putaran 4);
- simpan daftar **kalimat JANGAN-diubah** (veto suara + koreksi fakta) dan cek tiap draf dengan `--kunci`;
- catat di changelog: usulan, diterima/ditolak, alasan, ongkos kata.

**Berhenti** bila nol masalah kritis setelah satu putaran, atau bila putaran terakhir mengubah kurang dari ±10 kata.
Putaran 8–9 workflow hanya mengubah satu kata, dan di uji iterasi 1 putaran kedua mode standar hanya mengubah 2 kata:
putaran konfirmasi jarang sepadan dengan ongkosnya.

Sebelum tahap 7, lakukan **baca dingin** (tandai tersandung, curiga, terpikat, "terdengar kantor") dan **uji ingatan**:
tiga kalimat apa yang akan diingat pembaca awam sejam kemudian? Gambar yang menyiratkan sebab akan diingat, pagarnya
tidak — perbaiki gambarnya, jangan menambah kata pagar (`references/interogasi-dan-revisi.md` §5).

### 7. Pemeriksaan akhir → `naskah-final.md` + `laporan.md`
Buka ulang sumber primer klaim kunci (minimal semua angka di badan dan semua kutipan); frasa peka tanggal; garis
fakta–fiksi (uji potong WhatsApp); nama warga dan risiko; jalankan skrip sekali lagi. Lengkapi lampiran. Bahan yang
dipotong tidak dibuang: pindahkan ke `bahan-panjang.md` dengan sumber dan alasan dipotong — itu bahan versi panjang,
policy paper, atau versi media lain. Jaga lampiran kira-kira dua kali panjang badan; lampiran yang membengkak
(30.000 kata untuk 1.249 kata) tidak dibaca siapa pun. Bila pengguna meminta versi panjang, tulis sebagai tugas
tersendiri setelah naskah final (lihat `references/arsitektur.md` §7).

## Laporan ke pengguna

Kirim naskah (tanpa lampiran) sebagai berkas, lalu dalam pesan singkat: **bingkai yang dipakai** (satu baris, dan
opsi lain bila pengguna belum memilih); jumlah kata; riwayat skor bila ada; 2–4
kelemahan yang **masih** kamu lihat beserta usulan kalimatnya (jangan menyembunyikan kelemahan demi terlihat selesai);
klaim yang statusnya masih pers/belum terverifikasi; bila merevisi draf, rekomendasi asli yang kamu usulkan diubah; daftar cek H-1; dan keputusan yang harus diambil manusia (byline,
nama warga, persetujuan lembaga dan telaah hukum, hak jawab, surat informasi). Lihat
`references/etika-dan-h1.md`.

## Rujukan dalam skill ini

| Berkas | Baca saat |
|---|---|
| `references/bingkai.md` | tahap 0b dan 5–6: empat fungsi bingkai, jebakan adegan episodik, uji kursi tertuduh, bingkai per isu |
| `references/suara.md` | sebelum draf 1 dan setiap revisi gaya: teknik yang membuat hidup, tabel robot → hidup, pola mesin |
| `references/arsitektur.md` | tahap 0 dan 2: kurva emosi, EPPM, pembuka, penutup, panjang per media, versi panjang |
| `references/bukti-dan-fakta.md` | tahap 1, 6, 7: status klaim, jebakan fakta yang berulang, label berat (ekosida dsb.), satire dan hukum |
| `references/interogasi-dan-revisi.md` | tahap 4–6: pertanyaan per paragraf, neraca kata, cara memotong tanpa membunuh suara |
| `references/proses-dan-persona.md` | tahap 6: perpustakaan persona, rubrik skor, aturan berhenti, kapan memakai subagen/workflow |
| `references/kesalahan-berulang.md` | sebelum menyerahkan draf apa pun: daftar kesalahan yang muncul lagi dan lagi di 9 putaran |
| `references/contoh-beranotasi.md` | bila ragu seperti apa "hidup": potongan naskah final dengan catatan kenapa bekerja |
| `references/etika-dan-h1.md` | tahap 7 dan laporan: warga, hak jawab, cek H-1, keputusan manusia |
| `assets/templat-lampiran.md` | tahap 3: kerangka lampiran tabel klaim, peta emosi, catatan keputusan |

Pakem bahasa bersama dengan skill brief: `.claude/skills/brief-kebijakan-walhi/references/bahasa-indonesia.md` dan
`gaya-bahasa.md`; vault `konsep/bahasa-indonesia-alami.md`, `konsep/leksikon-bahasa-kritis-walhi.md`.

## Batas

Skill ini membantu menulis; penulis manusia tetap menyunting, menandatangani, dan bertanggung jawab atas setiap
kalimat, mengikuti kebijakan lembaga tentang penggunaan AI, dan memastikan telaah atasan serta hukum sebelum terbit.
Skill ini tidak untuk mengarang kutipan, adegan, atau angka, dan tidak untuk menyamarkan keterlibatan AI.
