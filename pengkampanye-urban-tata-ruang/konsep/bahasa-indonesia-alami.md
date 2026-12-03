---
jenis: konsep
tanggal: 2026-12-03
diperbarui: 2026-12-03
isu: [isu-advokasi-kebijakan, isu-komunikasi-kampanye]
tag: [bahasa, penulisan, anti-kalke, eyd-v, aturan-kerja]
---

# Tulis langsung dalam bahasa Indonesia, jangan menerjemahkan kerangka kalimat Inggris

Terkait: [[pakem-brief-kebijakan-walhi]] · [[leksikon-bahasa-kritis-walhi]] · [[suara-opini-yang-hidup]] · [[bahasa-konkret-advokasi]]

Lahir dari kritik pengguna (1 Des 2026): draf brief pusat data "terbaca seperti terjemahan harfiah dari bahasa
Inggris". Uji tunggalnya: **apakah seorang pengkampanye akan mengucapkan kalimat ini kepada pejabat?** Bila
tidak, tulis ulang. Aturan lengkap (dengan status sumber per butir) ada di
`.claude/skills/brief-kebijakan-walhi/references/bahasa-indonesia.md` dan
`fgd-data-center/riset/modul-brief/riset-bahasa-indonesia.md`. Draf skill bahasa kritis (tab Claude Docs
"Skill Bahasa Kritis (draf)") merencanakan skill terpisah bernama kerja `bahasa-indonesia-alami` yang dipecah
dari skill brief (belum dibuat).

## Dasar
EYD Edisi V (Kepka Badan Bahasa 0424/I/BS.00.01/2022), KBBI VI Daring, PUPI Edisi Ketiga, basis padanan
**Pasti** (pasti.kemendikdasmen.go.id), *Buku Praktis Bahasa Indonesia* 1–2 (Pusat Bahasa), Arifin & Tasai
(tujuh ciri kalimat efektif), Lampiran II UU 12/2011 jo. UU 13/2022 (ragam bahasa peraturan), Wijana (2006)
soal "di mana". (terkonfirmasi di sesi riset 1 Des 2026, kecuali ditandai sebaliknya di berkas sumber)
Catatan akses: domain lama `*.kemdikbud.go.id` tak terjangkau; pakai `*.kemendikdasmen.go.id`.

## Aturan cepat
1. **Padanan resmi**: pusat data (bukan *data center*, kecuali dalam kutipan), komputasi awan, tolok ukur (bukan "tolak ukur"), pemangku kepentingan, keterbukaan, daya dukung, neraca air, beban puncak, ringkasan kebijakan. "Kampus" hanya untuk perguruan tinggi → "kawasan/kompleks pusat data". *Register* → "daftar". *Hyperscale* → "pusat data berskala sangat besar" (jangan mengarang "hiperskala"). *Briefing* tertulis bukan "taklimat" (taklimat = pertemuan).
2. **Hindari frasa ambigu**: "sisa air" bisa dibaca "air sisa" (limbah) → "air yang masih tersedia". "Buka angkanya" → sebut angka apa.
3. **Judul utuh maknanya**: jangan meniru *headline* Inggris yang membuang subjek/objek; judul menyebut topiknya.
4. **Metafora Inggris mati**: "memainkan peran" → "berperan"; "mengambil tempat" → "berlangsung"; "di akhir hari" → "pada akhirnya"; "awan mendarat".
5. **Kalimat efektif**: kesepadanan (subjek-predikat jelas), keparalelan, ketegasan (gagasan utama di depan), kehematan, kecermatan, kepaduan, kelogisan.
6. **Kalimat <25 kata, satu gagasan, paragraf ≤3 kalimat untuk brief.** (Opini boleh lebih panjang, asal subjek jelas dan ≤1 angka per kalimat.)
7. **Pelaku disebut**; pasif boleh (pola asli Indonesia), tetapi jangan menyembunyikan pemberi izin ("telah diterbitkan izin" → siapa?). "diusulkan oleh kami" → "kami usulkan".
8. **"bukan X, melainkan Y" paling banyak sekali per brief.**
9. **Rekomendasi regulasi** meminjam bahasa peraturan: *paling lambat* (batas waktu), *paling lama* (jangka waktu), *minimal* (persyaratan, butir 256a UU 13/2022); *wajib/harus/dapat/dilarang* sesuai daya ikat; menteri disebut menurut urusannya.

## Kata rawan (kalke dan anglisisme)
| Salah | Benar |
|---|---|
| "kawasan **di mana** pusat data dibangun" | "kawasan **tempat** pusat data dibangun" |
| "izin **yang mana** diterbitkan" | "izin yang diterbitkan" |
| "tujuan **daripada** kebijakan"; "dampak **dari** pusat data" | "tujuan kebijakan"; "dampak pusat data" (*dari* tetap untuk asal: "air dari waduk") |
| "Jakarta Data Center Campus"; "WALHI Policy Brief" | "Kawasan Pusat Data Jakarta"; "Ringkasan Kebijakan WALHI" (hukum D-M) |
| "**melakukan** pengecekan/pengawasan" | "mengecek", "mengawasi" |
| "adalah merupakan"; "sangat besar sekali"; "para pemangku-pemangku" | pilih satu; "sangat besar"; "para pemangku kepentingan" |
| "**Untuk** operator pusat data wajib …" (kalimat tanpa subjek) | "Operator pusat data wajib …" |
| "**Menurut** X **mengatakan bahwa**" | "Menurut X, …" atau "X mengatakan bahwa …" |
| "**di** tahun 2025" | "**pada** 2025" (*di* untuk tempat) |
| "**terkait** hal ini, kami …" | "mengenai hal ini" (saran gaya) |
| "berdasarkan pada" | "berdasarkan" (saran gaya; "bergantung pada", "terdiri atas" tetap lengkap) |
| "pelaksanaan pengawasan terhadap pemenuhan kewajiban pelaporan" | "mengawasi apakah operator melapor" |
| "kebijaksanaan" untuk *policy* | "kebijakan" |

Konsistensi: satu konsep satu istilah per naskah ("pusat data" jangan berganti "fasilitas data"; "beban
kumulatif" jangan berganti "dampak gabungan").

## Contoh sebelum-sesudah
- "Dalam rangka untuk menjaga ketersediaan air bagi warga, moratorium izin baru diperlukan." → "Moratorium izin baru diperlukan untuk menjaga ketersediaan air warga."
- "Kebutuhan Melampaui Sisa" (judul bagian) → "Kebutuhan Air Pusat Data Melampaui Air yang Tersedia" (ilustrasi).
- "Untuk pemerintah daerah perlu menetapkan …" → "Pemerintah daerah perlu menetapkan …".
- "Di era digital yang semakin berkembang, …" → langsung ke adegan, angka, atau klaim.
- "Selama ini, izin pusat data diberikan tanpa kewajiban memeriksa apakah air dan listrik di lokasinya masih mencukupi." → "Undang-undang sudah mewajibkan, tetapi pintu perizinan tidak dirancang untuk melihat beban pusat data." (contoh di draf skill bahasa kritis; juga teknik "kewajiban yang diabaikan")

## Penerapan
Revisi Brief v1 → v2 pusat data; pemeriksaan editor di alur persona opini ([[metode-alur-persona-penulisan]]);
log [[2026-12-03-brief-v2-dan-opini-ai-kiamat]].

## Batasan
- Butir berlabel "saran gaya" di berkas sumber boleh dilonggarkan demi irama; butir "terkonfirmasi" dipatuhi.
- Isi kolom bahasa Tempo dan pendapat Ivan Lanin tidak terbaca di sesi riset (403); jangan dikutip atas nama mereka.
- Pernyataan pers WALHI sendiri memakai "data center"; di naskah tertulis tetap "pusat data".
