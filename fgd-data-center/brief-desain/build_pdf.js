// Designed PDF of the WALHI policy brief, rendered from HTML with Chromium (fixed layout on every device).
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const dir = __dirname;
const md = fs.readFileSync(path.join(dir, process.argv[3] || 'brief.md'), 'utf8');
const logo = 'data:image/webp;base64,' + fs.readFileSync(path.join(dir, 'logo.webp')).toString('base64');
const outName = process.argv[2] || 'Policy-Brief-WALHI-Pusat-Data.pdf';

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
function inline(t) {
  t = esc(t.replace(/\\\[/g, '[').replace(/\\\]/g, ']'));
  t = t.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>');
  t = t.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  t = t.replace(/\*(.+?)\*/g, '<em>$1</em>');
  return t;
}
const row = (l) => l.trim().replace(/^\||\|$/g, '').split('|').map((s) => s.trim());

const lines = md.split('\n');
const find = (pred, from = 0) => { for (let k = from; k < lines.length; k++) if (pred(lines[k].trim())) return k; return -1; };
const title = lines[find((l) => l.startsWith('# '))].trim().slice(2);
const deck = lines[find((l) => l.startsWith('**Masukan WALHI'))].trim();
const lead = lines[find((l) => l.startsWith('Pada 5 Oktober'))].trim();
const iLead = find((l) => l.startsWith('Pada 5 Oktober'));
const ringkasan = lines[find((l) => l.length > 0 && !l.startsWith('#') && !l.startsWith('Pada 5 Oktober'), iLead + 1)].trim();
let pesan = lines[find((l) => l.startsWith('**Pesan utama'))].trim()
  .replace(/^\*\*Pesan utama:\s*/, '**').replace(/\*\* \*\*/g, ' ').replace(/^\*\*(\w)/, (m, c) => '**' + c.toUpperCase());
const iUntuk = find((l) => l.startsWith('Untuk itu,') || l === '**Rekomendasi utama**');
const untuk = lines[iUntuk].trim().startsWith('Untuk itu,') ? lines[iUntuk].trim() : '';
const sideLabel = untuk ? 'YANG DIMINTA WALHI' : 'REKOMENDASI UTAMA';
const pillars = []; for (let k = iUntuk + 1; pillars.length < 3; k++) if (/^\d\. /.test(lines[k])) pillars.push(lines[k].replace(/^\d\. /, '').trim());

// ---------- body blocks ----------
// Each block is either {kind:'cols', html} (flows in two columns) or {kind:'full', html} (spans the page).
const blocks = []; let buf = [];
const flush = () => { if (buf.length) { blocks.push({ kind: 'cols', html: buf.join('\n') }); buf = []; } };
let i = find((l) => l.startsWith('## ') && l !== '## Ringkasan', iUntuk);
let tableN = 0, inList = false, inItem = false, inRefs = false;
const closeList = () => { if (inItem) { buf.push('</li>'); inItem = false; } if (inList) { buf.push('</ol>'); inList = false; } };
while (i < lines.length) {
  const raw = lines[i], l = raw.trim();
  if (!l) { i++; continue; }
  if (l.startsWith('## ')) {
    closeList();
    const h = l.slice(3);
    if (h.startsWith('Tiga Pilihan')) { flush(); blocks.push({ kind: 'full', html: `<h2>${inline(h)}</h2>` }); }
    else buf.push(`<h2>${inline(h)}</h2>`);
    i++; continue;
  }
  if (/^Tabel \d\./.test(l)) {
    closeList(); tableN++; const cap = l; i++;
    const rows = [];
    while (i < lines.length) { const t = lines[i].trim(); if (t.startsWith('|')) { if (!/^\|\s*-/.test(t)) rows.push(row(t)); i++; } else if (!t && !rows.length) i++; else break; }
    let j = i; while (j < lines.length && !lines[j].trim()) j++;
    let src = ''; if (lines[j] && lines[j].trim().startsWith('*Sumber:')) { src = lines[j].trim(); i = j + 1; }
    const cls = tableN === 1 ? 't1' : 't2';
    const head = rows[0].map((c) => `<th>${inline(c)}</th>`).join('');
    const body = rows.slice(1).map((r) => `<tr class="${r[0].startsWith('**') ? 'hl' : ''}">${r.map((c) => `<td>${inline(c)}</td>`).join('')}</tr>`).join('');
    const html = `<figure class="tbl ${cls}"><figcaption>${inline(cap)}</figcaption><table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table>${src ? `<p class="src">${inline(src)}</p>` : ''}</figure>`;
    // Table 2 sits right under its full-width heading; Table 1 breaks the column flow.
    if (tableN === 2) blocks[blocks.length - 1].html += html; else { flush(); blocks.push({ kind: 'full', html }); }
    continue;
  }
  if (/^\d\. /.test(l)) {
    if (inItem) buf.push('</li>');
    if (!inList) { buf.push('<ol class="rek">'); inList = true; }
    buf.push(`<li><p class="item">${inline(l.replace(/^\d\. /, ''))}</p>`); inItem = true; i++; continue;
  }
  if (raw.startsWith('   ') && inItem) { buf.push(`<p>${inline(l)}</p>`); i++; continue; }
  closeList();
  if (l.startsWith('**Catatan metode')) { flush(); blocks.push({ kind: 'rule', html: '' }); buf.push(`<p class="metode">${inline(l)}</p>`); i++; continue; }
  if (l === '**Rujukan**') { inRefs = true; buf.push('<h3>Rujukan</h3>'); i++; continue; }
  if (l === '**Tentang WALHI**') { inRefs = false; flush(); buf.push('<h3>Tentang WALHI</h3>'); i++; continue; }
  if (inRefs) { buf.push(`<p class="ref">${inline(l)}</p>`); i++; continue; }
  buf.push(`<p>${inline(l)}</p>`); i++;
}
closeList(); flush();
// Merge the trailing "Tentang WALHI" block into a boxed full-width block.
const last = blocks.pop(); blocks.push({ kind: 'about', html: last.html });

const bodyHtml = blocks.map((b) => {
  if (b.kind === 'cols') return `<section class="cols">${b.html}</section>`;
  if (b.kind === 'rule') return '<hr class="rule">';
  if (b.kind === 'about') return `<section class="about"><img src="${logo}" alt="Logo WALHI"><div>${b.html}</div></section>`;
  return `<section class="full">${b.html}</section>`;
}).join('\n');

const html = `<!doctype html><html lang="id"><head><meta charset="utf-8"><title>${esc(title)}</title><style>
@page { size: A4; margin: 16mm 17mm 18mm 17mm; }
:root { --brand:#1BA84B; --ink:#137A37; --tint:#EAF6EE; --grey:#555; --rule:#C9DCCD; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin:0; font-family: Carlito, Calibri, sans-serif; font-size: 10pt; line-height: 1.32; color:#1a1a1a; }
p { margin: 0 0 5pt; orphans: 3; widows: 3; hyphens: manual; }
a { color: var(--ink); text-decoration: none; }
strong { font-weight: 700; }
h2 { font-size: 12.5pt; color: var(--ink); margin: 10pt 0 5pt; padding-bottom: 2pt; border-bottom: 1.5pt solid var(--brand); break-after: avoid; line-height: 1.2; }
h3 { font-size: 10pt; color: var(--ink); margin: 8pt 0 3pt; break-after: avoid; }
/* masthead */
.mast { display:flex; justify-content:space-between; align-items:flex-end; padding-bottom: 6pt; border-bottom: 3pt solid var(--brand); }
.mast img { height: 21mm; }
.mast .lab { text-align:right; }
.mast .lab b { display:block; color: var(--ink); letter-spacing: .18em; font-size: 12.5pt; }
.mast .lab span { color: var(--grey); font-size: 9pt; }
h1 { font-size: 21pt; line-height: 1.12; margin: 12pt 0 6pt; color:#111; }
.deck { font-size: 11pt; color: var(--grey); margin: 0 0 12pt; }
.deck strong { color:#333; }
/* page-1 grid */
.p1 { display:grid; grid-template-columns: 62mm 1fr; gap: 6mm; align-items:start; }
aside { background: var(--tint); border-top: 3pt solid var(--brand); padding: 9pt 10pt 6pt; font-size: 8.6pt; line-height: 1.28; }
aside .k { font-size: 8pt; font-weight:700; letter-spacing: .14em; color: var(--ink); margin: 0 0 4pt; }
aside .pesan { font-size: 10.2pt; font-weight:700; line-height: 1.25; margin-bottom: 9pt; }
aside ol { margin: 4pt 0 0; padding-left: 13pt; }
aside li { margin-bottom: 5pt; }
aside li::marker { color: var(--ink); font-weight:700; }
.p1 main p.lead::first-letter { font-size: 26pt; float:left; line-height: .9; padding: 2pt 3pt 0 0; color: var(--ink); font-weight:700; }
.p1 main h2 { margin-top: 8pt; } .p1 main h2.ring { margin-top: 0; }
.stats { display:grid; grid-template-columns: 1fr 1fr; gap: 3mm; margin-top: 8pt; }
.stats div { background: var(--tint); border-top: 2pt solid var(--brand); padding: 5pt 7pt 6pt; }
.stats b { display:block; font-size: 17pt; line-height: 1.05; color: var(--ink); }
.stats span { font-size: 8pt; color:#333; line-height: 1.2; display:block; margin-top: 2pt; }
.stats-k { font-size: 8pt; font-weight:700; letter-spacing:.14em; color: var(--ink); margin: 10pt 0 0; }
/* flowing body */
.cols { column-count: 2; column-gap: 7mm; }
.cols > h2:first-child { margin-top: 2pt; }
.full { break-inside: auto; }
.first-body { break-before: page; }
figure.tbl { margin: 8pt 0 10pt; break-inside: avoid; }
figcaption { font-weight:700; color: var(--ink); font-size: 9pt; margin-bottom: 3pt; }
table { width:100%; border-collapse: collapse; font-size: 8.4pt; line-height: 1.25; }
th { background: var(--ink); color:#fff; text-align:left; padding: 4pt 5pt; font-weight:700; }
td { padding: 4pt 5pt; border-bottom: .6pt solid var(--rule); vertical-align: top; }
tbody tr:last-child td { border-bottom: 1.5pt solid var(--brand); }
tr.hl td { background: var(--tint); }
.t1 th:nth-child(1), .t1 td:nth-child(1) { width: 20%; } .t1 th:nth-child(2), .t1 td:nth-child(2) { width: 38%; }
.t2 th:nth-child(1), .t2 td:nth-child(1) { width: 30%; }
.src { font-size: 7.6pt; color: var(--grey); margin-top: 3pt; font-style: italic; }
ol.rek { padding-left: 14pt; margin: 4pt 0 0; }
ol.rek > li { margin-bottom: 4pt; }
ol.rek > li::marker { color: var(--ink); font-weight: 700; }
ol.rek p.item { color: var(--ink); break-after: avoid; }
.rule { border: 0; border-top: 1pt solid var(--brand); margin: 12pt 0 6pt; }
.metode { font-size: 8.4pt; color: var(--grey); line-height: 1.28; }
.ref { font-size: 7.8pt; line-height: 1.25; padding-left: 10pt; text-indent: -10pt; margin-bottom: 2.5pt; break-inside: avoid; }
.about { display:flex; gap: 6mm; align-items:center; margin-top: 10pt; padding: 8pt 10pt; background: var(--tint); border-top: 2pt solid var(--brand); break-inside: avoid; }
.about img { height: 13mm; }
.about h3 { margin-top: 0; }
.about p { margin: 0 0 2pt; }
</style></head><body>
<header class="mast"><img src="${logo}" alt="Logo WALHI (Wahana Lingkungan Hidup Indonesia)"><div class="lab"><b>POLICY BRIEF</b><span>Desember 2026</span></div></header>
<h1>${inline(title)}</h1>
<p class="deck">${inline(deck)}</p>
<div class="p1">
  <aside>
    <p class="k">PESAN UTAMA</p>
    <p class="pesan">${inline(pesan)}</p>
    <p class="k">${sideLabel}</p>
    ${untuk ? `<p>${inline(untuk)}</p>` : ''}
    <ol>${pillars.map((p) => `<li>${inline(p)}</li>`).join('')}</ol>
  </aside>
  <main><h2 class="ring">Ringkasan</h2><p class="lead">${inline(lead)}</p><p>${inline(ringkasan)}</p>
    <p class="stats-k">ANGKA KUNCI</p>
    <div class="stats">
      <div><b>80 l/detik</b><span>sisa air waduk bagi kota Batam (BP Batam)</span></div>
      <div><b>1.000 l/detik</b><span>perkiraan kebutuhan air pusat data yang direncanakan di Batam</span></div>
      <div><b>1,5–2,1 juta t CO₂</b><span>perkiraan emisi per tahun sembilan pusat data di Nongsa pada kapasitas penuh (hitungan WALHI)</span></div>
      <div><b>Rp8 triliun</b><span>subsidi listrik ke pusat data tahun ini, menurut Dirut PLN</span></div>
    </div>
    </div></main>
</div>
<div class="first-body">${bodyHtml}</div>
</body></html>`;
fs.writeFileSync(path.join(dir, 'brief.html'), html);

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(html, { waitUntil: 'load' });
  await page.pdf({
    path: path.join(dir, outName), format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: `<div style="width:100%;font-family:Carlito,sans-serif;font-size:7.5pt;color:#555;padding:0 17mm;text-align:right;">Policy Brief WALHI · Desember 2026 · <b><span class="pageNumber"></span></b></div>`,
  });
  await browser.close();
  console.log('wrote', outName);
})();
