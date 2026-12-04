# Proses dan perpustakaan persona

## Daftar isi
1. Apa yang terbukti menaikkan mutu (dan apa yang boros)
2. Cara satu agen memerankan persona dengan jujur
3. Perpustakaan persona
4. Rubrik skor dan aturan berhenti
5. Kapan memakai subagen atau workflow multi-agen

---

## 1. Apa yang terbukti menaikkan mutu

Data dari opini AI-kiamat (12 draf, 9 putaran; skor 7,50 → 8,00 → 8,21 → 8,23 → 8,66 → 8,86 → 9,01 → 9,14 → 9,14;
masalah kritis 22 → 14 → 7 → 18 → 17 → 5 → 9 → 0 → 0):

**Paling menaikkan mutu**
1. **Tahap sebelum review bernomor**: riset kerajinan, dua peta + kritik struktur, antitesis 10 serangan, interogasi
   per paragraf. Penjaga suara di putaran 1 menyebut draf 3 "naskah pertama dari seluruh rangkaian yang terdengar
   seperti ditulis orang, bukan panitia". Jangan melompati tahap 2–5 demi langsung review.
2. **Putaran 1→2 (+0,43)**: fakta film diperbaiki, tanggal dimutlakkan, atribusi, anak tangga ketiga satire,
   paragraf dipecah.
3. **Putaran 4→5 (+0,43)**: fakta air diperbaiki, piring manfaat diisi, efikasi pembaca, perbaikan editor tanpa
   menambah kata.
4. **Antitesis** — murah dan tajam.
5. **Baca dingin dan uji ingatan.**

**Boros**
- Putaran 8 mengubah satu kata, putaran 9 nol kata: dua putaran penuh hanya untuk konfirmasi.
- Lampiran membengkak (±30.000 kata untuk badan 1.249 kata; satu review sampai 4–9 ribu kata).
- Persona spesialis dipanggil ulang tanpa perubahan di bidangnya.
- Pemangkasan mengejar angka bulat tanpa cek atribusi (regresi 11 masalah kritis).
- Dua sutradara yang terlalu mirip menghasilkan *groupthink*: buat dua peta yang **sengaja berbeda** (misalnya satu
  disusun dari kurva emosi, satu dari rantai argumen).
- Peta per paragraf dipakai sebagai cetakan kaku sebelum menulis. Pakai peta untuk menetapkan ketukan, motif, dan
  posisi puncak; setelah draf jadi, pakai lagi sebagai **alat cek**.

## 2. Cara satu agen memerankan persona dengan jujur

Risiko terbesar review oleh penulisnya sendiri: membaca niat, bukan teks. Penangkalnya:
- **Baca dari awal untuk setiap persona**, dengan daftar periksa persona itu di depan mata, seolah belum pernah melihat
  naskah. Jangan menilai dari ingatan tentang draf sebelumnya.
- **Tulis review sebagai berkas** (`06-review-rNN.md`) dengan skor, layak/belum, masalah kritis bernomor, dan usulan
  konkret (kalimat lama → kalimat baru, neraca kata). Review di kepala selalu terlalu ramah.
- **Pemeriksa fakta membuka ulang sumber**, bukan membaca bank klaim sendiri.
- **Persona bermusuhan wajib mencari celah**, bukan menyetujui. Tanyakan: kalimat mana yang akan saya kutip untuk
  mempermalukan penulis?
- **Persona warga membaca sebagai orang yang disebut di naskah**: apakah saya dihormati? apakah saya dibuat menuduh?
  apakah saya bisa celaka karena tulisan ini?
- Bila subagen tersedia dan modenya *mendalam*, serahkan review persona tertentu (pemeriksa fakta, pembaca bermusuhan)
  ke subagen yang hanya diberi naskah dan berkas suara — pembacanya tidak terikat pada niat penulis.

## 3. Perpustakaan persona

Jumlah sebutan di changelog: penjaga suara 154, pemeriksa fakta 131, editor 61, redaktur 52, ahli hukum 47, sutradara
emosi 46, juru bicara industri 40, Pak RT 37, mahasiswi 32, wartawan lokal 28.

**Inti — setiap putaran**

| Persona | Peran | Daftar periksa |
|---|---|---|
| Penjaga suara | esais/sastrawan; veto dan wasit pemangkasan | `suara.md` §2–5; apakah revisi membuat kaku? apakah adegan, lelucon, kutipan warga, paragraf satu kalimat utuh? |
| Pemeriksa fakta | adversarial; buka ulang sumber primer | `bukti-dan-fakta.md` §2; setiap angka, kutipan, adegan fiksi, tanggal, atribusi |

**Bernilai tinggi — panggil menurut risiko**

| Persona | Panggil bila | Yang ia tangkap (contoh nyata) |
|---|---|---|
| Editor pakem | draf banyak berubah | kalke, tic titik dua, "lalu" 9×, *tetapi*/Namun, padanan ("sembrono" → "masa bodoh terhadap") |
| Redaktur media sasaran | menjelang kirim | tanggal, atribusi media, sisi manfaat yang kosong; versi media lain adalah turunan, bukan potongan |
| Juru bicara pihak yang dikritik | ada tuduhan/klaim terhadap lembaga atau industri | klaim "belum pernah", alternatif yang tak disebut (PLTS), jabatan salah; verdict "sulit diserang di pokok soal" = tanda siap |
| Ahli hukum | ada tuntutan, nama pejabat, istilah hukum, wewenang | pasal yang sudah diubah, siapa berwenang, "mengusulkan" vs "menetapkan"; jarang menambah kata |
| Sutradara emosi | struktur sudah stabil | "puncak kertas", blok seragam, kata yang mengecilkan warga, babak tiga kurang tenaga |
| Warga yang disebut (mis. Pak RT) | warga dikutip | warga absen, tuduhan di mulut warga, kata kerja yang merendahkan, risiko kriminalisasi ("di gerbang"), versi anonim |
| Wartawan lokal | selalu murah dan cepat | baca dingin, klaim lokasi, kredit media di badan membuka anonimitas, uji ingatan |
| Pembaca awam (mahasiswi, Gen Z) | selalu satu | istilah yang menghentikan baca, titik berhenti gulir, "apa yang bisa saya lakukan?" |

**Spesialis — sekali, pada paragraf bidangnya**: ahli iklim, analis energi, ahli air, insinyur teknologi, sejarawan,
kritikus film, budayawan agama, budayawan lokal (mis. Melayu: risiko etnisasi, ketepatan tradisi), petani/warga
terdampak lain, pejabat perancang kebijakan (bisakah tuntutan dijalankan?), produser publik (bisa dibagikan?),
pimpinan lembaga (uji nama, byline, persetujuan wilayah).

**Pelajaran**: persona yang berbeda kepentingan menangkap lebih banyak daripada persona yang mirip; persona lawan dan
persona warga menangkap hal yang tidak dilihat ahli; spesialis yang diulang tiap putaran menghasilkan temuan makin kecil.

## 4. Rubrik skor dan aturan berhenti

Skor 1–10 per persona:
- **≤6**: ada salah fakta di badan, atau naskah mati (pembaca berhenti).
- **7**: layak dibaca, tetapi ada masalah kritis.
- **8**: layak dengan perbaikan kecil.
- **9**: siap kirim; hanya selera.
- **10**: tidak ada yang akan diubah.

**Masalah kritis** = salah fakta/hukum di badan, atribusi salah, risiko terhadap warga, klaim yang bisa dipotong lawan
menjadi salah, atau rusaknya suara pada bagian yang dilindungi.

**Berhenti** bila: nol masalah kritis **dan** perubahan putaran terakhir kurang dari ±10 kata (atau skor naik <0,15).
Mode mendalam dengan anggaran longgar boleh memakai aturan workflow: dua putaran berturut-turut semua layak, nol
kritis, rata-rata ≥8,8 — tetapi putaran konfirmasi kedua biasanya tidak mengubah apa pun.

## 5. Subagen dan workflow

- **Subagen** (bila tersedia) untuk: riset paralel per lensa; pemeriksa fakta independen; satu pembaca bermusuhan.
  Beri mereka naskah, bank klaim, dan rujukan skill yang relevan; minta berkas, bukan ringkasan.
- **Workflow multi-agen penuh** hanya bila pengguna memintanya (biayanya besar: putaran 2 memakai ±118 agen dan ±14
  juta token). Struktur yang terbukti: riset 6 lensa → dua sutradara + pembela setan + produser → esais → antitesis →
  sintesis → 4 interogator → review ≤10 putaran (kurator memilih 5–7 persona dan ≤2 riset tambahan per putaran;
  penjaga suara dan pemeriksa fakta wajib) → pemeriksa akhir. Pastikan langkah final juga diperintahkan menulis versi
  panjang bila diminta (di putaran 2 terlewat karena tidak ditulis di perintah langkah terakhir). Untuk tahan putus
  (batas pemakaian, restart), jaga agar setiap langkah menulis berkas dan skrip memakai pengaman null.
