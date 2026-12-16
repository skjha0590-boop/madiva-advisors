/* MADIVA GST importers: CSV/XLS/XLSX (SheetJS), PDF (pdf.js text), portal JSON. Never discards a row silently: callers get every row plus a confidence note. */
(function (root) {
'use strict';
function fromWorkbook(XLSX, buf) {
  var u = new Uint8Array(buf.buffer ? buf.buffer.slice(buf.byteOffset, buf.byteOffset + Math.min(8, buf.byteLength)) : buf.slice(0, 8)), bin = (u[0] === 0x50 && u[1] === 0x4B) || (u[0] === 0xD0 && u[1] === 0xCF);
  // CSV: read as text, never let the parser guess dates (it assumes US month/day); Excel: dates stay as serial numbers (no time-zone shift)
  var wb = bin ? XLSX.read(buf, { type: 'array', cellDates: false }) : XLSX.read(typeof buf === 'string' ? buf : new TextDecoder('utf-8').decode(buf).replace(/^\uFEFF/, ''), { type: 'string', raw: true }), out = [];
  wb.SheetNames.forEach(function (n) { var ws = wb.Sheets[n]; var rows = XLSX.utils.sheet_to_json(ws, { header: 1, raw: true, defval: '', blankrows: false }); if (rows.length) out.push({ name: n, hidden: !!(wb.Workbook && wb.Workbook.Sheets && wb.Workbook.Sheets.some(function (s) { return s.name === n && s.Hidden; })), rows: rows }); });
  return { kind: 'sheet', sheets: out, confidence: 'high' };
}
function guessHeader(rows) { var best = 0, bi = 0; for (var i = 0; i < Math.min(rows.length, 25); i++) { var c = rows[i].filter(function (x) { return typeof x === 'string' && x.trim() && isNaN(parseFloat(x)); }).length; if (c > best) { best = c; bi = i; } } return bi; }
// PDF: group text items into lines by y, then split into cells where horizontal gap is large
function fromPDFItems(pages) {
  var rows = [], low = 0;
  pages.forEach(function (items, pi) {
    var lines = {}; items.forEach(function (it) { if (!it.str.trim()) return; var y = Math.round(it.y / 3); (lines[y] = lines[y] || []).push(it); });
    Object.keys(lines).map(Number).sort(function (a, b) { return b - a; }).forEach(function (y) {
      var its = lines[y].sort(function (a, b) { return a.x - b.x; }), cells = [], cur = its[0].str, end = its[0].x + (its[0].w || its[0].str.length * 4);
      for (var i = 1; i < its.length; i++) { var gap = its[i].x - end; if (gap > 6) { cells.push(cur.trim()); cur = its[i].str; } else cur += (gap > 1 ? ' ' : '') + its[i].str; end = its[i].x + (its[i].w || its[i].str.length * 4); }
      cells.push(cur.trim()); rows.push(cells);
    });
  });
  var widths = rows.map(function (r) { return r.length; }); var mode = widths.sort()[Math.floor(widths.length / 2)] || 0;
  low = rows.filter(function (r) { return r.length !== mode; }).length;
  return { kind: 'pdf', sheets: [{ name: 'PDF text', rows: rows }], confidence: rows.length && low / rows.length < 0.2 ? 'medium' : 'low', note: 'PDF text extraction is best-effort: check every column in the preview before confirming. Scanned/image PDFs have no text and cannot be read here.' };
}
async function fromPDF(pdfjs, buf) {
  var doc = await pdfjs.getDocument({ data: buf }).promise, pages = [];
  for (var p = 1; p <= doc.numPages; p++) { var pg = await doc.getPage(p), tc = await pg.getTextContent(); pages.push(tc.items.map(function (i) { return { str: i.str, x: i.transform[4], y: i.transform[5], w: i.width }; })); }
  return fromPDFItems(pages);
}
function fromJSONText(text) {
  var j = JSON.parse(text), G = root.GW || (typeof require !== 'undefined' ? require('./engine.js') : null);
  var d = (j.data && j.data.docdata) || j.docdata;
  if (d) return { kind: 'json2b', rows: G.parseGSTR2BJSON(j), confidence: 'high', note: 'GSTR-2B portal JSON' };
  if (j.b2b || j.b2cl || j.b2cs || j.cdnr || j.exp) return { kind: 'json1', rows: G.parseGSTR1JSON(j), confidence: 'high', note: 'GSTR-1 portal JSON (B2CS lines are rate/POS summaries, not invoices)' };
  if (Array.isArray(j) && j.length && typeof j[0] === 'object') { var h = Object.keys(j[0]); return { kind: 'sheet', sheets: [{ name: 'JSON', rows: [h].concat(j.map(function (o) { return h.map(function (k) { return o[k]; }); })) }], confidence: 'high' }; }
  throw new Error('JSON structure not recognised (expected GSTR-2B/GSTR-1 portal JSON or an array of records)');
}
// Filed-return PDFs (GSTR-1 / GSTR-3B as downloaded from the portal): pull the figures used for tie-out. Best-effort; shown for confirmation.
function inr(s) { return parseFloat(String(s).replace(/,/g, '')); }
function parseFiledReturnText(text) {
  var o = { form: /FORM GSTR-1/i.test(text) ? 'GSTR-1' : /Form GSTR-3B/i.test(text) ? 'GSTR-3B' : '', notes: [] };
  var g = text.match(/\b(\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z])\b/); if (g) o.gstin = g[1];
  var m = text.match(/^[ \t]*(?:Tax period|Period)[ \t]{2,}([A-Za-z]+)[ \t]*$/m); var y = text.match(/^[ \t]*(?:Financial year|Year)[ \t]{2,}(\d{4})-\d{2}/m);
  if (m && y) { var mi = ['january','february','march','april','may','june','july','august','september','october','november','december'].indexOf(m[1].toLowerCase()); if (mi >= 0) { var yr = mi >= 3 ? +y[1] : +y[1] + 1; o.fp = ('0' + (mi + 1)).slice(-2) + yr; } }
  var num = '[\\d,]+\\.\\d{2}';
  if (o.form === 'GSTR-1') {
    var t = text.match(new RegExp('4A[^\\n]*\\n\\s*Total\\s+(\\d+)\\s+Invoice\\s+(' + num + ')\\s+(' + num + ')\\s+(' + num + ')\\s+(' + num + ')'));
    if (t) o.b2b = { records: +t[1], taxable: inr(t[2]), igst: inr(t[3]), cgst: inr(t[4]), sgst: inr(t[5]) }; else o.notes.push('Table 4A total not found');
    var h = text.match(new RegExp('12 - HSN[^\\n]*\\n\\s*Total\\s+(\\d+)\\s+NA\\s+(' + num + ')')); if (h) o.hsn = { lines: +h[1], taxable: inr(h[2]) };
    var d = text.match(/Net issued documents\s+(\d+)/); if (d) o.docs = +d[1];
    var tl = text.match(new RegExp('Total Liability[^\\n]*?(' + num + ')\\s+(' + num + ')\\s+(' + num + ')\\s+(' + num + ')\\s+(' + num + ')')); if (tl) o.totalLiability = { taxable: inr(tl[1]), igst: inr(tl[2]), cgst: inr(tl[3]), sgst: inr(tl[4]), cess: inr(tl[5]) };
  } else if (o.form === 'GSTR-3B') {
    var a5 = text.match(new RegExp('\\(5\\) All other ITC\\s+(' + num + ')\\s+(' + num + ')\\s+(' + num + ')\\s+(' + num + ')')); if (a5) o.itc = { igst: inr(a5[1]), cgst: inr(a5[2]), sgst: inr(a5[3]), cess: inr(a5[4]) }; else o.notes.push('Table 4A(5) not found');
    var v = text.match(/3\.1 Details[\s\S]{0,900}?\n\s*(\d{4,9}\.\d{2})\s*\n[\s\S]{0,300}?(\d{3,9}\.\d{2})/); // layout jumbled by watermark: do not trust
    var pay = text.match(/Integrated\s+(?:tax\s+)?(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)/); if (pay) o.payIGST = { payable: +pay[1], itcIGST: +pay[4], itcCGST: +pay[5] };
    var pc = text.match(/Central\s+(?:tax\s+)?(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)/); if (pc) o.payCGST = { payable: +pc[1], itcIGST: +pc[4], itcCGST: +pc[5] };
    var ps = text.match(/State\/UT\s+(?:tax\s+)?(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)/); if (ps) o.paySGST = { payable: +ps[1] };
    o.notes.push('3B text is layout-sensitive; confirm every extracted figure against the PDF.');
  }
  return o;
}
var API = { fromWorkbook: fromWorkbook, fromPDF: fromPDF, fromPDFItems: fromPDFItems, fromJSONText: fromJSONText, guessHeader: guessHeader, parseFiledReturnText: parseFiledReturnText };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.GWI = API;
})(typeof window !== 'undefined' ? window : this);
