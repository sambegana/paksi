---
jenis: sesi
tanggal: 2026-11-02
sumber: branch origin/claude/confident-cray-pjz6jd
isu: [advokasi, komunikasi-kampanye, sampah, data-center, tata-ruang, iklim]
tag: [capaian-kampanye, respons-pemerintah, analisis-media, skill, peta-berkas]
---

# Branch `confident-cray-pjz6jd`: laporan capaian kampanye WALHI, kliping PELA, dan skill analisis bulanan

Branch hasil sesi [[2026-11-02-capaian-kampanye-respons-pemerintah]]. 26 commit unik (2–6 Nov 2026) di atas
commit `arsip_dk` 8 Okt; 225 berkas. **Belum di-merge** — buka dengan
`git show origin/claude/confident-cray-pjz6jd:<path>`. Commit terakhir: `c16106e` (6 Nov, Pesisir pakai kliping PELA saja).

> Catatan privasi: beberapa berkas di branch (roster, laporan, CSV) memuat nama staf internal dan nomor
> komentar dokumen. Jangan salin nama itu ke vault; pakai peran.

## Pertanyaan / tujuan
Menyimpan seluruh pipeline dan keluaran analisis media & respons pemerintah atas rilis WALHI (Jun–Nov 2026,
fokus akhir Agu–Okt), supaya bisa diulang tiap bulan.

## Yang dihasilkan (peta berkas)
**Skill (dipakai ulang tiap bulan)** — `.claude/skills/analisis-capaian-kampanye-walhi/`
- `SKILL.md` — alur 6 langkah: daftar rilis dari laporan divisi → pemberitaan per isu → pemuatan per rilis → pengodean respons → gambar & edit docx di tempat → laporan singkat.
- `references/metode.md` (kerangka + dasar teori + kalimat metode siap pakai), `skala_respons.md` (skala 0–4, 10 aturan), `jebakan.md` (17 jebakan), `roster.md` (peran & ejaan; memuat nama), `struktur_data.md`, `workflow_respons.js` (template multi-agen pengode + pemeriksa adversarial).
- `scripts/`: `klasifikasi_isu.py` (kata kunci isu + aturan lokus pesisir + pembersih nama media), `korpus_walhi.py`, `hitung_pemberitaan.py`, `ekstrak_tabel_rilis.py` (deteksi duplikat), `pemuatan_rilis.py`, `sapu_nama.py`, `gn_decode.py`, `gabung_respons.py`, `buat_gambar.py`, `docx_edit.py` (edit docx dengan spesifikasi JSON, komentar dipertahankan), `roster.json`.
- Paket terpasang: `docs/analisis-capaian-kampanye-walhi.skill`.

**Laporan akhir** — `docs/capaian-walhi-2026/`
- `laporan-divisi/Laporan_Div_Kampanye_Juli-Oktober_diperbarui.docx` — **versi resmi** (dokumen tim; diperbarui bagian pemberitaan, respons, 4 gambar, daftar 9 tindakan nyata).
- `laporan-capaian-kampanye-walhi-agu-okt-2026.docx` — laporan capaian versi analis (10 hlm; sebelum pembaruan Batu Beriga, jadi Pesisir masih 0 tindakan).
- `laporan-respons-rilis-agu-okt-2026.docx` — draf outcome-first (8 hlm).
- `capaian-walhi-per-isu-2026.docx` — versi awal Jun–Nov per 6 isu (sudah usang; lihat koreksi).
- Gambar: `figures_divisi/` (rilis per bidang, rilis per bulan, pemberitaan per isu, respons per bidang), `figures_respons/`, `figures/`.

**Data kunci** — `docs/capaian-walhi-2026/`
- `respons_final.csv` — per rilis: tuntutan, lembaga dituju, skor, kutipan respons, bukti URL, alasan pemeriksa.
- `tindakan_unik.csv` — T1–T9 (tanggal, lembaga, jenis, rilis terkait, atribusi).
- `ringkasan_per_isu.json`, `pemberitaan_divisi.json`, `produksi_rilis.json`, `tabel_rilis_divisi.json` (43 baris), `rilis_base.csv` (53 baris R01–R37 + P01–P16).
- `pela_kliping_aguokt_unik.json`, `pela_tidak_ada_di_kliping_agu-okt.xlsx/.json` (51 berita usulan), `pemuatan/hasil/*.json` (pemuatan per rilis), `pemuatan/hasil_sapu_nama.json` (457 berita).
- `tuntutan_<isu>.txt` — daftar judul berita WALHI per isu (Jun–Nov), mis. `tuntutan_perkotaan_tata_ruang.txt` (PSEL, TPA, RTRW Aceh, data center Jatiluhur/Batam, RTH Bandar Lampung).

**Studi rintisan karhutla** — `docs/analisis-walhi-karhutla/` (`index.html`, `draft.md`, `laporan-analisis-walhi-karhutla-2026.docx`, `coding_respons.csv`, `korpus_gnews_raw.json`).

## Pokok pembelajaran
- Kerangka: [[rantai-rilis-pemberitaan-respons]] + [[skala-respons-pemerintah-0-4]] + [[tindakan-unik-dan-generik]] + [[konvergensi-kebijakan]].
- Dua lapis pemberitaan jangan dicampur: (a) pemberitaan umum per isu (visibilitas, korpus "walhi" jendela 2 hari) dan (b) pemberitaan per rilis (H-1 s.d. H+14, empat jalur cari). [diverifikasi-di-sesi]
- [[aturan-lokus-pesisir]] dan [[atribusi-bidang-rilis]] menentukan angka per bidang lebih dari teknik pencarian.
- [[kalibrasi-recall-kliping]]: laporkan recall metode otomatis terhadap kliping tim (27/43 untuk PELA).
- Jebakan teknis paling mahal: kueri 503 tercatat 0; akhiran " - Nama Media" ikut cocok ("Terasbatam" → batam); substring ("ikan" di "hentikan"); "Pulau Kalimantan" dikira pulau kecil; bulan folder salah untuk rilis tanggal 25–29; Google mencocokkan "walhi" di tautan samping halaman.
- Reliabilitas belum diuji (satu pengode + agen pemeriksa); untuk publikasi eksternal perlu pengode kedua.

## Keputusan & sikap
Sama dengan log sesi: acuan rilis = tabel laporan divisi; capaian = respons; Pesisir = kliping PELA saja (45/30);
DPRD meneken tuntutan + revisi perda = skor 3; tidak menembus proteksi bot.

## Koreksi penting
- `capaian-walhi-per-isu-2026.docx` (Jun–Nov) memuat angka yang kemudian dikoreksi: Pesisir 16 judul, Urban tindakan nyata 17% (Jatiluhur), rata-rata 55%/13% (n = 31 narasi). Pakai angka laporan divisi. [dikoreksi]
- `laporan-capaian-kampanye-walhi-agu-okt-2026.docx` masih menulis 21% tindakan nyata dan Pesisir 0 tindakan; versi resmi 24% dan Pesisir 1 (Batu Beriga). [dikoreksi]

## Belum selesai / langkah berikutnya
- [ ] Putuskan apakah branch di-merge ke main (skill baru aktif otomatis di repo hanya setelah di-merge/ checkout).
- [ ] Sapuan nama ulang dengan skrip yang sudah diperbaiki; skill belum pernah diuji pada bulan baru.
- [ ] Perbarui `roster.json` bila ada pergantian staf; tambah nama kasus pesisir baru di `klasifikasi_isu.py`.

## Terkait
- [[2026-11-02-capaian-kampanye-respons-pemerintah]] · [[isu-komunikasi-kampanye]] · [[isu-advokasi-kebijakan]] · [[walhi]] · [[metrik-empat-lapis]] · [[analisis-kontribusi]]
