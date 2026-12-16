/* MADIVA GST working engine. Pure functions, no DOM, no network. Runs in the browser and in Node tests.
   Legal basis (verify before reliance): CGST Act 2017 ss.16,17,37,39,49,50; CGST Rules 42,43,59,88A; GSTR-1/3B/2B as published on gst.gov.in.
   Rates are NEVER built in: every rate is checked against the user-maintained, effective-dated RATE MASTER (with notification and verified date). */
(function (root) {
'use strict';
var CS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ';
var STATES = {'01':'Jammu and Kashmir','02':'Himachal Pradesh','03':'Punjab','04':'Chandigarh','05':'Uttarakhand','06':'Haryana','07':'Delhi','08':'Rajasthan','09':'Uttar Pradesh','10':'Bihar','11':'Sikkim','12':'Arunachal Pradesh','13':'Nagaland','14':'Manipur','15':'Mizoram','16':'Tripura','17':'Meghalaya','18':'Assam','19':'West Bengal','20':'Jharkhand','21':'Odisha','22':'Chhattisgarh','23':'Madhya Pradesh','24':'Gujarat','26':'Dadra and Nagar Haveli and Daman and Diu','27':'Maharashtra','29':'Karnataka','30':'Goa','31':'Lakshadweep','32':'Kerala','33':'Tamil Nadu','34':'Puducherry','35':'Andaman and Nicobar Islands','36':'Telangana','37':'Andhra Pradesh','38':'Ladakh','96':'Foreign Country','97':'Other Territory'};
function r2(x) { return Math.round((Number(x) + Number.EPSILON) * 100) / 100; }
function n(x) { if (x == null || x === '') return 0; if (typeof x === 'number') return isFinite(x) ? x : 0; var s = String(x).replace(/[,\s\u20b9]/g, '').replace(/^\((.*)\)$/, '-$1'); var v = parseFloat(s); return isFinite(v) ? v : 0; }
function gstinOk(g) { g = String(g || '').trim().toUpperCase(); if (!/^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$/.test(g) || !STATES[g.slice(0, 2)]) return false; var s = 0; for (var i = 0; i < 14; i++) { var v = CS.indexOf(g[i]) * (i % 2 ? 2 : 1); s += Math.floor(v / 36) + v % 36; } return CS[(36 - s % 36) % 36] === g[14]; }
function hsnOk(h) { return /^\d{4}$|^\d{6}$|^\d{8}$/.test(String(h || '').trim()); }
// ---- dates: accept dd-mm-yyyy, dd/mm/yyyy, yyyy-mm-dd, Excel serial, JS Date
function isoDate(v) {
  if (v == null || v === '') return '';
  if (v instanceof Date) return isNaN(v) ? '' : v.getFullYear() + '-' + ('0' + (v.getMonth() + 1)).slice(-2) + '-' + ('0' + v.getDate()).slice(-2);
  if (typeof v === 'number') { var d = new Date(Math.round((v - 25569) * 86400000)); return d.getUTCFullYear() + '-' + ('0' + (d.getUTCMonth() + 1)).slice(-2) + '-' + ('0' + d.getUTCDate()).slice(-2); }
  var s = String(v).trim(), m;
  if ((m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})/))) return m[1] + '-' + ('0' + m[2]).slice(-2) + '-' + ('0' + m[3]).slice(-2);
  if ((m = s.match(/^(\d{1,2})[\/\-.](\d{1,2})[\/\-.](\d{4})$/))) return m[3] + '-' + ('0' + m[2]).slice(-2) + '-' + ('0' + m[1]).slice(-2);
  return '';
}
function inPeriod(iso, fp) { return !!iso && iso.slice(5, 7) + iso.slice(0, 4) === fp; }
function fpStart(fp) { return fp.slice(2) + '-' + fp.slice(0, 2) + '-01'; }
// ---- rate master: [{rate, from:'YYYY-MM-DD', to:'' , notification:'', verified:'YYYY-MM-DD', hsn:''}]  (user maintained; nothing built in)
function rateAllowed(master, rate, iso, hsn) {
  if (!master || !master.length) return { known: false };
  var hit = master.filter(function (m) { return Number(m.rate) === Number(rate) && (!m.from || m.from <= iso) && (!m.to || m.to >= iso) && (!m.hsn || !hsn || String(hsn).indexOf(m.hsn) === 0); });
  return { known: true, ok: hit.length > 0, ref: hit[0] };
}
// ---- column mapping
var ALIAS = {
  inv: ['invoice no', 'invoice number', 'inv no', 'invoice', 'voucher no', 'bill no', 'document number', 'doc no', 'inum', 'no', 'number'],
  date: ['invoice date', 'date', 'inv date', 'voucher date', 'idt', 'bill date', 'document date'],
  gstin: ['gstin', 'gstin of supplier', 'gstin/uin', 'gstin of recipient', 'party gstin', 'ctin', 'gstin/uin of recipient', 'supplier gstin', 'customer gstin'],
  party: ['party', 'party name', 'name', 'trade/legal name', 'supplier name', 'customer name', 'particulars', 'receiver name', 'trade name'],
  pos: ['place of supply', 'pos', 'state', 'state code', 'place of supply (state)'],
  stype: ['supply type', 'type', 'invoice type', 'inv type', 'sales type', 'supply'],
  doc: ['document type', 'doc type', 'note type', 'voucher type', 'note_type'],
  orig: ['original invoice no', 'original invoice number', 'orig inv', 'against invoice', 'original document no', 'amendment of', 'original invoice'],
  hsn: ['hsn', 'hsn/sac', 'hsn code', 'sac', 'hsn_sc', 'hsn/sac code'],
  desc: ['description', 'item', 'item description', 'product', 'goods description'],
  uqc: ['uqc', 'unit', 'uom'],
  qty: ['qty', 'quantity'],
  taxable: ['taxable value', 'taxable', 'txval', 'taxable amount', 'assessable value', 'taxable val', 'value'],
  rate: ['rate', 'gst rate', 'tax rate', 'rt', 'rate %', 'gst %'],
  igst: ['igst', 'integrated tax', 'iamt', 'igst amount', 'integrated tax amount'],
  cgst: ['cgst', 'central tax', 'camt', 'cgst amount', 'central tax amount'],
  sgst: ['sgst', 'sgst/utgst', 'state/ut tax', 'samt', 'sgst amount', 'state tax', 'state/ut tax amount', 'utgst'],
  cess: ['cess', 'csamt', 'cess amount'],
  rchrg: ['reverse charge', 'rcm', 'rchrg', 'reverse charge applicable'],
  itc: ['itc eligible', 'itc', 'itc availability', 'eligible', 'itc available', 'itcavl']
};
function normH(h) { return String(h == null ? '' : h).trim().toLowerCase().replace(/[_\s]+/g, ' ').replace(/\s*\.\s*$/, ''); }
function autoMap(headers) { var map = {}, used = {}; headers.forEach(function (h, i) { var k = normH(h); Object.keys(ALIAS).forEach(function (f) { if (!(f in map) && !used[i] && ALIAS[f].indexOf(k) >= 0) { map[f] = i; used[i] = 1; } }); }); return map; }
function applyMap(rows, map, headerRow) {
  var out = [], errs = [];
  for (var i = headerRow + 1; i < rows.length; i++) {
    var r = rows[i]; if (!r || r.every(function (c) { return c == null || String(c).trim() === ''; })) continue;
    var o = { _src: i + 1, _raw: r.slice() };
    Object.keys(map).forEach(function (f) { o[f] = r[map[f]]; });
    out.push(o);
  }
  return { rows: out, errs: errs };
}
// ---- normalise a row of sales/purchase data
function stypeNorm(s, hasGstin) {
  s = String(s || '').trim().toLowerCase().replace(/[^a-z0-9]+/g, ' ');
  if (!s) return hasGstin ? 'b2b' : 'b2c';
  if (/^b2b|regular|registered/.test(s) && !/unreg/.test(s)) return 'b2b';
  if (/b2c|unreg|urp|consumer|b2cl|b2cs/.test(s)) return 'b2c';
  if (/sez/.test(s)) return /(without|lut|wop)/.test(s) ? 'sez_lut' : 'sez_pay';
  if (/exp|export/.test(s)) return /(without|lut|wop)/.test(s) ? 'exp_lut' : 'exp_pay';
  if (/nil/.test(s)) return 'nil'; if (/exempt/.test(s)) return 'exempt'; if (/non ?gst/.test(s)) return 'nongst';
  return 'unknown';
}
function docNorm(s) { s = String(s || '').trim().toLowerCase(); if (!s || /inv|sale|tax/.test(s)) return /credit/.test(s) ? 'cn' : /debit/.test(s) ? 'dn' : 'inv'; if (/credit|^cn|c\/n|^c$/.test(s)) return 'cn'; if (/debit|^dn|d\/n|^d$/.test(s)) return 'dn'; return 'inv'; }
function normRow(r, kind) {
  var g = String(r.gstin || '').trim().toUpperCase();
  var o = { src: r._src, inv: String(r.inv == null ? '' : r.inv).trim(), date: isoDate(r.date), gstin: g, party: String(r.party || '').trim(), pos: String(r.pos || '').trim(), hsn: String(r.hsn == null ? '' : r.hsn).trim(), desc: String(r.desc || '').trim(), uqc: String(r.uqc || 'OTH').trim().toUpperCase(), qty: n(r.qty), taxable: r2(n(r.taxable)), rate: r.rate === undefined || r.rate === '' ? null : n(r.rate), igst: r2(n(r.igst)), cgst: r2(n(r.cgst)), sgst: r2(n(r.sgst)), cess: r2(n(r.cess)), doc: docNorm(r.doc), orig: String(r.orig || '').trim(), rchrg: /^y|true|1/i.test(String(r.rchrg || '')) ? 'Y' : 'N', itc: String(r.itc == null ? '' : r.itc).trim().toUpperCase() };
  if (/^\d{1,2}\s*-/.test(o.pos)) o.pos = o.pos.split('-')[0].trim();
  if (/^\d$/.test(o.pos)) o.pos = '0' + o.pos;
  if (!o.pos && g.length === 15) o.pos = g.slice(0, 2);
  if (kind === 'sales') o.stype = stypeNorm(r.stype, g.length === 15);
  o.rate_given = r.rate !== undefined && r.rate !== '';
  if (o.rate == null && o.taxable) { var t = o.igst + o.cgst + o.sgst; if (t) o.rate = r2(t / o.taxable * 100); }
  if (o.rate == null) o.rate = 0;
  return o;
}
// ---- GSTR-1 ------------------------------------------------------------------------------------------------
// cfg: {gstin, fp:'MMYYYY', rateMaster:[], b2clLimit:100000 (user-verified), hsnDigits:4|6, tol:1, rawRows(optional)}
function computeGSTR1(rows, cfg) {
  var sst = (cfg.gstin || '').slice(0, 2), tol = cfg.tol == null ? 1 : cfg.tol, lim = cfg.b2clLimit == null ? 100000 : cfg.b2clLimit;
  var EX = [], seen = {}, R = { b2b: [], b2cl: [], b2cs: [], exp: [], sez: [], cdnr: [], cdnur: [], nil: [], hsn: [], docs: [], amend: [], included: [], exceptions: EX };
  var ex = function (r, sev, code, msg) { EX.push({ src: r.src, inv: r.inv, sev: sev, code: code, msg: msg }); };
  var normd = rows.map(function (x) { return x.inv !== undefined && x.src !== undefined && x.stype ? x : normRow(x, 'sales'); });
  // duplicates (never silently dropped: reported, excluded from totals)
  var lines = [];
  normd.forEach(function (r) {
    var bad = false;
    if (!r.inv) { ex(r, 'error', 'NO_DOCNO', 'Document number missing'); bad = true; }
    if (r.inv && r.inv.length > 16) ex(r, 'error', 'DOCNO_LEN', 'Document number exceeds 16 characters');
    if (!r.date) { ex(r, 'error', 'NO_DATE', 'Date missing or unreadable'); bad = true; }
    else if (cfg.fp && !inPeriod(r.date, cfg.fp) && !r.orig) { ex(r, 'warn', 'OUT_OF_PERIOD', 'Date ' + r.date + ' is outside return period ' + cfg.fp + ': excluded; report in its own period or as amendment'); bad = true; }
    if (r.stype === 'unknown') { ex(r, 'error', 'SUPPLY_TYPE', 'Supply type not recognised: needs manual review'); bad = true; }
    if ((r.stype === 'b2b' || r.stype.indexOf('sez') === 0) && !gstinOk(r.gstin)) { ex(r, 'error', 'GSTIN', 'GSTIN missing or invalid for registered supply'); bad = true; }
    if (r.stype !== 'b2c' && r.stype !== 'nil' && r.stype !== 'exempt' && r.stype !== 'nongst' && r.stype.indexOf('exp') !== 0 && !STATES[r.pos]) { ex(r, 'error', 'POS', 'Place of supply missing or invalid'); bad = true; }
    if (r.stype === 'b2c' && !STATES[r.pos]) { ex(r, 'error', 'POS', 'Place of supply missing or invalid'); bad = true; }
    if (!bad && r.doc !== 'inv' && !r.orig) ex(r, 'warn', 'NOTE_REF', 'Credit/debit note without original invoice reference');
    // tax recomputation
    if (!bad && ['nil', 'exempt', 'nongst'].indexOf(r.stype) < 0) {
      var zero = r.stype === 'exp_lut' || r.stype === 'sez_lut', inter = r.stype.indexOf('exp') === 0 || r.stype.indexOf('sez') === 0 || (sst && r.pos && r.pos !== sst);
      var tax = r.igst + r.cgst + r.sgst, exp = zero ? 0 : r2(r.taxable * r.rate / 100);
      if (!zero && !r.rate_given && !tax) ex(r, 'error', 'NO_RATE', 'Rate and tax both missing');
      if (!zero && Math.abs(tax - exp) > tol * 1 + 0) ex(r, 'error', 'TAX_MISMATCH', 'Tax ' + tax + ' differs from taxable x rate = ' + exp);
      if (inter && (r.cgst || r.sgst)) ex(r, 'error', 'TAX_HEAD', 'Inter-state/export/SEZ supply carries CGST/SGST: should be IGST');
      if (!inter && r.igst) ex(r, 'error', 'TAX_HEAD', 'Intra-state supply carries IGST: should be CGST+SGST');
      if (zero && tax) ex(r, 'error', 'LUT_TAX', 'Supply under LUT carries tax');
      var ra = rateAllowed(cfg.rateMaster, r.rate, r.date, r.hsn);
      if (ra.known && !zero && r.rate && !ra.ok) ex(r, 'warn', 'RATE_NOT_IN_MASTER', 'Rate ' + r.rate + '% is not in the verified rate master for ' + r.date + (r.hsn ? ' / HSN ' + r.hsn : ''));
      if (!ra.known && !zero) { /* reported once below */ }
    }
    if (r.hsn && !hsnOk(r.hsn)) ex(r, 'warn', 'HSN', 'HSN/SAC "' + r.hsn + '" is not 4, 6 or 8 digits');
    else if (r.hsn && cfg.hsnDigits && r.hsn.length < cfg.hsnDigits && ['nongst'].indexOf(r.stype) < 0) ex(r, 'warn', 'HSN_DIGITS', 'HSN has ' + r.hsn.length + ' digits; ' + cfg.hsnDigits + ' required for this taxpayer');
    if (!r.hsn && r.stype !== 'nongst') ex(r, 'warn', 'HSN_MISSING', 'HSN/SAC missing');
    if (!bad) { var key = r.doc + '|' + r.inv.toUpperCase() + '|' + r.date; r._k = key; lines.push(r); } 
  });
  // an invoice may have several lines: same key = same document unless identical line (full-row duplicate)
  var fullSeen = {}, docsMap = {};
  lines = lines.filter(function (r) {
    var fk = [r._k, r.gstin, r.hsn, r.taxable, r.rate, r.igst, r.cgst, r.sgst, r.cess, r.qty].join('|');
    if (fullSeen[fk]) { ex(r, 'error', 'DUPLICATE', 'Exact duplicate line of source row ' + fullSeen[fk] + ': excluded from totals, kept here for review'); return false; }
    fullSeen[fk] = r.src; return true; });
  // invoice values
  var invVal = {}; lines.forEach(function (r) { invVal[r._k] = (invVal[r._k] || 0) + r.taxable + r.igst + r.cgst + r.sgst + r.cess; });
  var cat = function (t, v) { t.txval = r2(t.txval + v.taxable); t.iamt = r2(t.iamt + v.igst); t.camt = r2(t.camt + v.cgst); t.samt = r2(t.samt + v.sgst); t.csamt = r2(t.csamt + v.cess); };
  var Z = function () { return { txval: 0, iamt: 0, camt: 0, samt: 0, csamt: 0 }; };
  var inv = {}; // doc grouping for b2b etc.
  var cs = {}, nilb = {};
  lines.forEach(function (r) {
    var sign = r.doc === 'cn' ? -1 : 1, inter = r.stype.indexOf('exp') === 0 || r.stype.indexOf('sez') === 0 || (sst && r.pos && r.pos !== sst), val = r2(invVal[r._k]);
    var line = { src: r.src, inv: r.inv, date: r.date, ctin: r.gstin, party: r.party, pos: r.pos, doc: r.doc, orig: r.orig, hsn: r.hsn, rate: r.rate, txval: r.taxable, iamt: r.igst, camt: r.cgst, samt: r.sgst, csamt: r.cess, val: val, stype: r.stype, rchrg: r.rchrg };
    R.included.push(r.src);
    if (r.orig && r.doc === 'inv') { R.amend.push(line); }
    var sec;
    if (['nil', 'exempt', 'nongst'].indexOf(r.stype) >= 0) {
      var k = (inter ? 'INTER' : 'INTRA') + (r.gstin ? 'R' : 'U'); nilb[k] = nilb[k] || { sply: k, nil: 0, expt: 0, ngsup: 0 };
      nilb[k][r.stype === 'nil' ? 'nil' : r.stype === 'exempt' ? 'expt' : 'ngsup'] = r2(nilb[k][r.stype === 'nil' ? 'nil' : r.stype === 'exempt' ? 'expt' : 'ngsup'] + r.taxable * sign);
      sec = 'nil';
    } else if (r.doc !== 'inv') {
      if (r.stype === 'b2c') {
        if (inter && val > lim) { R.cdnur.push(line); sec = 'cdnur'; } else { addCS(r, sign); sec = 'b2cs'; }
      } else { R.cdnr.push(line); sec = 'cdnr'; }
    } else if (r.stype === 'b2b') { R.b2b.push(line); sec = 'b2b'; }
    else if (r.stype.indexOf('sez') === 0) { R.sez.push(line); sec = 'sez'; }
    else if (r.stype.indexOf('exp') === 0) { R.exp.push(line); sec = 'exp'; }
    else if (r.stype === 'b2c') { if (inter && val > lim) { R.b2cl.push(line); sec = 'b2cl'; } else { addCS(r, 1); sec = 'b2cs'; } }
    line.section = sec;
    // hsn
    if (r.stype !== 'nongst' && r.hsn) {
      var hk = r.hsn + '|' + r.uqc + '|' + r.rate; var h = R._h = R._h || {}; h[hk] = h[hk] || { hsn: r.hsn, desc: r.desc, uqc: r.uqc, rate: r.rate, qty: 0, val: 0, txval: 0, iamt: 0, camt: 0, samt: 0, csamt: 0 };
      var hh = h[hk]; hh.qty = r2(hh.qty + r.qty * sign); hh.txval = r2(hh.txval + r.taxable * sign); hh.iamt = r2(hh.iamt + r.igst * sign); hh.camt = r2(hh.camt + r.cgst * sign); hh.samt = r2(hh.samt + r.sgst * sign); hh.csamt = r2(hh.csamt + r.cess * sign); hh.val = r2(hh.val + (r.taxable + r.igst + r.cgst + r.sgst + r.cess) * sign);
    }
    // docs
    var dk = r.doc; docsMap[dk] = docsMap[dk] || {}; docsMap[dk][r.inv] = 1;
  });
  function addCS(r, sign) { var inter = sst && r.pos && r.pos !== sst, k = (inter ? 'INTER' : 'INTRA') + '|' + r.pos + '|' + r.rate; cs[k] = cs[k] || { sply: inter ? 'INTER' : 'INTRA', pos: r.pos, rate: r.rate, txval: 0, iamt: 0, camt: 0, samt: 0, csamt: 0 }; var c = cs[k]; c.txval = r2(c.txval + r.taxable * sign); c.iamt = r2(c.iamt + r.igst * sign); c.camt = r2(c.camt + r.cgst * sign); c.samt = r2(c.samt + r.sgst * sign); c.csamt = r2(c.csamt + r.cess * sign); }
  R.b2cs = Object.keys(cs).map(function (k) { return cs[k]; });
  R.nil = Object.keys(nilb).map(function (k) { return nilb[k]; });
  R.hsn = Object.keys(R._h || {}).map(function (k) { return R._h[k]; }); delete R._h;
  var names = { inv: 'Invoices for outward supply', cn: 'Credit Note', dn: 'Debit Note' };
  Object.keys(docsMap).forEach(function (d) { var nums = Object.keys(docsMap[d]).sort(function (a, b) { return a.localeCompare(b, undefined, { numeric: true }); }); R.docs.push({ doc: names[d], from: nums[0], to: nums[nums.length - 1], total: nums.length, cancelled: 0, net: nums.length }); });
  // totals: outward liability for GSTR-3B 3.1 (net of CN/DN, per sign)
  var T = { taxable: Z(), zero: Z(), nil: 0, nongst: 0, exempt: 0, tot: Z() };
  lines.forEach(function (r) {
    var s = r.doc === 'cn' ? -1 : 1, v = { taxable: r.taxable * s, igst: r.igst * s, cgst: r.cgst * s, sgst: r.sgst * s, cess: r.cess * s };
    if (r.stype === 'nil') T.nil = r2(T.nil + v.taxable); else if (r.stype === 'exempt') T.exempt = r2(T.exempt + v.taxable); else if (r.stype === 'nongst') T.nongst = r2(T.nongst + v.taxable);
    else if (r.stype === 'exp_pay' || r.stype === 'sez_pay' || r.stype === 'exp_lut' || r.stype === 'sez_lut') cat(T.zero, v);
    else cat(T.taxable, v);
  });
  ['taxable', 'zero'].forEach(function (k) { cat(T.tot, { taxable: T[k].txval, igst: T[k].iamt, cgst: T[k].camt, sgst: T[k].samt, cess: T[k].csamt }); });
  R.totals = T;
  if (!cfg.rateMaster || !cfg.rateMaster.length) EX.push({ src: '', inv: '', sev: 'warn', code: 'NO_RATE_MASTER', msg: 'Rate master is empty: GST rates were NOT validated against any notification. Add effective-dated rates with notification numbers.' });
  R.counts = { source_rows: rows.length, computed_lines: lines.length, exceptions: EX.length, errors: EX.filter(function (e) { return e.sev === 'error'; }).length };
  return R;
}
// GSTN offline-tool style JSON (structure per published GSTR-1 JSON; validate in the official offline tool before any upload)
function gstr1JSON(R, cfg) {
  var inum = function (l) { return l.inv; }, dt = function (iso) { return iso.slice(8, 10) + '-' + iso.slice(5, 7) + '-' + iso.slice(0, 4); };
  var itm = function (l, i) { var d = { rt: l.rate, txval: l.txval }; if (l.iamt) d.iamt = l.iamt; if (l.camt) d.camt = l.camt; if (l.samt) d.samt = l.samt; if (l.csamt) d.csamt = l.csamt; return { num: i + 1, itm_det: d }; };
  var group = function (arr, kf, mk) { var m = {}, ord = []; arr.forEach(function (l) { var k = kf(l); if (!m[k]) { m[k] = mk(l); ord.push(k); } m[k].itms.push(itm(l, m[k].itms.length)); }); return ord.map(function (k) { return m[k]; }); };
  var out = { gstin: cfg.gstin, fp: cfg.fp };
  var byCtin = function (arr, mk) { var m = {}, ord = []; group(arr, function (l) { return l.ctin + '|' + l.inv; }, function (l) { var inv = mk(l); inv._ctin = l.ctin; return inv; }).forEach(function (inv) { var c = inv._ctin; delete inv._ctin; if (!m[c]) { m[c] = { ctin: c, inv: [] }; ord.push(c); } m[c].inv.push(inv); }); return ord.map(function (c) { return m[c]; }); };
  if (R.b2b.length) out.b2b = byCtin(R.b2b, function (l) { return { inum: inum(l), idt: dt(l.date), val: l.val, pos: l.pos, rchrg: l.rchrg, inv_typ: 'R', itms: [] }; });
  var b2cl = {}; R.b2cl.forEach(function (l) { (b2cl[l.pos] = b2cl[l.pos] || []).push(l); });
  if (R.b2cl.length) out.b2cl = Object.keys(b2cl).map(function (p) { return { pos: p, inv: group(b2cl[p], function (l) { return l.inv; }, function (l) { return { inum: inum(l), idt: dt(l.date), val: l.val, itms: [] }; }) }; });
  if (R.b2cs.length) out.b2cs = R.b2cs.map(function (c) { var o = { sply_ty: c.sply, rt: c.rate, typ: 'OE', pos: c.pos, txval: c.txval }; if (c.iamt) o.iamt = c.iamt; if (c.camt) o.camt = c.camt; if (c.samt) o.samt = c.samt; if (c.csamt) o.csamt = c.csamt; return o; });
  if (R.exp.length) { var e = {}; R.exp.forEach(function (l) { var t = l.stype === 'exp_lut' ? 'WOPAY' : 'WPAY'; (e[t] = e[t] || []).push(l); }); out.exp = Object.keys(e).map(function (t) { return { exp_typ: t, inv: group(e[t], function (l) { return l.inv; }, function (l) { return { inum: inum(l), idt: dt(l.date), val: l.val, itms: [] }; }) }; }); }
  if (R.sez.length) out.b2b = (out.b2b || []).concat(byCtin(R.sez, function (l) { return { inum: inum(l), idt: dt(l.date), val: l.val, pos: l.pos, rchrg: 'N', inv_typ: l.stype === 'sez_lut' ? 'SEWOP' : 'SEWP', itms: [] }; }));
  if (R.cdnr.length) out.cdnr = byCtin(R.cdnr, function (l) { var o = { nt_num: l.inv, nt_dt: dt(l.date), ntty: l.doc === 'cn' ? 'C' : 'D', val: l.val, pos: l.pos, rchrg: l.rchrg, inv_typ: 'R', itms: [] }; return o; });
  if (R.cdnur.length) out.cdnur = group(R.cdnur, function (l) { return l.inv; }, function (l) { return { typ: 'B2CL', ntty: l.doc === 'cn' ? 'C' : 'D', nt_num: l.inv, nt_dt: dt(l.date), val: l.val, pos: l.pos, itms: [] }; });
  if (R.nil.length) out.nil = { inv: R.nil.map(function (b) { return { sply_ty: b.sply === 'INTRAR' ? 'INTRB2B' : b.sply === 'INTRAU' ? 'INTRAB2C' : b.sply === 'INTERR' ? 'INTRB2B' : 'INTRAB2C', nil_amt: b.nil, expt_amt: b.expt, ngsup_amt: b.ngsup }; }) };
  if (R.hsn.length) out.hsn = { data: R.hsn.map(function (h, i) { var o = { num: i + 1, hsn_sc: h.hsn, desc: h.desc, uqc: h.uqc, qty: h.qty, rt: h.rate, txval: h.txval, val: h.val }; if (h.iamt) o.iamt = h.iamt; if (h.camt) o.camt = h.camt; if (h.samt) o.samt = h.samt; if (h.csamt) o.csamt = h.csamt; return o; }) };
  if (R.docs.length) out.doc_issue = { doc_det: R.docs.map(function (d, i) { return { doc_num: i + 1, docs: [{ num: 1, from: d.from, to: d.to, totnum: d.total, cancel: d.cancelled, net_issue: d.net }] }; }) };
  return out;
}
// ---- GSTR-3B working (layout follows the firm's working sheet) -------------------------------------------------
// inp: {out:{taxable,zero,nil,exempt,nongst: {txval,iamt,camt,samt,csamt}}, rcm:[{rate,taxable,igst,cgst,sgst,cess,itc:true}],
//       itc:{avail:{i,c,s,cs}, imports:{}, isd:{}, misc:{}}, reversals:{r38, r42, r43, other:{i,c,s,cs}}, ineligible:{i,c,s,cs},
//       openCash:{i,c,s,cs}, openCredit:{i,c,s,cs}, lateFee:{}, interest:{}}
var H = ['i', 'c', 's', 'cs'];
function V(o) { o = o || {}; return { i: n(o.i), c: n(o.c), s: n(o.s), cs: n(o.cs) }; }
function vadd(a, b) { return { i: r2(a.i + b.i), c: r2(a.c + b.c), s: r2(a.s + b.s), cs: r2(a.cs + b.cs) }; }
function vsub(a, b) { return { i: r2(a.i - b.i), c: r2(a.c - b.c), s: r2(a.s - b.s), cs: r2(a.cs - b.cs) }; }
function vsum(a) { return r2(a.i + a.c + a.s + a.cs); }
function computeGSTR3B(inp) {
  var o = inp.out || {}, W = {};
  var tv = function (k) { var x = o[k] || {}; return { txval: n(x.txval), i: n(x.iamt), c: n(x.camt), s: n(x.samt), cs: n(x.csamt) }; };
  W.t31a = tv('taxable'); W.t31b = tv('zero'); W.t31c = { txval: r2(n(o.nil) + n(o.exempt)) }; W.t31e = { txval: n(o.nongst) };
  // RCM inward (3.1(d)): liability, payable only in cash; ITC on it claimed in 4(A)(3) if eligible
  var rc = { txval: 0, i: 0, c: 0, s: 0, cs: 0 }, rcItc = V();
  (inp.rcm || []).forEach(function (r) { var x = { i: n(r.igst), c: n(r.cgst), s: n(r.sgst), cs: n(r.cess) }; rc.txval = r2(rc.txval + n(r.taxable)); rc.i = r2(rc.i + x.i); rc.c = r2(rc.c + x.c); rc.s = r2(rc.s + x.s); rc.cs = r2(rc.cs + x.cs); if (r.itc !== false) rcItc = vadd(rcItc, x); });
  W.t31d = rc;
  var itc = inp.itc || {}, A = vadd(vadd(vadd(V(itc.avail), V(itc.imports)), V(itc.isd)), V(itc.misc));
  var rv = inp.reversals || {}, B = vadd(vadd(vadd(V(rv.r38), V(rv.r42)), V(rv.r43)), V(rv.other));
  var inel = V(inp.ineligible);
  W.itc = { A: A, rcmItc: rcItc, grossA: vadd(A, rcItc), B: B, net: vsub(vadd(A, rcItc), B), ineligible: inel };
  // liability
  var L = { i: r2(W.t31a.i + W.t31b.i), c: W.t31a.c, s: W.t31a.s, cs: r2(W.t31a.cs + W.t31b.cs) };
  var Lrcm = { i: rc.i, c: rc.c, s: rc.s, cs: rc.cs };
  var fee = V(inp.lateFee), intr = V(inp.interest), oc = V(inp.openCash), ocr = V(inp.openCredit);
  W.liability = L; W.rcmLiability = Lrcm;
  // set-off s.49(5),(6) and rule 88A: IGST credit -> IGST, then CGST, then SGST; CGST credit -> CGST then IGST; SGST credit -> SGST then IGST; cess credit -> cess only. Never CGST<->SGST.
  var cr = vadd(ocr, W.itc.net), pay = { i: L.i, c: L.c, s: L.s, cs: L.cs }, used = { i: { i: 0, c: 0, s: 0 }, c: { c: 0, i: 0 }, s: { s: 0, i: 0 }, cs: 0 };
  var neg = []; H.forEach(function (h) { if (cr[h] < 0) neg.push('Negative net credit for ' + h.toUpperCase() + ': ' + cr[h] + ' (reversals exceed credit): treated as nil, liability to be paid in cash/ledger-corrected'); });
  cr = { i: Math.max(0, cr.i), c: Math.max(0, cr.c), s: Math.max(0, cr.s), cs: Math.max(0, cr.cs) };
  var take = function (from, to, pk) { var t = Math.min(cr[from], pay[to]); if (t > 0) { cr[from] = r2(cr[from] - t); pay[to] = r2(pay[to] - t); } return r2(t); };
  used.i.i = take('i', 'i'); used.i.c = take('i', 'c'); used.i.s = take('i', 's');
  used.c.c = take('c', 'c'); used.c.i = take('c', 'i');
  used.s.s = take('s', 's'); used.s.i = take('s', 'i');
  used.cs = take('cs', 'cs');
  W.setoff = { creditUsed: used, closingCredit: cr, payableCash: pay, warnings: neg };
  // cash: tax after credit + RCM (cash only) + late fee + interest
  var due = vadd(vadd(vadd(pay, Lrcm), fee), intr);
  var cash = oc, cashUsed = { i: Math.min(oc.i, due.i), c: Math.min(oc.c, due.c), s: Math.min(oc.s, due.s), cs: Math.min(oc.cs, due.cs) };
  W.cash = { opening: oc, due: due, used: cashUsed, shortfall: { i: r2(due.i - cashUsed.i), c: r2(due.c - cashUsed.c), s: r2(due.s - cashUsed.s), cs: r2(due.cs - cashUsed.cs) }, closing: { i: r2(oc.i - cashUsed.i), c: r2(oc.c - cashUsed.c), s: r2(oc.s - cashUsed.s), cs: r2(oc.cs - cashUsed.cs) }, components: { taxAfterCredit: pay, rcm: Lrcm, lateFee: fee, interest: intr } };
  W.challanRequired = W.cash.shortfall; W.challanTotal = vsum(W.cash.shortfall);
  W.totalLiability = vsum(vadd(L, Lrcm)); return W;
}
function lateFee(dueISO, fileISO, nil, cfg) { // cfg {perDay:{c,s}, nilPerDay:{c,s}, capC, capS} - amounts are user-entered from the current notification
  var d = Math.max(0, Math.round((Date.parse(fileISO) - Date.parse(dueISO)) / 86400000)), p = nil ? cfg.nilPerDay : cfg.perDay;
  var c = r2(d * n(p.c)), s = r2(d * n(p.s)); if (cfg.capC != null && cfg.capC !== '') c = Math.min(c, n(cfg.capC)); if (cfg.capS != null && cfg.capS !== '') s = Math.min(s, n(cfg.capS)); return { days: d, c: c, s: s, total: r2(c + s) };
}
function interest(netCashTax, dueISO, payISO, ratePct) { var d = Math.max(0, Math.round((Date.parse(payISO) - Date.parse(dueISO)) / 86400000)); return { days: d, amount: r2(n(netCashTax) * n(ratePct) / 100 * d / 365) }; }
// Rule 42 (CBIC page: C1=T-(T1+T2+T3); C2=C1-T4; D1=(E/F)xC2; D2=5% of C2; C3=C2-(D1+D2)) - per tax head
function rule42(a) { var o = {}; H.forEach(function (h) { var T = n(a.T[h]), T1 = n(a.T1[h]), T2 = n(a.T2[h]), T3 = n(a.T3[h]), T4 = n(a.T4[h]); var C1 = r2(T - (T1 + T2 + T3)), C2 = r2(C1 - T4), D1 = a.F ? r2(n(a.E) / n(a.F) * C2) : 0, D2 = r2(0.05 * C2); o[h] = { C1: C1, C2: C2, D1: D1, D2: D2, C3: r2(C2 - (D1 + D2)), reverse: r2(D1 + D2) }; }); return { heads: o, E: n(a.E), F: n(a.F), note: 'Rule 42(1): D1 = (E/F) x C2; D2 = 5% of C2 (non-business use of common credit). Verify wording on taxinformation.cbic.gov.in before reliance.' }; }
// Rule 43 monthly working: Tm = Tc/60; Te = (E/F) x Tm. Verify Tr/final-adjustment provisions on the CBIC page.
function rule43(a) { var out = {}; H.forEach(function (h) { var Tc = n(a.Tc[h]), Tm = r2(Tc / 60); out[h] = { Tc: Tc, Tm: Tm, Te: a.F ? r2(n(a.E) / n(a.F) * Tm) : 0 }; }); return { heads: out, note: 'Rule 43: capital goods credit spread over 60 months; reversal Te = (E/F) x Tc/60. Confirm sub-rule (2) final adjustment on CBIC page.' }; }
// ---- reconciliation ---------------------------------------------------------------------------------------
function keyNorm(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/^0+/, ''); }
function reconcile(books, portal, opt) {
  opt = opt || {}; var tolV = opt.tolValue == null ? 1 : opt.tolValue, tolT = opt.tolTax == null ? 1 : opt.tolTax;
  var B = books.map(function (r, i) { return Object.assign({}, r, { _i: i }); }), P = portal.map(function (r, i) { return Object.assign({}, r, { _i: i }); });
  var res = [], used = {}, dupB = {}, dupP = {};
  var tax = function (r) { return r2(r.igst + r.cgst + r.sgst + r.cess); };
  var idx = {}; P.forEach(function (p) { var k = (p.gstin || '') + '|' + keyNorm(p.inv) + '|' + (p.doc || 'inv'); (idx[k] = idx[k] || []).push(p); });
  // duplicates in books or portal
  var cnt = function (arr, tag) { var m = {}; arr.forEach(function (r) { var k = (r.gstin || '') + '|' + keyNorm(r.inv) + '|' + (r.doc || 'inv'); (m[k] = m[k] || []).push(r); }); Object.keys(m).forEach(function (k) { if (m[k].length > 1) m[k].forEach(function (r, j) { if (j > 0) { (tag === 'b' ? dupB : dupP)[r._i] = 1; res.push({ status: 'Duplicate record', side: tag === 'b' ? 'Books' : 'GST data', inv: r.inv, gstin: r.gstin, src: r.src, booksTax: tag === 'b' ? tax(r) : '', portalTax: tag === 'p' ? tax(r) : '', note: 'Same GSTIN + document number + type appears more than once (row ' + m[k][0].src + ' and ' + r.src + ')' }); } }); }); };
  cnt(B, 'b'); cnt(P, 'p');
  B.forEach(function (b) {
    if (dupB[b._i]) return;
    var k = (b.gstin || '') + '|' + keyNorm(b.inv) + '|' + (b.doc || 'inv'), cand = (idx[k] || []).filter(function (p) { return !used[p._i] && !dupP[p._i]; }), p = cand[0], st, note = [];
    if (!p) { // GSTIN mismatch / date-tolerant search: same doc no + value within tolerance
      var alt = P.filter(function (q) { return !used[q._i] && !dupP[q._i] && keyNorm(q.inv) === keyNorm(b.inv) && (q.doc || 'inv') === (b.doc || 'inv') && Math.abs(q.taxable - b.taxable) <= tolV; })[0];
      if (alt) { used[alt._i] = 1; res.push({ status: 'Partial match', side: 'Both', inv: b.inv, gstin: b.gstin, src: b.src, portalSrc: alt.src, booksTaxable: b.taxable, portalTaxable: alt.taxable, booksTax: tax(b), portalTax: tax(alt), diffTaxable: r2(b.taxable - alt.taxable), diffTax: r2(tax(b) - tax(alt)), note: 'GSTIN mismatch: books ' + b.gstin + ' vs GST data ' + alt.gstin }); return; }
      res.push({ status: 'Missing in GST data', side: 'Books', inv: b.inv, gstin: b.gstin, src: b.src, booksTaxable: b.taxable, booksTax: tax(b), portalTaxable: '', portalTax: '', note: 'Not found in GST data (supplier may not have filed, or wrong GSTIN/number)' }); return; }
    used[p._i] = 1; var dv = r2(b.taxable - p.taxable), dt = r2(tax(b) - tax(p));
    if (b.date && p.date && b.date !== p.date) note.push('Date differs: books ' + b.date + ' vs GST ' + p.date);
    var rateDiff = b.rate !== p.rate; if (rateDiff) note.push('Rate differs: ' + b.rate + '% vs ' + p.rate + '%');
    if (Math.abs(dv) === 0 && Math.abs(dt) === 0 && !rateDiff && !note.length) st = 'Exact match';
    else if (Math.abs(dv) <= tolV && Math.abs(dt) <= tolT && !rateDiff) st = 'Partial match', note.push('Within tolerance (value ' + tolV + ', tax ' + tolT + ')');
    else if (Math.abs(dv) <= tolV && Math.abs(dt) <= tolT) st = 'Partial match';
    else st = 'Mismatch';
    if (Math.abs(dv) > tolV) note.push('Taxable value differs by ' + dv); if (Math.abs(dt) > tolT) note.push('Tax differs by ' + dt);
    if (b.itc === 'N' || p.itc === 'N') note.push('ITC marked not available');
    if (st !== 'Exact match' && st !== 'Mismatch' && !note.length) note.push('Review');
    res.push({ status: st, side: 'Both', inv: b.inv, gstin: b.gstin, src: b.src, portalSrc: p.src, booksTaxable: b.taxable, portalTaxable: p.taxable, booksTax: tax(b), portalTax: tax(p), diffTaxable: dv, diffTax: dt, note: note.join('; ') });
  });
  P.forEach(function (p) { if (used[p._i] || dupP[p._i]) return; res.push({ status: 'Missing in Books', side: 'GST data', inv: p.inv, gstin: p.gstin, src: '', portalSrc: p.src, booksTaxable: '', portalTaxable: p.taxable, booksTax: '', portalTax: tax(p), note: 'In GST data but not in books: ITC cannot be taken until booked / eligibility reviewed' }); });
  // manual review: invalid GSTIN
  res.forEach(function (r) { if (r.gstin && !gstinOk(r.gstin) && r.status !== 'Duplicate record') { r.note = (r.note ? r.note + '; ' : '') + 'GSTIN fails checksum'; r.manual = true; } });
  var sum = {}; res.forEach(function (r) { sum[r.status] = (sum[r.status] || 0) + 1; });
  var totals = { booksTaxable: r2(books.reduce(function (a, r) { return a + r.taxable; }, 0)), portalTaxable: r2(portal.reduce(function (a, r) { return a + r.taxable; }, 0)), booksTax: r2(books.reduce(function (a, r) { return a + tax(r); }, 0)), portalTax: r2(portal.reduce(function (a, r) { return a + tax(r); }, 0)) };
  totals.diffTaxable = r2(totals.booksTaxable - totals.portalTaxable); totals.diffTax = r2(totals.booksTax - totals.portalTax);
  return { rows: res, summary: sum, totals: totals, manualReview: res.filter(function (r) { return r.manual || r.status === 'Mismatch' || r.status === 'Duplicate record'; }).length };
}
// ITC: eligible (books, itc != N) vs claimed
function itcCompare(eligible, claimed) { var d = {}; H.forEach(function (h) { d[h] = r2(eligible[h] - claimed[h]); }); return { eligible: eligible, claimed: claimed, diff: d, excessClaim: H.filter(function (h) { return d[h] < 0; }) }; }
// ---- JSON importers (GST portal downloads) -------------------------------------------------------------
function parseGSTR1JSON(j) { // portal GSTR-1 JSON -> normalised sales rows
  var out = [], dt = function (s) { return isoDate(s); };
  (j.b2b || []).forEach(function (c) { (c.inv || []).forEach(function (iv) { (iv.itms || []).forEach(function (it) { var d = it.itm_det || {}; out.push({ inv: iv.inum, date: dt(iv.idt), gstin: c.ctin, pos: iv.pos, stype: /SEW/.test(iv.inv_typ || '') ? (/WOP/.test(iv.inv_typ) ? 'sez_lut' : 'sez_pay') : 'b2b', doc: 'inv', taxable: d.txval, rate: d.rt, igst: d.iamt, cgst: d.camt, sgst: d.samt, cess: d.csamt, rchrg: iv.rchrg }); }); }); });
  (j.b2cl || []).forEach(function (p) { (p.inv || []).forEach(function (iv) { (iv.itms || []).forEach(function (it) { var d = it.itm_det || {}; out.push({ inv: iv.inum, date: dt(iv.idt), pos: p.pos, stype: 'b2c', doc: 'inv', taxable: d.txval, rate: d.rt, igst: d.iamt, cess: d.csamt }); }); }); });
  (j.b2cs || []).forEach(function (b) { out.push({ inv: 'B2CS-' + b.pos + '-' + b.rt, date: '', pos: b.pos, stype: 'b2c', doc: 'inv', taxable: b.txval, rate: b.rt, igst: b.iamt, cgst: b.camt, sgst: b.samt, cess: b.csamt, _summary: true }); });
  (j.cdnr || []).forEach(function (c) { (c.nt || c.inv || []).forEach(function (nt) { (nt.itms || []).forEach(function (it) { var d = it.itm_det || {}; out.push({ inv: nt.nt_num, date: dt(nt.nt_dt), gstin: c.ctin, pos: nt.pos, stype: 'b2b', doc: nt.ntty === 'C' ? 'cn' : 'dn', taxable: d.txval, rate: d.rt, igst: d.iamt, cgst: d.camt, sgst: d.samt, cess: d.csamt }); }); }); });
  (j.exp || []).forEach(function (e) { (e.inv || []).forEach(function (iv) { (iv.itms || []).forEach(function (it) { out.push({ inv: iv.inum, date: dt(iv.idt), pos: '96', stype: e.exp_typ === 'WOPAY' ? 'exp_lut' : 'exp_pay', doc: 'inv', taxable: it.txval, rate: it.rt, igst: it.iamt, cess: it.csamt }); }); }); });
  return out;
}
function parseGSTR2BJSON(j) { // portal GSTR-2B JSON (data.docdata.b2b etc.)
  var d = (j.data && j.data.docdata) || j.docdata || {}, out = [];
  (d.b2b || []).forEach(function (s) { (s.inv || []).forEach(function (iv) { out.push({ inv: iv.inum, date: isoDate(iv.dt), gstin: s.ctin, party: s.trdnm, pos: iv.pos, doc: 'inv', taxable: iv.txval, igst: iv.igst, cgst: iv.cgst, sgst: iv.sgst, cess: iv.cess, rchrg: iv.rev, itc: iv.itcavl, hsn: '' }); }); });
  (d.cdnr || []).forEach(function (s) { (s.nt || []).forEach(function (nt) { out.push({ inv: nt.ntnum, date: isoDate(nt.dt), gstin: s.ctin, party: s.trdnm, doc: nt.typ === 'C' ? 'cn' : 'dn', taxable: nt.txval, igst: nt.igst, cgst: nt.cgst, sgst: nt.sgst, cess: nt.cess, itc: nt.itcavl }); }); });
  return out;
}
var API = { r2: r2, n: n, gstinOk: gstinOk, hsnOk: hsnOk, isoDate: isoDate, STATES: STATES, ALIAS: ALIAS, autoMap: autoMap, applyMap: applyMap, normRow: normRow, computeGSTR1: computeGSTR1, gstr1JSON: gstr1JSON, computeGSTR3B: computeGSTR3B, lateFee: lateFee, interest: interest, rule42: rule42, rule43: rule43, reconcile: reconcile, itcCompare: itcCompare, parseGSTR1JSON: parseGSTR1JSON, parseGSTR2BJSON: parseGSTR2BJSON, rateAllowed: rateAllowed, inPeriod: inPeriod, vadd: vadd, vsub: vsub, vsum: vsum, V: V };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.GW = API;
})(typeof window !== 'undefined' ? window : this);
