#!/usr/bin/env python3
"""Pemeriksaan mekanis naskah opini/esai berbahasa Indonesia.

Pakai:  python3 periksa_naskah.py NASKAH.md [--batas 1300] [--kunci DAFTAR.txt] [--json]

--kunci: berkas berisi satu frasa per baris yang WAJIB tetap ada di naskah (daftar
kalimat JANGAN-diubah dari penjaga suara dan koreksi fakta). Frasa yang hilang dilaporkan
sebagai regresi.

Bila naskah memuat penanda <!-- ISI MULAI --> dan <!-- ISI SELESAI -->, hanya teks
di antaranya yang dihitung (judul, dek, dan lampiran diabaikan). Tanpa penanda,
seluruh berkas dihitung kecuali baris judul (#) dan bagian setelah "## Lampiran".

Yang diukur (semuanya heuristik; angka ini alat bantu, bukan hakim):
- jumlah kata isi dan sisa terhadap batas;
- panjang tiap paragraf, sebaran, dan keseragaman (paragraf yang seragam = gejala "robot");
- kalimat pukulan (1-6 kata) dan jaraknya;
- jumlah angka besaran (anggaran ±12 untuk opini ±1.200 kata);
- kata rawan/kalke dan pola mesin (daftar di bawah);
- paragraf yang dibuka dengan kata sama berturut-turut;
- titik dua per 300 kata, paragraf satu kalimat, dan kata favorit yang berulang.
"""
import json
import re
import statistics
import sys

PENANDA_MULAI = "<!-- ISI MULAI -->"
PENANDA_SELESAI = "<!-- ISI SELESAI -->"

KATA_RAWAN = {
    r"\bdi mana\b(?!\s*\?)": "kalke 'di mana' sebagai penghubung (pakai 'tempat', 'yang', atau susun ulang); abaikan bila kata tanya",
    r"\byang mana\b": "kalke 'yang mana'",
    r"\bdaripada\b(?!\s+(?:\w+\s+){0,3}(?:lebih|kurang))": "'daripada' di luar perbandingan",
    r"\bmelakukan (?:pengecekan|pengawasan|pemeriksaan|penanganan|evaluasi|kajian)\b": "nominalisasi 'melakukan X-an' (pakai kata kerja langsung)",
    r"\badalah merupakan\b": "pleonasme 'adalah merupakan'",
    r"\bsangat \w+ sekali\b": "pleonasme 'sangat … sekali'",
    r"\bdi tahun\b": "'di tahun' (pakai 'pada')",
    r"\bmemainkan peran\b": "metafora Inggris mati 'memainkan peran'",
    r"\bdi era\b": "pembuka klise 'di era …'",
    r"\bdalam rangka\b": "birokratis 'dalam rangka'",
    r"\bterkait\b": "'terkait' (sering bisa diganti 'tentang/mengenai'; saran gaya)",
    r"\bberdasarkan pada\b": "'berdasarkan pada' (cukup 'berdasarkan')",
    r"\bdata center\b": "pakai 'pusat data' kecuali dalam kutipan",
    r"\bkebijaksanaan\b": "'kebijaksanaan' untuk policy (pakai 'kebijakan')",
    r"\bsudah terlambat\b": "fatalisme 'sudah terlambat' (lawan EPPM)",
    r"\bkita semua (?:rakus|boros|bersalah)\b": "norma deskriptif bumerang / menyalahkan pembaca",
}

POLA_MESIN = {
    r"\bbukan (?:hanya |sekadar |cuma )?[^.;:]{1,60}?, (?:melainkan|tetapi juga|tapi juga)\b": "pola 'bukan X, melainkan Y' (batasi ≤2 per naskah)",
    r"\bpenting untuk dicatat\b": "frasa mesin 'penting untuk dicatat'",
    r"\bperlu digarisbawahi\b": "frasa mesin 'perlu digarisbawahi'",
    r"\bpada akhirnya\b": "penutup klise 'pada akhirnya'",
    r"\btidak dapat dipungkiri\b": "klise 'tidak dapat dipungkiri'",
    r"\bseiring dengan\b": "klise 'seiring dengan'",
    r"\bmari kita\b": "ajakan 'mari kita' (sering menggurui)",
}

BULAN = "Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember"

# Penanda "kaku" dari uji iterasi 1 (naskah yang pengguna nilai "lebih kaku", 4 Des 2026).
LABEL_PEMBUKA = re.compile(
    r"(?:^|(?<=[.!?] ))(?:Di sini(?:lah)? ironinya|Kabar baik(?:nya)?(?: yang sungguhan)?[,:]|Mari (?:kita )?berhitung|"
    r"(?:Karena itu|Untuk itu|Maka), (?:ada )?(?:dua|tiga|empat|lima|beberapa) (?:hal|langkah|tuntutan)|"
    r"Pelajaran(?: yang)? (?:saya tarik|bisa dipetik)|Tulisan ini (?:bukan|tidak|ingin|hendak)|"
    r"Ada (?:dua|tiga|empat|lima) (?:hal|alasan|masalah)(?: yang)?)", re.I)
DAFTAR_BERNOMOR = re.compile(r"^(?:Pertama|Kedua|Ketiga|Keempat|Kelima)\b", re.I)
NAMA_ATURAN_LENGKAP = re.compile(
    r"\b(?:Undang-Undang|Peraturan (?:Pemerintah|Presiden|Menteri|Daerah|Gubernur)|Surat Keputusan|Keputusan Gubernur)"
    r"(?: [A-Z][\w.]*){0,3} Nomor \d+")

ANGKA = re.compile(r"(?<![\w/])(?:Rp\s?)?\d[\d.,]*\s?(?:persen|%|juta|miliar|triliun|ribu|MW|GW|TWh|L/detik|liter|ton|ha|km|°C)?", re.I)


def ambil_isi(teks):
    if PENANDA_MULAI in teks and PENANDA_SELESAI in teks:
        return teks.split(PENANDA_MULAI, 1)[1].split(PENANDA_SELESAI, 1)[0]
    potong = re.split(r"^##\s+Lampiran", teks, flags=re.M)[0]
    return "\n".join(b for b in potong.splitlines() if not b.lstrip().startswith("#"))


def paragraf(isi):
    blok = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", isi)]
    return [p for p in blok if p and not p.startswith("<!--")]


def kata(s):
    return re.findall(r"[\w’'*-]+", s)


def kalimat(p):
    return [k.strip() for k in re.split(r"(?<=[.!?…])\s+(?=[\"“A-Z0-9*])", p) if k.strip()]


def angka_besaran(isi):
    hasil = []
    for m in ANGKA.finditer(isi):
        t = m.group(0).strip().rstrip(".,;:")
        digit = re.sub(r"\D", "", t)
        if not digit:
            continue
        # Abaikan tahun polos dan tanggal kecil tanpa satuan.
        if re.fullmatch(r"(1[5-9]|20)\d\d", t) or (len(digit) <= 2 and not re.search(r"[a-z%°]", t, re.I)):
            continue
        hasil.append(t)
    return hasil


KATA_FAVORIT = ["lalu", "tetapi", "namun", "juga", "pun", "saja", "bahkan", "memang", "justru", "sebenarnya", "tentu"]


def periksa(teks, batas=None, kunci=None):
    isi = ambil_isi(teks)
    pars = paragraf(isi)
    panjang = [len(kata(p)) for p in pars]
    total = sum(panjang)
    rendah = isi.lower()

    pukulan = []
    posisi = 0
    for p in pars:
        for k in kalimat(p):
            n = len(kata(k))
            if 1 <= n <= 6:
                pukulan.append((posisi, k))
            posisi += n
    jarak = [b[0] - a[0] for a, b in zip(pukulan, pukulan[1:])]

    pembuka = [kata(p)[0].lower() if kata(p) else "" for p in pars]
    pembuka_ulang = [(i + 1, w) for i, w in enumerate(pembuka[1:], 1) if w and w == pembuka[i - 1]]

    temuan = []
    for pola, ket in {**KATA_RAWAN, **POLA_MESIN}.items():
        n = len(re.findall(pola, rendah))
        if n:
            temuan.append({"pola": ket, "jumlah": n})

    titik_dua = isi.count(":")
    satu_kalimat = sum(1 for p in pars if len(kalimat(p)) == 1)
    frek = {w: len(re.findall(r"\b" + w + r"\b", rendah)) for w in KATA_FAVORIT}
    favorit = {w: n for w, n in sorted(frek.items(), key=lambda x: -x[1]) if n > max(6, total / 150)}
    hilang = []
    if kunci:
        norm = re.sub(r"\s+", " ", isi)
        hilang = [k for k in kunci if re.sub(r"\s+", " ", k) not in norm]

    sd = statistics.pstdev(panjang) if len(panjang) > 1 else 0
    rata = statistics.mean(panjang) if panjang else 0
    kv = sd / rata if rata else 0
    angka = angka_besaran(isi)

    # Penanda kaku
    label = [m.group(0) for m in LABEL_PEMBUKA.finditer(isi)]
    bernomor = sum(1 for p in pars if DAFTAR_BERNOMOR.match(p))
    aturan_lengkap = NAMA_ATURAN_LENGKAP.findall(isi)
    p1 = pars[0] if pars else ""
    k1 = kalimat(p1)[0] if p1 else ""
    pembuka_tanya = k1.rstrip().endswith("?")
    pembuka_bertanggal = bool(re.match(rf"^(?:Pada |Sejak |Hari ini, )?(?:\w+, )?\d{{1,2}} (?:{BULAN})\b|^(?:Pada )?(?:awal |akhir |pertengahan )?(?:{BULAN}) (?:lalu|\d{{4}})", k1))
    pembuka_angka = len(angka_besaran(p1)) >= 3
    padat = [i + 1 for i, p in enumerate(pars) if len(kata(p)) > 110 and (len(angka_besaran(p)) >= 3 or len(re.findall(r"\bPasal\b", p)) >= 2)]

    peringatan = []
    if batas and total > batas:
        peringatan.append(f"Melewati batas: {total} > {batas} kata")
    if kv < 0.35 and len(panjang) >= 6:
        peringatan.append(f"Paragraf terlalu seragam (koefisien variasi {kv:.2f}; naskah 'robot' yang ditolak pengguna 0,31, naskah final yang disukai 0,41): campur paragraf panjang yang melukis/menjelaskan dengan paragraf sangat pendek yang memukul")
    pendek = [n for n in panjang if n <= 15]
    if len(panjang) >= 8 and not pendek:
        peringatan.append("Tidak ada paragraf sangat pendek (≤15 kata): tak ada jeda yang memukul atau membalik arah")
    if panjang and max(panjang) < 70 and total > 700:
        peringatan.append("Tidak ada paragraf panjang (≥70 kata): naskah mungkin patah-patah, tak ada ruang menjelaskan atau melukis")
    if not pukulan:
        peringatan.append("Tidak ada kalimat pukulan 1-6 kata")
    elif jarak and max(jarak) > 400:
        peringatan.append(f"Ada rentang {max(jarak)} kata tanpa kalimat pukulan (sasaran: satu tiap ±150-250 kata)")
    if len(pukulan) > max(4, total / 40):
        peringatan.append("Kalimat pukulan sangat banyak: periksa apakah tiap pukulan lahir dari kalimat panjang sebelumnya; pukulan yang berdiri sendiri terdengar patah-patah")
    if total and len(angka) > max(12, total / 90):
        peringatan.append(f"{len(angka)} angka besaran; anggaran opini ±12 per 1.200 kata. Pilih angka yang memikul argumen, sisanya ke lampiran/versi panjang")

    if total and titik_dua / max(total, 1) * 300 > 6:
        peringatan.append(f"{titik_dua} titik dua ({titik_dua / total * 300:.1f} per 300 kata; naskah final yang disukai 5,3; draf yang dinilai bernada laporan 7,7): ganti sebagian dengan kalimat utuh")
    if satu_kalimat > max(5, total / 250):
        peringatan.append(f"{satu_kalimat} paragraf satu kalimat: bisa menjadi rumus baru (takaran 3–4 per ±1.200 kata)")
    for w, n in favorit.items():
        peringatan.append(f"Kata '{w}' muncul {n}×: periksa apakah menjadi tic")
    if label:
        peringatan.append("KAKU: label yang mengumumkan isi (" + "; ".join(sorted(set(label))) + "): buang labelnya, langsung tulis isinya")
    if bernomor >= 2:
        peringatan.append(f"KAKU: {bernomor} paragraf berpembuka Pertama/Kedua/Ketiga: itu bentuk policy brief. Jalin tuntutan dalam satu-dua paragraf yang bercerita, atau beri tiap tuntutan alamat dan gambar")
    if len(aturan_lengkap) >= 2:  # sebutan lengkap pertama lazim di koran; yang kedua dst. membuat kaku
        peringatan.append(f"KAKU: {len(aturan_lengkap)} nama peraturan lengkap bernomor di badan ('{aturan_lengkap[0]}…'): cukup sekali; selebihnya nama pendek (UU Penataan Ruang), nomor ke lampiran")
    if pembuka_tanya or pembuka_angka:
        peringatan.append("KAKU: pembuka berupa " + ("pertanyaan" if pembuka_tanya else "") + (" dan " if pembuka_tanya and pembuka_angka else "") + ("deret angka" if pembuka_angka else "") + ": mulai dari adegan yang bisa dilihat dan membuktikan sesuatu")
    if pembuka_bertanggal:
        peringatan.append("KAKU: kalimat pertama dibuka dengan tanggal seperti lede berita: taruh pembaca di tempat kejadian dulu, tanggal menyusul")
    if padat:
        peringatan.append(f"KAKU: paragraf {padat} panjang dan padat angka/pasal: pecah, terjemahkan pasal jadi akibat yang bisa dibayangkan, rincian ke lampiran")
    for k in hilang:
        peringatan.append(f"REGRESI: frasa kunci hilang/berubah: {k}")

    return {
        "jumlah_kata_isi": total,
        "batas": batas,
        "sisa": (batas - total) if batas else None,
        "jumlah_paragraf": len(pars),
        "panjang_paragraf": panjang,
        "panjang_min_maks_rata_median": [min(panjang or [0]), max(panjang or [0]), round(rata, 1), statistics.median(panjang) if panjang else 0],
        "koefisien_variasi_paragraf": round(kv, 2),
        "kalimat_pukulan": [k for _, k in pukulan],
        "jarak_antar_pukulan_kata": jarak,
        "angka_besaran": angka,
        "paragraf_berpembuka_sama_berturut": pembuka_ulang,
        "kata_rawan_dan_pola_mesin": temuan,
        "titik_dua": titik_dua,
        "paragraf_satu_kalimat": satu_kalimat,
        "kata_favorit": favorit,
        "frasa_kunci_hilang": hilang,
        "penanda_kaku": {"label": label, "paragraf_bernomor": bernomor, "nama_aturan_lengkap": aturan_lengkap,
                         "pembuka_tanya": pembuka_tanya, "pembuka_bertanggal": pembuka_bertanggal,
                         "pembuka_deret_angka": pembuka_angka, "paragraf_padat": padat},
        "peringatan": peringatan,
    }


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    jalur = sys.argv[1]
    batas = None
    if "--batas" in sys.argv:
        batas = int(sys.argv[sys.argv.index("--batas") + 1])
    kunci = None
    if "--kunci" in sys.argv:
        with open(sys.argv[sys.argv.index("--kunci") + 1], encoding="utf-8") as f:
            kunci = [b.strip() for b in f if b.strip() and not b.startswith("#")]
    with open(jalur, encoding="utf-8") as f:
        hasil = periksa(f.read(), batas, kunci)
    if "--json" in sys.argv:
        print(json.dumps(hasil, ensure_ascii=False, indent=2))
        return
    print(f"Kata isi: {hasil['jumlah_kata_isi']}" + (f" / batas {batas} (sisa {hasil['sisa']})" if batas else ""))
    print(f"Paragraf: {hasil['jumlah_paragraf']} · panjang min/maks/rata/median: {hasil['panjang_min_maks_rata_median']} · variasi {hasil['koefisien_variasi_paragraf']}")
    print("Panjang per paragraf: " + " ".join(map(str, hasil["panjang_paragraf"])))
    print(f"Kalimat pukulan ({len(hasil['kalimat_pukulan'])}): " + " | ".join(hasil["kalimat_pukulan"]))
    print(f"Angka besaran ({len(hasil['angka_besaran'])}): " + ", ".join(hasil["angka_besaran"]))
    print(f"Titik dua: {hasil['titik_dua']} · paragraf satu kalimat: {hasil['paragraf_satu_kalimat']}")
    if hasil["paragraf_berpembuka_sama_berturut"]:
        print("Paragraf berturut dengan kata pembuka sama: " + str(hasil["paragraf_berpembuka_sama_berturut"]))
    for t in hasil["kata_rawan_dan_pola_mesin"]:
        print(f"  ! {t['pola']} ×{t['jumlah']}")
    for p in hasil["peringatan"]:
        print(f"PERINGATAN: {p}")
    if not hasil["peringatan"]:
        print("Tidak ada peringatan mekanis. Tetap baca dengan telinga: alat ini tidak bisa mendengar suara.")


if __name__ == "__main__":
    main()
