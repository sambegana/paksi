---
jenis: konsep
tanggal: 2026-12-03
diperbarui: 2026-12-03
isu: [isu-advokasi-kebijakan, isu-data-center]
tag: [brief, pakem, penulisan, tempo, aturan-kerja]
---

# Brief kebijakan WALHI ditulis dengan satu pesan, jawaban di depan, dan tiga lapis dokumen

Terkait: [[isu-advokasi-kebijakan]] · [[policy-brief]] · [[bahasa-indonesia-alami]] · [[leksikon-bahasa-kritis-walhi]] · [[pesan-utama-brief-v2-pusat-data]]

Pakem ini dikunci sebagai skill Claude di `.claude/skills/brief-kebijakan-walhi/` (SKILL.md + `references/`:
`struktur.md`, `gaya-bahasa.md`, `bahasa-indonesia.md`, `aturan-bukti.md`, `daftar-periksa.md`). Sesi Claude
yang menulis, merevisi, atau menilai brief WALHI **wajib memuat skill itu**. Catatan ini ringkasannya,
supaya pakemnya bisa dibaca tanpa membuka repo.

Inti risetnya: brief yang sekadar dikirim jarang mengubah pikiran pejabat. Brief berhasil bila pendek,
membawa satu tuntutan, berbasis data lokal bersumber, tiba saat keputusan sedang dibuat, dan dibawa
langsung oleh pembawa pesan yang dipercaya. Pejabat jarang membantah brief; mereka berhenti membaca.

## Dasar
- Eksperimen Beynon dkk. (2012), tinjauan sistematis Oliver dkk. (2014) dan Langer dkk. (2016) (dirangkum di skill; kata skill).
- Peraturan LAN 28/2017 (±1.500 kata, 2–4 halaman); panduan SKALA, BSKDN Kemendagri, dan LAN 2025 (maks. 4 halaman).
- Format bertingkat IDRC (Bennett & Jessani 2011, 1:3:25); aturan empat halaman IIED (±2.000 kata).
- Korpus 52 brief (riset sesi): brief yang lebih panjang berubah jadi laporan; **tidak satu pun** konsisten memberi tanggal/momen keputusan pada rekomendasi.
- Gaya Tempo: *Seandainya Saya Wartawan Tempo* (1996), silabus kelas brief Tempo Institute (lihat [[policy-brief]]).
- Riset pendukung di repo: `fgd-data-center/riset/modul-brief/` (riset-efektivitas, riset-tempo, riset-policy-paper, riset-proses-perpres) dan modul HTML `fgd-data-center/modul-brief/` (P1–P7).

## Tiga lapis dokumen
| Lapis | Pembaca | Isi |
|---|---|---|
| 1. Satu halaman | menteri, eselon I; dibawa ke pertemuan | judul + subjudul, pesan inti 1 kalimat, 3 angka kunci bersumber, ≤5 rekomendasi satu baris, kontak |
| 2. Brief 4 halaman | staf ahli, direktur | sembilan bagian, **1.500–2.000 kata** |
| 3. Laporan latar | analis, wartawan | semua data, tabel, metode, rujukan lengkap |

## Sembilan bagian brief empat halaman (anggaran kata)
0. **Kepala (±40)**: "Ringkasan Kebijakan WALHI · bulan tahun"; **judul 2–5 kata ala Tempo** (kata ulang menyindir, metafora moral, kata kerja konflik + tempat, atau seruan) yang **menyebut topik dan pihak yang dirugikan**; **subjudul literal** (masalah + tempat + tuntutan); "Seruan kepada …".
1. **Lead (≤70, ≤4 baris)**: adegan/tokoh terdokumentasi + satu angka + ucapan/janji pejabat sendiri.
2. **Ringkasan eksekutif (±150)**: SCQ Minto (situasi → komplikasi → pertanyaan → jawaban), **satu pesan inti tebal ≤25 kata**, ≤3 seruan bernomor.
3. **Bukti (±450)**: dua bukti lokal, tiap bukti dibuka kalimat tebal berisi temuan; satu tabel indikator dengan baris "Sumber:".
4. **Mengapa kebijakan sekarang gagal (±250)**: aturan dan pasalnya; tabel celah atau pasal sebelum-sesudah; jangan menyerang niat pejabat.
5. **Pilihan kebijakan (±200)**: 2–3 opsi termasuk "tidak berubah", kriteria sama (Bardach & Patashnik); jawab satu bantahan utama.
6. **Rekomendasi (±250)**: ≤5, pola **Lembaga + kata kerja + apa + kapan + dasar hukum**; tuntutan regulasi ditulis sebagai *isi minimum* ("Perpres … sekurang-kurangnya mengatur …") dan dipasangkan dengan satu langkah pertama yang murah.
7. **Penutup (±70)**: "Menuju … yang adil", ulang pesan inti dengan bahasa nilai WALHI.
8. Lampiran (di luar hitungan): catatan metode ≤80 kata, rujukan satu gaya, "Tentang WALHI".

Judul contoh yang lulus: "Izin Pusat Data Jangan Mendahului Air Warga". Judul tanpa topik ("Kebutuhan Melampaui Sisa") mengambang.

## Aturan bukti dan label status
- Setiap angka punya sumber, tanggal, dan siapa yang berkata ("BP Batam mencatat …", bukan "tercatat …"). Satu angka utama per kalimat, dibandingkan dengan sesuatu yang dikenal.
- Prioritas sumber: teks peraturan/dokumen resmi > siaran pers lembaga > pejabat dikutip media > laporan masyarakat sipil > media tanpa kutipan. Angka dari lembaga yang dikritik paling sulit dibantah.
- **Label**: *terkonfirmasi* (dokumen asli dibaca) · *pers* (hanya media) · *hitungan* (rumus dan asumsi di catatan metode) · *belum terverifikasi* (jangan dipakai). Log sumber tidak dicetak, tetapi dilaporkan ke penulis.
- Jangan menyatakan sebab yang belum terbukti; bedakan dampak yang dialami warga dari penyebabnya. Satu klaim berlebihan merusak semua klaim lain.
- **Ketiadaan data adalah temuan**: sebut data apa, siapa pemegangnya, kenapa penting → dasar tuntutan keterbukaan ([[uu-kip]]).
- Pasal dikutip dari teks resmi (JDIH, peraturan.bpk.go.id); jangan menebak nomor pasal. Nama perusahaan/orang ditandai untuk telaah hukum; tawarkan hak jawab sebelum terbit.

## Prinsip yang paling sering dilanggar
Satu pesan satu tuntutan (tuntutan lain ke laporan latar) · jawaban di halaman pertama · paragraf pertama
mengikat janji pejabat · klaim tidak melampaui bukti · setiap rekomendasi bertanggal atau bermomen ·
tagih kata-kata pemerintah sendiri · di isu investasi: "bukan anti-investasi, soal urutan dan syarat" ·
**brief bukan akhir**: selalu tutup dengan rencana penyampaian.

## Rencana penyampaian
Siapa membawa, kepada siapa, kapan (momen keputusan: harmonisasi, konsultasi publik, rapat), dan tindak lanjut.
Brief dikirim tanpa pembawa dan momen hampir tidak berefek. Untuk rancangan perpres, momen masuknya:
program penyusunan, panitia antarkementerian, konsultasi/uji publik, harmonisasi Kemenkum (lihat
[[rancangan-perpres-pusat-data]]).

## Daftar periksa sebelum kirim (15 butir, ringkas)
Judul jelas objek & korban · lead ≤4 baris · pesan inti ≤25 kata tebal · ≤2.000 kata/4 halaman · semua angka
bersumber & bertanggal · ≤2 tabel dengan "Sumber:" · ada opsi pembanding & jawaban bantahan · rekomendasi ≤5
lengkap · keadilan & gender disebut dengan data · satu pembanding daerah/negara · bahasa wajar
([[bahasa-indonesia-alami]]) · rencana penyampaian · cek produksi (tahun, pasal, nama) · hak jawab ·
persetujuan atasan & tim hukum (**selalu keputusan manusia**).

## Penerapan
- Brief v2 pusat data (Des 2026): [[pesan-utama-brief-v2-pusat-data]], [[strategi-dua-jalur-kebijakan-pusat-data]].
- Register bahasa brief = register A di [[leksikon-bahasa-kritis-walhi]].
- Log: [[2026-12-03-brief-v2-dan-opini-ai-kiamat]].

## Batasan
- Pakem brief **tidak** berlaku untuk opini: aturan kalimat <25 kata dan paragraf ≤3 kalimat sengaja
  dilonggarkan di opini ([[suara-opini-yang-hidup]]).
- Skill membantu menulis; penulis manusia tetap menyunting, mengikuti kebijakan WALHI soal AI, dan tidak
  memakai skill untuk menyamarkan keterlibatan AI.
- Kepala dokumen: "Ringkasan Kebijakan WALHI" (padanan resmi *policy brief*), kecuali organisasi memutuskan
  lain; PDF Brief v2 masih memakai "POLICY BRIEF".
