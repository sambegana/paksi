---
jenis: sesi
tanggal: 2026-12-04
proyek: fgd-data-center
sumber: https://claude.ai/code/session_01HPqUVJyCMG22CmDwQrwUcX
isu: [komunikasi, advokasi, sampah, air, tata-ruang]
tag: [skill, opini-bernyawa, bingkai, framing, kursi-tertuduh, uji-eval, kaku, revisi]
---

# Skill `opini-bernyawa`: uji iterasi 1–2 dan bingkai yang tidak menyalahkan warga (4 Des 2026)

Lanjutan [[2026-12-03-brief-v2-dan-opini-ai-kiamat]] (sesi yang sama). Log lama tidak diubah.

## Tujuan
"metode cara menulisnya dijadikan skills ya secara kompleks dan komprehensif … jadi kedepannya menulis bisa
secantik ini tidak perlu proses lama workflow multi agen." Metode 12 draf dan 9 putaran review opini AI-kiamat
diringkas menjadi satu skill yang dijalankan satu agen, lalu diuji dengan tiga kasus: opini PSEL untuk Kompas, revisi
draf RTH Jakarta yang kaku, dan esai cepat rob Pantura.

## Yang dikerjakan
- Skill di `.claude/skills/opini-bernyawa/`. Pemanggilan: `/opini-bernyawa` atau permintaan biasa ("tulisin
  opini…"). Commit `45ccc48` (versi awal) dan `efce91d` (revisi sesudah uji).
- **Uji iterasi 1** (skill vs tanpa skill): skill menang jelas di disiplin fakta. Dari sisi hidupnya tulisan, menurut
  penilaian buta pengguna: 1 menang (RTH, versi tanpa skill "lebih kaku"), 2 imbang. Biaya ±3,8× waktu.
- **Uji iterasi 2** (skill baru vs skill lama): 97% vs 75% asersi lulus. Selisih ini bias, karena asersinya disusun
  dari kelemahan skill lama.
- Revisi skill: tahap 0b bingkai, rujukan baru `references/bingkai.md`, peringatan KAKU di `scripts/periksa_naskah.py`,
  daftar "isi yang dijaga" saat merevisi draf, dan tuntutan wajib menyebut nama lembaga.
- Hasil uji dan penampilnya ada di scratchpad sesi (sementara, tidak di repo).

## Keputusan
- Bingkai opini dipilih bersama pengguna sebelum menulis; warga tidak boleh duduk di kursi penyebab
  → [[bingkai-opini-dipilih-pengguna]]

## Temuan & jalan buntu
- **Umpan balik kunci pengguna** (kata pengguna): "overall story tellingnya udah oke … cuma pemilihan framingnya
  mungkin yg perlu ku arahkan dulu kan. kayak yang 1a jadi cenderung nyalahin masyarakat meski aku tau maksudmu ga
  gitu, gitu juga yang lain."
- **Tiga bingkai bocor di iterasi 1:**
  - PSEL dibuka dengan "coba intip tempat sampah di dapur… Itulah wajah sampah Indonesia". Yang terbaca: rumah tangga
    pembaca adalah sumber masalah.
  - Rob ditutup "matikan dulu pompanya" tanpa menyebut pemilik pompa, sehingga rumah tangga pesisir ikut tertuduh.
  - RTH menulis "tertibkan… warga yang terpaksa pindah berhak atas pemindahan layak". Kalimat itu menerima
    penggusuran sebagai jalan menambah RTH.
- **Akar masalahnya:** adegan pembuka adalah teknik episodik, dan liputan episodik mendorong pembaca menyalahkan
  individu (Iyengar 1991; [[zoom-out-episodik-ke-tematik]], [[individualisasi-tanggung-jawab]]).
- **Penanda kaku** (dari naskah RTH tanpa skill yang dinilai lebih kaku):
  - pembuka berupa pertanyaan, deret angka, atau lede bertanggal;
  - label seperti "Mari berhitung", "Di sini ironinya", "Kabar baiknya";
  - tuntutan bernomor "Pertama… Keempat";
  - nama aturan lengkap yang diulang;
  - paragraf >110 kata yang padat angka atau pasal.
- **Iterasi 2: bingkai beres** (tidak ada warga di kursi tertuduh). PSEL membantah judul berita "kesadaran
  masyarakat". Kata "denda" dari Menteri diluruskan menjadi "kompensasi".
- **Kelemahan yang ditemukan di iterasi 2:**
  - RTH: rekomendasi asli "anggaran pengadaan lahan" diganti diam-diam menjadi "tagih dulu" (sudah ditambal).
  - Rob: tuntutan hanya menyebut "badan otorita itu" (sudah ditambal).
  - PSEL: pasal Perpres dikutip dari sumber sekunder karena situs resmi menolak akses; naskah lama membacanya langsung.
  - Mode cepat tetap ±12 menit, dari ±13 menit; sasaran ¼ waktu mode standar tidak tercapai.
- **Opsi bingkai B/C cenderung jadi pelengkap** yang sengaja dibuat lemah. Aturannya kini: tiap opsi dibela dengan
  argumen terkuatnya dulu.

## Belum selesai / langkah berikutnya
- [ ] Pengguna memberi arah bingkai untuk tiga kasus uji (rekomendasi: PSEL "tungku yang tak boleh lapar", RTH "tagih
  dulu, jangan hitung ulang", rob "yang memompa bukan yang tenggelam"), dan patokan bingkai tetap per isu bila ada.
- [ ] Pengguna menilai naskah iterasi 2: apakah ada yang kehilangan nyawa?
- [ ] Atur ulang "hemat riset" agar klaim inti tetap dari sumber primer.
- [ ] Mode cepat yang benar-benar cepat: buang tahap, jangan hanya meringkas.
- [ ] Perketat asersi yang tidak membedakan (tabel klaim, kutipan, kausalitas; pembuka bertanggal yang lolos karena
  tempat disebut lebih dulu).
- [ ] Paketkan skill dan optimalkan deskripsinya.
- [ ] Tawaran yang belum dijawab:
  - 3 perbaikan kecil pada opini AI 1.249 kata;
  - salin keluaran putaran 2 (dianonimkan) ke `fgd-data-center/riset/opini-ai-kiamat/putaran-2/`.

## Terkait
[[isu-komunikasi-kampanye]] · [[suara-opini-yang-hidup]] · [[review-beramai-ramai-mematikan-suara]] ·
[[metode-alur-persona-penulisan]] · [[narasi-pengganti]] · [[batas-pembingkaian-ulang]] ·
[[leksikon-bahasa-kritis-walhi]] · [[menyindir-ke-atas]] · [[isu-sampah]] · [[lock-in-psel]]
