# Desain policy brief WALHI (pusat data)

Isi brief diambil dari tab "Brief 4 Halaman" di Claude Doc lalu diekspor sebagai `brief.md`.

- `node build_pdf.js` membuat `Policy-Brief-WALHI-Pusat-Data.pdf`: versi desain dua kolom untuk dikirim atau dicetak (HTML lewat Chromium, tampilannya terkunci).
- `node build3.js` membuat `Policy-Brief-WALHI-Pusat-Data.docx`: versi Word satu kolom untuk disunting, tanpa pemisah bagian supaya stabil di Word, Pages, dan LibreOffice.

Setiap kali isi brief berubah, ekspor ulang `brief.md` dari Claude Doc, lalu jalankan kedua skrip. Logo (`logo.webp`, `logo.png`) sebaiknya diganti file resmi beresolusi tinggi untuk cetak.
