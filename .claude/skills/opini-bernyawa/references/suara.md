# Suara: apa yang membuat tulisan hidup

Baca sebelum menulis draf 1 dan setiap kali menimbang saran gaya. Contoh lengkap berpasangan ada di
`contoh-beranotasi.md`.

## Daftar isi
1. Diagnosis "robot" dari pengguna
2. Dua belas teknik yang terbukti bekerja
3. Takaran (supaya teknik tidak menjadi rumus baru)
4. Penjaga suara: yang dilindungi dan revisi yang mengeraskan
5. Pagar yang bercerita
6. Bahasa: kalke, nada kantor, tic
7. Tabel robot → hidup

---

## 1. Diagnosis "robot"

Kritik pengguna (3 Des 2026) adalah spesifikasi: *"terlalu kaku, masih kayak robot yang nulis, ga ada nyawanya. ga ada
show no tellnya, ga ada deskripsi lebih, mainan sastranya ga ada dan kek pendek aneh … paragrafnya jangan seragam …
kadang kritis alegoris satire dan sedikit becanda, kadang berlibet menjelaskan sesuatu agar dipahami dengan baik,
kadang muncul emosinya. jadi emosi pembaca dari awal ke akhir perlu dimainkan naik turunnya."*

Naskah yang ditolak itu benar secara fakta (39 klaim terverifikasi). Ia mati karena: hampir tanpa adegan, tubuh,
benda, suara, dan jeda; setiap kalimat memberi tahu; paragraf seragam 19–61 kata; angka menumpuk; kalimat pendek
yang tidak lahir dari apa pun ("Bisa jadi, bukan oleh robot."); dan lima putaran review panel yang masing-masing
menambah pagar dan presisi sampai suaranya rata.

## 2. Dua belas teknik yang terbukti bekerja

1. **Adegan pembuka, bukan ringkasan berita.** Gambar yang bisa dilihat dalam tiga detik. Lokasi kasus jangan ditahan
   terlalu lama (paling lambat paragraf tiga), atau pembaca berhenti.
2. **Gema sebagai jembatan.** Pinjam bentuk dari pembuka untuk berbelok tanpa kalimat transisi ("*Los Angeles 2029
   A.D.*" → "Tak ada tulisan *Batam 2026 A.D.*").
3. **Jawab pertanyaan judul dengan utuh dan tanam efikasi sejak paragraf dua** ("…dan masih bisa dicegah di meja izin").
4. **Tangga satir tiga anak tangga, lalu satu ketukan serius.** Tiap anak tangga makin absurd tetapi tetap benar
   faktanya (satire juga menyiratkan klaim). Tangga patah bila anak tangga pertama lemah.
5. **Ketukan pendek berkonteks.** Kalimat pendek memukul atau membelokkan *setelah* paragraf panjang membangun
   tekanan ("Pukul dua lewat, magrib lewat, keran tetap kering."). Tanpa tekanan sebelumnya, ia hanya potongan.
6. **Ironi dari kata-kata resmi.** Kutip slogan atau pengakuan pejabat apa adanya, lalu terjemahkan datar atau balik
   urutannya ("*Utility First, Investment Follow*" → "Utilitas dulu, katanya." → "Investasi dulu, utilitas menyusul.";
   "Saya tidak tahu, karena meter bukan di bagian saya."). Penulis tak perlu menuduh.
7. **Humor berlabel dan pertanyaan yang dijawab jujur.** "Lelehannya kiasan, panasnya tidak, dan sering dibuang dengan
   air." · "Satu perintah kan cuma setetes? Hampir." Akui yang benar dari lawan, lalu putar menjadi pukulan. Arah tawa
   ke kebijakan atau ke diri sendiri ("saya pun tak pernah menghitung dari mana Skynet mendapat listrik").
8. **Tiga motif metafora yang dirawat** (di opini AI-kiamat: film, dapur/piring, rem/gas). Satu metafora memikul satu
   argumen. Metafora yang ditanam harus konsisten sampai akhir; jangan mencampur ("timbangan itu lumpuh" ditolak).
   Metafora lokal lebih kuat dari pinjaman ("sungai kehilangan lubuknya").
9. **Engsel iman/budaya**: hormati yang sakral lalu pindahkan ke yang bisa dihitung ("Kapan kiamat datang, hanya Tuhan
   yang tahu. Yang bisa kita hitung lebih dekat ke dapur"). Pola umumnya: ikat ancaman global ke benda rumah tangga.
10. **Penjelasan seperti bercerita kepada teman pintar**: definisi dipecah sejajar, masing-masing dengan benda, lalu
    dipakai ulang sebagai alat ("menimbang dua ukuran tadi").
11. **Orang pertama yang jujur** ("Hemat saya", "saya pun", "Sampai 3 Desember, belum saya temukan…") — tempat suara
    manusia bersembunyi, sekaligus pagar fakta.
12. **Penutup yang membayar pembuka.** Tanam dua–tiga gema sejak awal, panen semuanya di akhir. Gema tanpa pijakan
    ("kartu judul", "mesin waktu" di draf awal) adalah gema yatim — buang.

## 3. Takaran

Teknik yang diulang terlalu sering menjadi "robot jenis baru". Draf dengan 12 aforisme dinilai "rumus baru
menggantikan rumus lama".

| Unsur | Takaran untuk ±1.200 kata |
|---|---|
| Aforisme / kalimat slogan | ≤4 |
| Paragraf satu kalimat | 3–4 |
| Tangga satir | 1 (boleh satu tangga kecil lagi) |
| Angka besaran di badan | ±12, satu per kalimat; ubah sebagian jadi pecahan atau gambar |
| Titik dua | ≤5–6 per 300 kata (final 5,3; pernah 8 dalam 310 kata = nada laporan) |
| Panjang paragraf | tiap tiga paragraf: satu panjang, satu sedang, satu sangat pendek; koefisien variasi ≥0,35 (final 0,41; robot 0,31) |
| "bukan X, melainkan Y" | ≤2 |
| Paragraf penjelasan | ≤±110 kata bila memuat ≥3 angka atau ≥2 pasal; pasal diterjemahkan jadi akibat yang bisa dibayangkan |
| Nama peraturan lengkap bernomor | sekali di badan; selebihnya nama pendek |
| Kata favorit (lalu, tetapi, juga) | hitung; "lalu" 9× dan "tetapi" 10× pernah lolos sampai editor menangkapnya |

`scripts/periksa_naskah.py` menghitung sebagian besar takaran ini.

## 4. Penjaga suara

**Dilindungi** (jangan diubah tanpa alasan fakta): kutipan warga (tidak dibuang atau diparafrasekan), lelucon, paragraf
satu kalimat (tidak digabung, termasuk saat tata letak), adegan (tidak diringkas), kalimat sapaan atau gambar konflik
("Rem dan gas diinjak dari kursi yang sama") yang tidak boleh diubah menjadi bahasa hukum, pengakuan jujur, dan orang
pertama.

**Revisi yang terbukti mengeraskan** — tolak walau beberapa persona mendukung:
1. *Pengerasan*: memecah/menggabung kalimat demi presisi, menambah pagar ("diduga", "menurut", "sekitar" kedua),
   kata kantor ("memfasilitasi", "terkait", "Akan tetapi").
2. *Penambahan istilah*: istilah film, teknik, hukum yang tidak dibutuhkan pembaca awam.
3. *Mengganti gambar dengan argumen*: menjelaskan lelucon, menambah alasan sesudah gambar, mengganti benda dengan
   kategori, menambah "jadi apa artinya bagi kita" setelah pukulan.
4. Menambah sitasi atau angka ketiga di paragraf yang sudah padat.

**Prosedur**: koreksi fakta selalu diterima, tetapi pilih bentuk yang paling sedikit melukai suara ("Veto tidak
melindungi kalimat yang terbukti salah"). Perubahan gaya butuh alasan kuat dari dua sudut pandang. Simpan daftar
**kalimat JANGAN-diubah** dan cek setiap draf baru terhadapnya (`periksa_naskah.py --kunci daftar.txt`) — ini alat
antiregresi. Peringatan dari putaran 6–7: "bahaya terbesarnya sekarang adalah niat baik kita sendiri" — lima tambahan
yang masing-masing masuk akal akan mengubah esai menjadi paper.

## 5. Pagar yang bercerita

Kalimat terbaik "memuat pagar paling banyak tanpa terdengar berpagar". Tulis pagar sebagai bagian cerita — siapa
membantah, kapan dicari, apa yang diakui — bukan kata keterangan yang ditempel:
- "Operator air kota membantah pusat data biang krisis, tetapi mengakui tamu yang sudah datang ikut minum dari Waduk Nongsa."
- "Sampai 3 Desember, belum saya temukan penjelasan resmi soal siapa pemotong bukit itu."
- "Kerusakan separah itu belum terjadi di Batam, dan hukum kita belum mengenal ekosida. Namun, polanya sama…"

Lebih baik menyiapkan baris hak jawab di lampiran daripada menambah "diduga" di badan.

## 6. Bahasa

Aturan lengkap: `.claude/skills/brief-kebijakan-walhi/references/bahasa-indonesia.md` dan vault
`konsep/bahasa-indonesia-alami.md`. Yang paling sering muncul di opini:
- **Kalke**: "sadar diri", "Menurut bacaan saya" (→ "Hemat saya"), "belum di sana", "Untungnya", "dengan tahu",
  "studi genom kuno" (→ "kajian DNA purba"), "di mana" sebagai penghubung, "melakukan pengecekan".
- **Nada kantor**: "memfasilitasinya" (→ "merestuinya"), "Akan tetapi", "dalam rangka", "terkait".
- **Label pembuka** yang mengumumkan isi: "Kabar baik yang sungguhan:", "Tulisan ini bukan ajakan…", "Pertama…
  Kedua…", "Pelajaran yang saya tarik:". Buang labelnya, tulis isinya.
- **Baku**: *tetapi* adalah penghubung intrakalimat (KBBI); di awal kalimat pakai "Namun,".
- Padanan resmi: pusat data, komputasi awan, tolok ukur, daya dukung, beban puncak.
- Uji telinga: apakah kolumnis Indonesia akan menulis kalimat ini? Apakah pengkampanye akan mengucapkannya?

## 7. Tabel robot → hidup

| Robot | Hidup | Kenapa |
|---|---|---|
| "Akankah AI memunahkan manusia? Bisa jadi, bukan oleh robot." | "Bisa jadi, tetapi barangkali tidak dengan kaki logam. Keruntuhan sungguhan datang lebih pelan, lebih senyap, dan masih bisa dicegah di meja izin." | menjawab utuh, menggemakan gambar pembuka, menanam efikasi |
| "Senin, 30 November, lumpur dari lahan proyek…" (lead berita) | adegan film versi layar → "Tak ada tulisan *Batam 2026 A.D.*…" | gambar dulu, kasus masuk lewat gema |
| "Mengolah air laut … memindahkan beban ke listrik dan membuang air garam pekat ke laut nelayan." | "Airnya kurang? Gampang, sedot saja laut … Karbonnya? Gampang, buang saja ke langit. Jadi… / Masalahnya, tak ada langit cadangan." | dalih ditiru sampai absurd, lalu dipukul |
| "Cara menghitung emisinya saya pinjam dari jurnal *Nature*…" | "Andaikan kebutuhan tadi dipasok pembangkit gas baru yang efisien…" (metode ke lampiran) | metode di badan membunuh ritme; cukup asumsi yang jujur |
| "Warga mengaku…" / "sudah bertanya" | "Rosna…" (kutipan utuh) / "sudah berseru" | warga sebagai subjek yang tahu |
| "Makin efisien, makin banyak dipakai." | "Suapannya makin kecil, tetapi yang disantap makin banyak." | gambar menggantikan klaim Jevons yang belum terbukti |
| "Masalah terbesar air Batam memang pipanya." | "Padahal kira-kira seperenam air Batam hilang sebelum sampai ke keran." | angka bersumber menggantikan klaim tanpa sumber |
| "Hitung dulu airnya, baru terbitkan izinnya." (slogan berdiri sendiri) | "Investasi dulu, utilitas menyusul." … "Balik urutannya: hitung dulu, baru izinkan." | slogan lahir dari membalik kata pejabat |
| "Keadilan distributif, prosedural, dan antargenerasi hilang semua." di puncak | wajah dulu ("Uang yang harusnya beli beras dibelikan air… Anak-anak jadi tidak sekolah."), istilah sesudahnya | istilah sendirian = "puncak kertas" |
