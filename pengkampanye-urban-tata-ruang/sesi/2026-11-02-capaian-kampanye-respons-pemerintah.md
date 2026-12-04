---
jenis: sesi
tanggal: 2026-11-02
sumber: https://claude.ai/code/session_01HPqUVKxibPhWPthGzb6HcN
isu: [advokasi, komunikasi-kampanye, sampah, data-center, tata-ruang, iklim]
tag: [capaian-kampanye, respons-pemerintah, analisis-media, karhutla, pesisir, metode]
---

# Analisis media WALHI dan respons pemerintah: dari "WALHI jadi rujukan karhutla" ke laporan capaian kampanye Agu–Okt 2026

Sesi 2–6 Nov 2026. Cakupan baca: transkrip dibaca langsung dari 4 Nov 11.09 sampai akhir (6 Nov);
bagian 2–4 Nov pagi dibaca lewat ringkasan pemadatan konteks sesi itu sendiri (memuat semua pesan
pengguna verbatim) dan lewat berkas hasilnya di branch. Rincian berkas: [[2026-11-02-repo-capaian-kampanye-walhi]].

## Pertanyaan / tujuan
- Awal: menguji dua klaim untuk laporan divisi — (1) "WALHI menjadi rujukan isu lingkungan, khususnya
  karhutla" dan (2) "tingkat respons pemerintah atas narasi WALHI rata-rata …%" — lengkap dengan diagram.
- Lalu disederhanakan: capaian WALHI per enam isu kampanye (Pesisir & Laut; Hutan & Kebun; Tambang & Energi;
  Perkotaan & Tata Ruang; Iklim & Global; Ekosistem Esensial & Pangan): % direspons, % tindakan nyata.
- Akhirnya: mengisi bagian pemberitaan, respons pemerintah, dan gambar di **laporan divisi kampanye
  Juli–Oktober 2026** (dokumen tim jadi acuan), lalu membekukan metodenya jadi skill bulanan.

## Yang dihasilkan
- Halaman HTML + laporan Word studi rintisan karhutla (`docs/analisis-walhi-karhutla/`).
- Laporan per isu Jun–Nov (`capaian-walhi-per-isu-2026.docx`) — **digantikan** oleh versi Agu–Okt.
- Laporan capaian kampanye sendiri, 10 hlm (`laporan-capaian-kampanye-walhi-agu-okt-2026.docx`, sekunder).
- **Laporan divisi yang diperbarui** (`docs/capaian-walhi-2026/laporan-divisi/Laporan_Div_Kampanye_Juli-Oktober_diperbarui.docx`, 29 hlm): 4 gambar baru, paragraf pemberitaan/respons, daftar 9 tindakan nyata, balasan komentar tim.
- Skill `analisis-capaian-kampanye-walhi` (`.claude/skills/…` di branch + paket `docs/analisis-capaian-kampanye-walhi.skill`).
- Excel 51 berita Pesisir otomatis yang tidak ada di kliping tim PELA (usulan tambahan kliping).
- Semua di branch `origin/claude/confident-cray-pjz6jd` (tidak di-merge).

## Pokok pembelajaran
1. **Capaian = respons pemerintah, bukan jumlah berita.** Rantai yang dipakai: rilis (output) → pemberitaan
   (jangkauan) → respons pemerintah (outcome). Pengguna menegaskan: "titik beratnya tetap di respon (outcome),
   apa lagi kalau ada tindakan nyata… kami tim kampanye, bukan public engagement." [kata-pengguna]
   → [[rantai-rilis-pemberitaan-respons]], [[metrik-empat-lapis]].
2. **Angka tunggal "rata-rata respons" menyesatkan.** Hasil berkisar 21–79% tergantung definisi dan unit.
   Selalu tulis berdampingan: "79% direspons (skor ≥1), 24% berujung tindakan nyata (skor ≥3); n = 33 rilis".
   Selisih antar-ukuran (respons vs tindakan, ~29–55 poin) jauh lebih besar daripada selisih antar-unit hitung. [diverifikasi-di-sesi]
   → [[skala-respons-pemerintah-0-4]].
3. **Pola respons: pemerintah merespons yang searah agendanya, menolak yang struktural.** Semua 9 tindakan
   nyata Agu–Okt ada di penegakan hukum/perizinan karhutla (8) dan satu revisi zonasi daerah (Batu Beriga).
   Tuntutan struktural, pemulihan, dan layanan korban hampir tak direspons; tuntutan urban (PSEL, data center,
   open dumping, polusi) **semuanya direspons tetapi berhenti di janji/penolakan**. [diverifikasi-di-sesi]
   → [[respons-simbolik-vs-substantif]].
4. **Konvergensi ≠ pengaruh.** Hanya 3 dari 9 tindakan terkait langsung dengan WALHI (4 dari 5 izin yang dicabut
   Kemenhut ada di daftar WALHI; Kapolda Kalsel menyebut laporan WALHI Kalsel; DPRD Babel meneken tuntutan bersama
   WALHI-nelayan). Sisanya searah tetapi menyusul arahan Presiden 16 Sep. Kalimat aman: "tuntutan WALHI diikuti
   langkah pemerintah", bukan "dipenuhi karena WALHI". → [[konvergensi-kebijakan]], [[analisis-kontribusi]].
5. **Satu tindakan, banyak rilis.** Pencabutan izin dan penetapan tersangka jadi bukti di banyak rilis karhutla;
   hitung sekali (tabel tindakan unik). Bukti "generik" (penyegelan karhutla dipakai untuk rilis FOLU/ISPU) tidak
   dihitung sebagai tindakan isu itu. → [[tindakan-unik-dan-generik]].
6. **Respons sebelum rilis tidak dihitung.** Contoh urban: penghentian sementara BDx Jatiluhur oleh Pemprov Jabar
   dimulai 28 Sep, rilis moratorium data center 1 Okt → bukan capaian rilis itu (laporan versi awal sempat
   menghitungnya sebagai tindakan nyata Urban 17%). [dikoreksi] → [[jatiluhur-purwakarta]].
7. **Pemberitaan per rilis perlu 4 jalur cari:** kasus+"walhi", kasus saja, jejaring+kasus, nama pengkampanye
   (termasuk salah ketik, mis. ejaan media berbeda dari rekap tim). Isi berita dibaca karena WALHI sering hanya
   disebut di badan berita; situs berproteksi bot tidak ditembus. [diverifikasi-di-sesi]
8. **Aturan lokus pesisir.** Berita tambang, PSN, data center, BOPPJ di laut/pesisir/pulau kecil dihitung Pesisir
   (pulau besar dikecualikan). Tanpa aturan ini Pesisir tampak "16 judul" — dikomplain PJ Pesisir di komentar
   laporan ("ga masuk akal, beritanya banyak"). [kata-pengguna] → [[aturan-lokus-pesisir]].
9. **Metode otomatis melewatkan media alternatif/daerah.** Google News RSS hanya menangkap 27 dari 43 berita kliping
   tim PELA; sebaliknya ada 51 berita otomatis yang tak ada di kliping. Kliping manual tim tetap perlu. → [[kalibrasi-recall-kliping]].
10. **Kontra-mobilisasi adalah tanda tuntutan menyentuh kepentingan.** Rilis tambak Pantura (24 Sep) diikuti 9 berita
    kontra-narasi pro-PSN hari yang sama dan demo "Koalisi Pemuda Anti Antek-antek Asing" di depan kantor WALHI.
    Dicatat sebagai respons tak langsung, tanpa skor. → [[kontra-narasi-pro-proyek]].
11. **Korelasi pemberitaan–respons ada, tapi bukan kausal.** Median berita memuat WALHI: 16–17 untuk rilis yang
    berujung tindakan vs 4 untuk rilis tanpa respons; isu besar (karhutla) mendorong keduanya. [diverifikasi-di-sesi]
12. **WALHI sebagai rujukan karhutla didukung, dengan catatan:** 347 judul karhutla (56,7% judul aktor non-pemerintah;
    di atas KLH 212); tapi angka luas terbakar WALHI yang dikutip media tidak konsisten (33.837 ha / 107.649 ha /
    895.000 ha untuk periode-wilayah berbeda) dan bisa melemahkan kredibilitas data. → [[primary-definers]].

## Keputusan & sikap
- Acuan jumlah rilis = **tabel rilis laporan divisi** (43 baris; 42 unik). Jangan menimpa angka tim dengan hitungan folder/situs. [kata-pengguna]
- Atribusi bidang: rilis masuk bidang pengkampanye yang dikutip. Rilis yang hanya disuarakan pimpinan
  (Direktur Eksekutif, Kadiv Kampanye, Kadep Komunikasi) atau bagian Hukum tetap **masuk isu pemilik topik,
  ditandai, tidak dikreditkan** ke pengkampanye; capaian pimpinan hanya catatan. [kata-pengguna] → [[atribusi-bidang-rilis]].
- Pesisir & Laut di laporan divisi akhirnya **hanya memakai kliping tim PELA**: 45 berita dari 30 media (Agu–Okt,
  setelah buang baris ganda dan berita Juli). Angka gabungan 94 dan otomatis 72 tidak dipakai. [kata-pengguna]
- DPRD yang meneken tuntutan bersama WALHI/warga dan menjalankan revisi perda = **tindakan parsial (skor 3)**, bukan janji
  (Batu Beriga dinaikkan 2→3 setelah konfirmasi tim PELA). [diverifikasi-di-sesi]
- Skor 3–4 wajib punya bukti resmi atau dua media berbeda; ragu → skor lebih rendah.
- Tidak menembus proteksi bot; User-Agent jujur.

## Koreksi penting
- "Pesisir & Laut hanya 16 judul" (laporan per isu Jun–Nov) → keliru karena tanpa aturan lokus & tanpa kliping tim;
  versi akhir 45 berita/30 media (kliping PELA). [dikoreksi]
- "Urban: tindakan nyata 17% (Jatiluhur)" → dikoreksi jadi 0% karena penghentian BDx dimulai sebelum rilis. [dikoreksi]
- Angka sapuan nama untuk PJ Pesisir (31 berita) jauh di bawah cek manual pengguna (~80) — sebagian karena kueri Google
  gagal (503) tercatat 0 hasil tanpa peringatan. Skrip diperbaiki (ulang + catat `kueri_gagal`), tapi sapuan ulang belum dijalankan. [dikoreksi]
- Angka "69 berita" dari tim PELA: sheet berisi 65 baris, 59 tautan unik, 14–16 berita Juli; Agu–Okt unik = 45. [diverifikasi-di-sesi]
- Laporan divisi asli menulis "37 rilis"; tabelnya sendiri 43 baris → diseragamkan 43. Ada satu rilis ganda ("Ketahanan Pangan
  Jangan Rampas Ruang Petambak" tercatat Sep dan Okt) — dibiarkan sesuai permintaan, diputuskan tim. [diverifikasi-di-sesi]
- Klaim di laporan divisi asli bahwa kampanye "berhasil membuat pemerintah mengambil tindakan" untuk karhutla tidak
  dibantah, tetapi laporan baru menambahkan bahwa sebagian besar adalah konvergensi.

## Belum selesai / langkah berikutnya
- [ ] Jalankan ulang sapuan nama pengkampanye dengan skrip yang sudah diperbaiki; cocokkan dengan ~80 tautan cek manual PJ Pesisir.
- [ ] Tim memutuskan duplikat "Ketahanan Pangan…" (Pesisir 11 → 10; total 43 → 42).
- [ ] Konfirmasi ke PJ Tambang: apakah rilis nikel (5 Agu) dan Kawasi/Harita (26 Agu) milik bidangnya → Tambang bisa naik dari 1 ke 2–3 rilis.
- [ ] Kode 11 rilis publik yang belum dikode (kebanyakan dugaan WALHI daerah) bila tim konfirmasi rilis Eknas.
- [ ] Tim PELA mengecek 6 berita "perlu cek" (WALHI hanya di tautan samping) dan berita non-pesisir di kliping (hutan Kalimantan, Badan Gambut, audiensi PDIP, RUU Keadilan Iklim) — tanpa itu angka ~37–38.
- [ ] Pantau paripurna revisi Perda RZWP3K Babel (target 20 Nov 2026) dan jawaban KKP; IUP PT Timah belum dicabut.
- [ ] Uji skill pada data November begitu laporan divisi November tersedia.
- [ ] Untuk publikasi eksternal: kode ulang ≥10% rilis oleh pengode kedua (target α Krippendorff ≥ 0,80).

## Terkait
- [[isu-advokasi-kebijakan]] · [[isu-komunikasi-kampanye]] · [[isu-sampah]] · [[isu-data-center]] · [[isu-tata-ruang]] · [[isu-iklim-kota]]
- [[2026-11-02-repo-capaian-kampanye-walhi]] · [[walhi]] · [[siaran-pers-walhi]] · [[peta-janji-pemerintah]]
- [[perpres-psel]] · [[danantara]] · [[kementerian-komdigi]] · [[bdx-indonesia]] · [[solo-putri-cempo]] · [[batu-beriga-bangka]] · [[pantura-jabar]] · [[tanggul-laut-raksasa-pantura]]
