// Designed WALHI policy brief: logo masthead, IIED-style sidebar on page 1, two-column body.
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ExternalHyperlink, Table, TableRow, TableCell, ImageRun,
  WidthType, ShadingType, AlignmentType, LevelFormat, SectionType, Footer, PageNumber,
  BorderStyle, TableLayoutType, VerticalAlign,
} = require('docx');

const dir = __dirname;
const md = fs.readFileSync(path.join(dir, process.argv[3] || 'brief.md'), 'utf8');
const logo = fs.readFileSync(path.join(dir, 'logo.png'));
const outName = process.argv[2] || 'Policy-Brief-WALHI-Pusat-Data.docx';

// ---------- design tokens (from the WALHI logo) ----------
const FONT = 'Calibri';
const BRAND = '1BA84B';     // logo green, for bars and accents
const INK_GREEN = '137A37'; // darker green for text (contrast on white)
const TINT = 'EAF6EE';      // sidebar fill
const GREY = '555555';
const BODY = 20, SMALL = 17, REF = 16;
const PAGE_W = 11906, PAGE_H = 16838, MARGIN = 1134;
const TEXT_W = PAGE_W - 2 * MARGIN;
const COL_GAP = 454;
const NONE = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const NO_BORDERS = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };

function inline(text, base = {}) {
  text = text.replace(/\\\[/g, '[').replace(/\\\]/g, ']');
  const out = []; const re = /(\*\*(.+?)\*\*)|(\*(.+?)\*)|(\[([^\]]+)\]\(([^)]+)\))/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    if (m[1]) out.push(...inline(m[2], { ...base, bold: true }));
    else if (m[3]) out.push(...inline(m[4], { ...base, italics: true }));
    else if (m[5]) out.push(new ExternalHyperlink({ link: m[7], children: [new TextRun({ text: m[6], font: FONT, ...base, color: INK_GREEN })] }));
    last = re.lastIndex;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const P = (text, opts = {}, base = {}) => new Paragraph({ children: inline(text, { size: BODY, ...base }), spacing: { after: 80, line: 246 }, ...opts });
const heading = (text) => new Paragraph({
  children: [new TextRun({ text, bold: true, color: INK_GREEN, size: 24, font: FONT })],
  spacing: { before: 200, after: 80 }, keepNext: true, keepLines: true,
  border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: BRAND, space: 2 } },
});

// ---------- numbering ----------
const numberingConfigs = []; let listN = 0;
const newList = (color = INK_GREEN) => {
  listN += 1;
  numberingConfigs.push({ reference: `l${listN}`, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 300, hanging: 300 } }, run: { bold: true, color } } }] });
  return `l${listN}`;
};

// ---------- data table ----------
function dataTable(rows, widths, source) {
  return new Table({
    width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths, layout: TableLayoutType.FIXED,
    borders: { top: NONE, left: NONE, right: NONE, bottom: { style: BorderStyle.SINGLE, size: 8, color: BRAND },
      insideHorizontal: { style: BorderStyle.SINGLE, size: 4, color: 'C9DCCD' }, insideVertical: NONE },
    rows: rows.map((cells, r) => new TableRow({ tableHeader: r === 0, cantSplit: true,
      children: cells.map((c, i) => new TableCell({
        width: { size: widths[i], type: WidthType.DXA }, margins: { top: 60, bottom: 60, left: 90, right: 90 },
        shading: r === 0 ? { fill: INK_GREEN, type: ShadingType.CLEAR, color: 'auto' }
          : (c.startsWith('**') ? { fill: TINT, type: ShadingType.CLEAR, color: 'auto' } : undefined),
        children: [new Paragraph({ children: inline(c, { size: SMALL, ...(r === 0 ? { bold: true, color: 'FFFFFF' } : {}) }), spacing: { after: 0, line: 240 } })],
      })) })).concat(source ? [new TableRow({ cantSplit: true, children: [new TableCell({
        columnSpan: widths.length, width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
        borders: { top: { style: BorderStyle.SINGLE, size: 8, color: BRAND }, bottom: NONE, left: NONE, right: NONE },
        margins: { top: 60, bottom: 0, left: 0, right: 0 },
        children: [new Paragraph({ spacing: { after: 0, line: 228 }, children: inline(source, { size: REF, color: GREY }) })] })] })] : []),
  });
}
const parseRow = (l) => l.trim().replace(/^\||\|$/g, '').split('|').map((s) => s.trim());

// ---------- pull the page-1 pieces out of the markdown ----------
const lines = md.split('\n');
const find = (pred, from = 0) => { for (let k = from; k < lines.length; k++) if (pred(lines[k].trim())) return k; return -1; };
const title = lines[find((l) => l.startsWith('# '))].trim().slice(2);
const deck = lines[find((l) => l.startsWith('**Masukan WALHI'))].trim();
const lead = lines[find((l) => l.startsWith('Pada 5 Oktober'))].trim();
const iRing = find((l) => l === '## Ringkasan');
// Ringkasan = the first paragraph after the lead that is neither the lead nor a heading (works with the heading above or below the lead).
const iLead = find((l) => l.startsWith('Pada 5 Oktober'));
const ringkasan = lines[find((l) => l.length > 0 && !l.startsWith('#') && !l.startsWith('Pada 5 Oktober'), iLead + 1)].trim();
const pesan = lines[find((l) => l.startsWith('**Pesan utama'))].trim();
const iUntuk = find((l) => l.startsWith('Untuk itu,') || l === '**Rekomendasi utama**');
const untuk = lines[iUntuk].trim().startsWith('Untuk itu,') ? lines[iUntuk].trim() : '';
const SIDE_LABEL = untuk ? 'YANG DIMINTA WALHI' : 'REKOMENDASI UTAMA';
const pillars = []; for (let k = iUntuk + 1; k < lines.length && pillars.length < 3; k++) if (/^\d\. /.test(lines[k])) pillars.push(lines[k].replace(/^\d\. /, '').trim());
const bodyStart = find((l) => l.startsWith('## ') && l !== '## Ringkasan', iUntuk);

// ---------- page 1 ----------
const p1 = [];
// masthead: logo | label
p1.push(new Table({
  width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [3000, TEXT_W - 3000], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
  rows: [new TableRow({ children: [
    new TableCell({ width: { size: 3000, type: WidthType.DXA }, borders: NO_BORDERS, verticalAlign: VerticalAlign.BOTTOM,
      children: [new Paragraph({ children: [new ImageRun({ data: logo, type: 'png', transformation: { width: 132, height: 78 },
        altText: { title: 'Logo WALHI', description: 'Logo Wahana Lingkungan Hidup Indonesia', name: 'logo-walhi' } })] })] }),
    new TableCell({ width: { size: TEXT_W - 3000, type: WidthType.DXA }, borders: NO_BORDERS, verticalAlign: VerticalAlign.BOTTOM,
      children: [
        new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: 'POLICY BRIEF', bold: true, size: 26, color: INK_GREEN, font: FONT, characterSpacing: 40 })] }),
        new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 40 }, children: [new TextRun({ text: 'Desember 2026', size: 18, color: GREY, font: FONT })] }),
      ] }),
  ] })],
}));
p1.push(new Paragraph({ spacing: { before: 60, after: 200 }, border: { bottom: { style: BorderStyle.SINGLE, size: 24, color: BRAND, space: 1 } }, children: [] }));
p1.push(new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: title, bold: true, size: 42, color: '111111', font: FONT })] }));
p1.push(new Paragraph({ spacing: { after: 220 }, children: inline(deck, { size: 22, color: GREY }) }));

// sidebar + main column
const SIDE = 4150, GAP = 240, MAIN = TEXT_W - SIDE - GAP;
const sideList = newList(INK_GREEN);
const sideKids = [
  new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: 'PESAN UTAMA', bold: true, size: 17, color: INK_GREEN, font: FONT, characterSpacing: 30 })] }),
  new Paragraph({ spacing: { after: 140, line: 240 }, children: inline(pesan.replace(/^\*\*Pesan utama:\s*/, '**').replace(/\*\* \*\*/g, ' ').replace(/^\*\*(\w)/, (m, c) => '**' + c.toUpperCase()), { size: 20, color: '111111' }) }),
  new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: SIDE_LABEL, bold: true, size: 17, color: INK_GREEN, font: FONT, characterSpacing: 30 })] }),
  ...(untuk ? [new Paragraph({ spacing: { after: 100, line: 232 }, children: inline(untuk, { size: 17 }) })] : []),
  ...pillars.map((t) => new Paragraph({ numbering: { reference: sideList, level: 0 }, spacing: { after: 90, line: 232 }, children: inline(t, { size: 17 }) })),
];
// Capitalise the first letter of the pesan utama once the label is removed.
const STATS = [
  ['80 l/detik', 'sisa air waduk bagi kota Batam (BP Batam)'],
  ['1.000 l/detik', 'perkiraan kebutuhan air pusat data yang direncanakan di Batam'],
  ['1,5–2,1 juta t CO₂', 'perkiraan emisi per tahun sembilan pusat data di Nongsa pada kapasitas penuh (hitungan WALHI)'],
  ['Rp8 triliun', 'subsidi listrik ke pusat data tahun ini, menurut Dirut PLN'],
];
const statCell = ([n, t], w) => new TableCell({
  width: { size: w, type: WidthType.DXA }, shading: { fill: TINT, type: ShadingType.CLEAR, color: 'auto' },
  borders: { top: { style: BorderStyle.SINGLE, size: 16, color: BRAND }, bottom: { style: BorderStyle.SINGLE, size: 24, color: 'FFFFFF' }, left: { style: BorderStyle.SINGLE, size: 24, color: 'FFFFFF' }, right: { style: BorderStyle.SINGLE, size: 24, color: 'FFFFFF' } },
  margins: { top: 50, bottom: 50, left: 110, right: 110 },
  children: [
    new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: n, bold: true, size: 26, color: INK_GREEN, font: FONT })] }),
    new Paragraph({ spacing: { after: 0, line: 228 }, children: [new TextRun({ text: t, size: 16, color: '333333', font: FONT })] }),
  ] });
const statsTable = (w) => { const h = Math.floor(w / 2); return new Table({
  width: { size: h * 2, type: WidthType.DXA }, columnWidths: [h, h], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
  rows: [new TableRow({ cantSplit: true, children: [statCell(STATS[0], h), statCell(STATS[1], h)] }),
         new TableRow({ cantSplit: true, children: [statCell(STATS[2], h), statCell(STATS[3], h)] })] }); };
const mainKids = [
  heading('Ringkasan'),
  P(lead, { spacing: { after: 100, line: 245 } }, { size: 20 }),
  P(ringkasan, { spacing: { after: 80, line: 245 } }, { size: 20 }),
  new Paragraph({ spacing: { before: 100, after: 40 }, children: [new TextRun({ text: 'ANGKA KUNCI', bold: true, size: 17, color: INK_GREEN, font: FONT, characterSpacing: 30 })] }),
];
mainKids.push(statsTable(MAIN));
p1.push(new Table({
  width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [SIDE, GAP, MAIN], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
  rows: [new TableRow({ children: [
    new TableCell({ width: { size: SIDE, type: WidthType.DXA }, borders: { top: { style: BorderStyle.SINGLE, size: 24, color: BRAND }, bottom: NONE, left: NONE, right: NONE },
      shading: { fill: TINT, type: ShadingType.CLEAR, color: 'auto' }, margins: { top: 160, bottom: 160, left: 160, right: 160 }, children: sideKids }),
    new TableCell({ width: { size: GAP, type: WidthType.DXA }, borders: NO_BORDERS, children: [new Paragraph({ children: [] })] }),
    new TableCell({ width: { size: MAIN, type: WidthType.DXA }, borders: NO_BORDERS, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: mainKids }),
  ] })],
}));


// ---------- body ----------
const sections = [{ cols: 1, children: p1 }];
let cur = { cols: 2, children: [], newPage: true }; sections.push(cur);
const start = (cols) => { cur = { cols, children: [] }; sections.push(cur); };
const add = (x) => cur.children.push(x);
let tableCount = 0, currentList = null, inRefs = false;
for (let i = bodyStart; i < lines.length;) {
  const raw = lines[i], l = raw.trim();
  if (!l) { i++; continue; }
  if (l.startsWith('## ')) { currentList = null; const h = l.slice(3); if (h.startsWith('Tiga Pilihan')) start(1); add(heading(h)); i++; continue; }
  if (/^Tabel \d\./.test(l)) {
    tableCount += 1; if (tableCount === 1) start(1);
    add(new Paragraph({ keepNext: true, spacing: { before: 100, after: 60 }, children: [new TextRun({ text: l, bold: true, size: 18, color: INK_GREEN, font: FONT })] }));
    i++; const rows = [];
    while (i < lines.length) { const t = lines[i].trim(); if (t.startsWith('|')) { if (!/^\|\s*-/.test(t)) rows.push(parseRow(t)); i++; } else if (!t && !rows.length) i++; else break; }
    let src = null; let j = i; while (j < lines.length && !lines[j].trim()) j++;
    if (lines[j] && lines[j].trim().startsWith('*Sumber:')) { src = lines[j].trim(); i = j + 1; }
    add(dataTable(rows, tableCount === 1 ? [1500, 5638, 2500] : [3300, 1500, 2300, 2538], src));
    add(new Paragraph({ spacing: { after: 120 }, children: [] }));
    if (src) start(2);
    continue;
  }
  if (l.startsWith('*Sumber:')) { add(P(l, { spacing: { before: 60, after: 160 } }, { size: REF, color: GREY })); start(2); i++; continue; }
  if (l.startsWith('WALHI mengusulkan pilihan ketiga')) start(2);
  if (/^\d\. /.test(l)) {
    if (!currentList) currentList = newList();
    add(new Paragraph({ numbering: { reference: currentList, level: 0 }, keepNext: /\*\*$/.test(l), spacing: { before: 60, after: 80, line: 246 }, children: inline(l.replace(/^\d\. /, ''), { size: BODY, color: INK_GREEN }) }));
    i++; continue;
  }
  if (raw.startsWith('   ') && currentList) { add(P(l, { indent: { left: 300 }, spacing: { after: 80, line: 246 } })); i++; continue; }
  currentList = null;
  if (l.startsWith('**Catatan metode')) { start(1); add(new Paragraph({ spacing: { before: 240, after: 0 }, border: { top: { style: BorderStyle.SINGLE, size: 8, color: BRAND, space: 1 } }, children: [] })); start(2); add(P(l, { spacing: { before: 60, after: 120, line: 240 } }, { size: SMALL, color: GREY })); i++; continue; }
  if (l === '**Rujukan**') { inRefs = true; add(new Paragraph({ keepNext: true, spacing: { before: 120, after: 60 }, children: [new TextRun({ text: 'Rujukan', bold: true, size: 20, color: INK_GREEN, font: FONT })] })); i++; continue; }
  if (l === '**Tentang WALHI**') {
    inRefs = false;
    add(new Paragraph({ keepNext: true, spacing: { after: 60 }, children: [new TextRun({ text: 'Tentang WALHI', bold: true, size: 20, color: INK_GREEN, font: FONT })] }));
    i++; continue;
  }
  if (inRefs) { add(P(l, { indent: { left: 284, hanging: 284 }, spacing: { after: 10, line: 206 } }, { size: REF })); i++; continue; }
  add(P(l));
  i++;
}

const footer = new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, border: { top: { style: BorderStyle.SINGLE, size: 4, color: 'C9DCCD', space: 4 } }, children: [
  new TextRun({ text: 'Policy Brief WALHI · Desember 2026 · ', size: 16, color: GREY, font: FONT }),
  new TextRun({ children: [PageNumber.CURRENT], size: 16, color: GREY, font: FONT, bold: true }),
] })] });

const doc = new Document({
  creator: 'WALHI', title,
  styles: { default: { document: { run: { font: FONT, size: BODY } } } },
  numbering: { config: numberingConfigs },
  // One section, one column: no section or column breaks, so Word, Pages and LibreOffice lay it out the same way.
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    footers: { default: footer },
    children: sections.flatMap((s) => s.children),
  }],
});
Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(path.join(dir, outName), buf); console.log('wrote', outName); });
