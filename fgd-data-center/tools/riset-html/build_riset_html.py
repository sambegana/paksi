"""Turn the regulation research notes (markdown) into module-style HTML pages, one page per note."""
import html
import re
import subprocess
import sys
from pathlib import Path

SCRATCH = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[2]  # fgd-data-center/
SRC = ROOT / 'riset' / 'brief'
OUT = ROOT / 'modul-brief'

PAGES = [
    ('R0', 'analisis-regulasi-negara.md', 'riset-r0-perbandingan-regulasi.html', 'Perbandingan', '24 yurisdiksi, tujuh dimensi',
     'Perbandingan Regulasi Pusat Data',
     'Sintesis dari empat riset kawasan: apa yang benar-benar diatur negara lain soal air, lahan, energi, limbah, dan beban kumulatif pusat data, apa yang gagal, dan apa artinya bagi framing daya dukung ekologis WALHI.'),
    ('R1', 'regulasi-eropa.md', 'riset-r1-regulasi-eropa.html', 'Eropa', 'UE, Belanda, Jerman, Irlandia',
     'Regulasi Pusat Data di Eropa',
     'Uni Eropa, Belanda, Jerman, dan Irlandia dibedah per dimensi daya dukung: dari zona larangan hyperscale dan urutan prioritas air saat kekeringan sampai putusan perencanaan yang menolak pusat data karena emisi.'),
    ('R2', 'regulasi-asia.md', 'riset-r2-regulasi-asia.html', 'Asia', 'Singapura, Malaysia, Tiongkok, Korea, Jepang',
     'Regulasi Pusat Data di Asia',
     'Singapura, Malaysia dan Johor, Tiongkok, Korea Selatan, dan Jepang: kuota kapasitas, larangan di wilayah dengan cadangan air kritis, target listrik hijau, serta celah yang sama di kelima negara.'),
    ('R3', 'regulasi-amerika.md', 'riset-r3-regulasi-amerika.html', 'Amerika', 'Chile, Uruguay, AS, Meksiko, Brasil',
     'Regulasi Pusat Data di Benua Amerika',
     'Chile, Uruguay, enam negara bagian AS, serta Meksiko dan Brasil: pengadilan yang membatalkan izin karena akuifer, prioritas air minum dalam konstitusi, dan tarif yang mengembalikan beban biaya ke pusat data.'),
    ('R4', 'regulasi-inggris-nordik.md', 'riset-r4-regulasi-inggris-nordik.html', 'Inggris & Nordik', 'Inggris, Norwegia, Swedia, Denmark, Finlandia',
     'Regulasi Pusat Data di Inggris dan Nordik',
     'Inggris, Norwegia, Swedia, Denmark, dan Finlandia: jalur cepat perizinan dan remnya, sambungan listrik berdasarkan manfaat publik, pencabutan keringanan pajak, dan kewajiban memanfaatkan panas buang.'),
]
LINK = {p[1]: p[2] for p in PAGES}

EXTRA_CSS = """<style>
.days{grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}
.days a{border-bottom:1px solid var(--line)}
.days a[aria-current="page"]{background:var(--soft);box-shadow:inset 0 -3px 0 var(--ink)}
.st.w{border-color:var(--warn);color:var(--warn)}
.legend{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;font-size:.88rem;color:var(--muted)}
section ul,section ol{padding-left:22px;display:flex;flex-direction:column;gap:6px;margin:0}
section p{margin:0}
td,th{min-width:120px}
hr{border:0;border-top:1px solid var(--line);margin:8px 0}
section,.note-skip,footer{overflow-wrap:anywhere}
section code{white-space:normal}
.note-skip{display:flex;flex-direction:column;gap:8px}
.note-skip ul{padding-left:20px;margin:0}
</style>
"""


def badges(h):
    h = re.sub(r'<strong>(terkonfirmasi[^<]{0,80})</strong>', r'<span class="st k">\1</span>', h)
    h = re.sub(r'<strong>(belum terverifikasi[^<]{0,80})</strong>', r'<span class="st w">\1</span>', h)
    h = re.sub(r'<strong>(pers(?:[\s/,;:][^<]{0,60})?)</strong>', r'<span class="st">\1</span>', h)
    return h


def links(h):
    def rep(m):
        name = m.group(1)
        if name in LINK:
            return f'<a href="{LINK[name]}">{html.escape(name.replace(".md", ""))}</a>'
        return m.group(0)
    return re.sub(r'<code>([\w\-]+\.md)</code>', rep, h)


def to_html(md_text):
    res = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none'], input=md_text.encode(), capture_output=True, check=True)
    h = res.stdout.decode()
    h = h.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
    return links(badges(h))


def sectionize(h):
    parts = re.split(r'(?=<h2[ >])', h)
    out = []
    for part in parts:
        if part.strip():
            out.append(f'<section>\n{part.strip()}\n</section>')
    return '\n\n'.join(out)


def head(title, desc):
    cmd = f'source ./headfn.sh && head {sh(title)} {sh(desc)}'
    return subprocess.run(['bash', '-c', cmd], cwd=SCRATCH, capture_output=True, check=True).stdout.decode()


def sh(s):
    return "'" + s.replace("'", "'\\''") + "'"


def build(page):
    code, src, out, short, scope, title, lead = page
    md = (SRC / src).read_text(encoding='utf-8')
    lines = md.split('\n')
    if lines[0].startswith('# '):
        lines = lines[1:]
    body = '\n'.join(lines)
    m = re.search(r'^## ', body, flags=re.M)
    intro, rest = (body[:m.start()], body[m.start():]) if m else ('', body)
    intro = re.sub(r'^---\s*$', '', intro, flags=re.M).strip()
    nav = '\n'.join(
        f'    <a href="{p[2]}"{" aria-current=\"page\"" if p[0] == code else ""}><span class="n">{p[0]}</span><b>{html.escape(p[3])}</b><span>{html.escape(p[4])}</span></a>'
        for p in PAGES)
    parts = [head(title, f'riset regulasi {code}: {scope}'), EXTRA_CSS, '<div class="wrap">', '<header>',
             f'  <span class="eyebrow">Riset regulasi {code} · Pengkampanye Urban &amp; Tata Ruang Berkeadilan</span>',
             f'  <h1>{html.escape(title)}</h1>',
             f'  <p class="lead">{html.escape(lead)}</p>',
             f'  <div class="meta"><span>Versi 1 · 2 Desember 2026</span><span>Cakupan: {html.escape(scope)}</span><span>Sumber: riset/brief/{src}</span></div>',
             '  <div class="legend"><span>Status klaim:</span><span class="st k">terkonfirmasi</span><span>teks primer dibaca</span><span class="st">pers</span><span>media atau firma hukum</span><span class="st w">belum terverifikasi</span><span>sumber tunggal atau bertentangan</span></div>',
             '  <nav class="days" aria-label="Seri riset regulasi">', nav, '  </nav>']
    if intro:
        parts.append(f'  <div class="note-skip">{to_html(intro)}</div>')
    parts += ['</header>', '', sectionize(to_html(rest)), '',
              f'<footer>Versi 1, 2 Desember 2026. Disusun dari riset dengan sumber primer sejauh bisa dibuka. Klaim berstatus pers atau belum terverifikasi jangan dikutip di brief atau surat resmi sebelum dicek ke teks aslinya. Berkas sumber: riset/brief/{src}.</footer>',
              '</div>']
    (OUT / out).write_text('\n'.join(parts) + '\n', encoding='utf-8')
    return out


if __name__ == '__main__':
    for p in PAGES:
        print('wrote', build(p))
    sys.exit(0)
