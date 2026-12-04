# Kesalahan berulang — periksa sebelum menyerahkan draf apa pun

Disaring dari changelog 12 draf dan 99 berkas review opini AI-kiamat. Urut dari yang paling sering. Tiap butir:
gejala → contoh → aturan. Rincian dan alasan di `bukti-dan-fakta.md`, `suara.md`, dan `interogasi-dan-revisi.md`.

| # | Kesalahan | Contoh (draf/putaran) | Aturan |
|---|---|---|---|
| 1 | Detail film/fiksi dari ingatan | "istana pasir… sepeda roda tiga hangus" dari skenario, bukan layar (d01); "Hollywood membuangnya" (d01–d03); urutan Skynet terbalik (r3) | cek layar/naskah terverifikasi; kutipan kata per kata |
| 2 | Waktu relatif dan kronologi | "Maret tahun lalu", "Senin pagi" (r2); "Kemarau menyusul" padahal mendahului | tanggal mutlak; garis waktu; daftar H-1 |
| 3 | Kausalitas selundupan | gambar lumpur + keran + pusat data; "makin…makin" (Jevons); Maya "runtuh karena alam" | pisahkan urutan waktu; turunkan ke pola |
| 4 | Atribusi hilang setelah dipangkas | "kata BP Batam" terpotong → klaim jatuh ke narator (r3→r4, kritis 7→18) | cek atribusi setelah setiap potongan |
| 5 | Aktor terlalu spesifik | "Direkturnya"; "pemotong bukit PT X" | jabatan hanya bila pasti; klaim lokasi |
| 6 | Klaim ketiadaan mutlak | "tak pernah dibuka" (r5, r7) | tanggal + subjek pencari, atau "belum" |
| 7 | Kalke dan nada kantor | "Menurut bacaan saya", "sadar diri", "memfasilitasinya", "studi genom kuno" | ungkapan kolumnis Indonesia; "Hemat saya" |
| 8 | Tic titik dua dan label pembuka | 8 titik dua dalam 310 kata; "Kabar baik yang sungguhan:" | ≤5–6 per 300 kata; buang label |
| 9 | Paragraf seragam | 68–67–73 kata berturut (d01); 54/49/57/65 (d05) | panjang–sedang–pendek; variasi ≥0,35 |
| 10 | Kata yang mengecilkan warga | "Warga mengaku", "sudah bertanya" | kata kerja subjek: berseru, menghitung, berdiri |
| 11 | Angka menumpuk | ±15 angka dalam 297 kata (par. 15); "dataran negatif" 900 kata ±30 angka | satu angka per kalimat; ±12 per naskah |
| 12 | Proyeksi terbaca sebagai fakta | "sejak 2031" tanpa jangkar; kebutuhan 1.000 L/detik terbaca sebagai sedotan kota | "diproyeksikan", tahun dasar, sebut jenis angkanya |
| 13 | Lingkup angka | angka IEA (dunia) terbaca lokal; "dari tanah kita" (sebagian timah dari laut) | sebut lingkup |
| 14 | Kesetiaan kutipan | kutipan warga dipotong sehingga jatuh ke penutur lain | cocokkan string; potong di batas kalimat |
| 15 | Kata favorit berulang | "lalu" 9×, "tetapi" 10× | hitung frekuensi di akhir |
| 16 | Regresi | koreksi lama kembali di draf baru | daftar JANGAN-diubah + daftar koreksi, cek skrip |
| 17 | Puncak kertas | puncak emosi dipikul istilah ("keadilan distributif…") | wajah/tubuh dulu, istilah sesudahnya |
| 18 | Penjelasan sesudah pukulan | "jadi apa artinya bagi kita" | biarkan pukulan berdiri |
| 19 | Rumus baru | 12 aforisme; terlalu banyak paragraf satu kalimat | ≤4 aforisme, 3–4 paragraf satu kalimat |
| 20 | Kalimat sikap yang dipaksakan harfiah | "AI memang kebutuhan, tetapi harus diatur." bertahan karena ditulis di arahan sebagai aturan tetap | tunjukkan sikap lewat adegan; kalimat sikap ditulis dengan suara naskah |
| 21 | Ajakan yang bisa dibaca mobilisasi | "di gerbang" + "kita menggemakannya" (r5; sekali, paling serius) | cek apakah ajakan kolektif bisa dibaca sebagai pengerahan ke lokasi warga |
| 22 | Kredit media di badan membuka anonimitas | "kata seorang warga kepada *Mongabay*" + detail lokasi | kredit di surat pengantar/lampiran |
| 23 | Bingkai yang menyalahkan warga | "coba intip tempat sampah di dapur… Itulah wajah sampah Indonesia" (uji iterasi 1, PSEL); "matikan dulu pompanya" tanpa pemilik (rob); "tertibkan… warga yang terpaksa pindah" (RTH) | bingkai dipilih bersama pengguna (tahap 0b); uji kursi tertuduh di `bingkai.md` §4 |
| 24 | Penanda kaku | pembuka pertanyaan + deret tiga angka; "Mari berhitung"; "Di sini ironinya"; "Pertama… Keempat"; nama UU lengkap bernomor berulang (uji iterasi 1, RTH tanpa skill, dinilai "lebih kaku") | `periksa_naskah.py` memberi peringatan KAKU; tulis isinya, buang labelnya |
| 25 | Paragraf padat pasal | 138 kata berisi deret pasal dan angka (uji iterasi 1, PSEL) | pecah; terjemahkan pasal jadi akibat yang bisa dibayangkan; nomor ke lampiran |
| 26 | Sikap penulis diganti diam-diam saat merevisi | rekomendasi "anggaran pengadaan lahan" diganti "tagih dulu", lalu pembelian lahan disebut "mimpi" (uji iterasi 2, RTH) | daftar **isi yang dijaga** di brief; rekomendasi asli tetap di naskah; perubahan diajukan sebagai usulan di laporan |
| 27 | Opsi bingkai pelengkap | opsi B/C ditulis dengan risiko panjang dan argumen tipis sehingga A tampak satu-satunya pilihan (uji iterasi 2) | tiap opsi dibela dengan argumen terkuatnya dulu, baru risikonya |
