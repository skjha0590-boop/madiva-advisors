/* MADIVA GST report builders. Excel via ExcelJS, PDF via jsPDF + autotable. Work in browser and Node. Working papers only: not a return, not filed, not signed. */
(function (root) {
'use strict';
var NAVY = 'FF0B2545', GOLD = 'FFC9A227', LIGHT = 'FFF3F0E6', GREY = 'FFEEEEEE';
var INR = '#,##,##0.00;[Red]-#,##,##0.00';
function status(D) { return D.approval && D.approval.by ? 'APPROVED BY ' + D.approval.by + ' on ' + D.approval.at + ' (working paper: not filed)' : 'DRAFT: NOT APPROVED, NOT FILED'; }
function per(D) { return D.fp.slice(0, 2) + '/' + D.fp.slice(2); }
function head(ws, D, title, ncol) {
  ws.mergeCells(1, 1, 1, ncol); var c = ws.getCell(1, 1); c.value = 'MADIVA ARTHNITI ADVISORS LLP'; c.font = { bold: true, size: 14, color: { argb: 'FFFFFFFF' } }; c.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: NAVY } }; c.alignment = { vertical: 'middle' };
  ws.getRow(1).height = 24;
  ws.mergeCells(2, 1, 2, ncol); c = ws.getCell(2, 1); c.value = title; c.font = { bold: true, size: 12, color: { argb: NAVY } }; c.border = { bottom: { style: 'medium', color: { argb: GOLD } } };
  ws.getCell(3, 1).value = 'Client: ' + D.client.name + '   |   GSTIN: ' + D.client.gstin + '   |   Return period: ' + per(D) + '   |   ' + status(D); ws.getCell(3, 1).font = { size: 9, italic: true };
  ws.mergeCells(3, 1, 3, ncol);
  return 5;
}
function hdr(ws, r, cols) { cols.forEach(function (t, i) { var c = ws.getCell(r, i + 1); c.value = t; c.font = { bold: true, color: { argb: 'FFFFFFFF' }, size: 10 }; c.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: NAVY } }; c.alignment = { wrapText: true, vertical: 'middle', horizontal: i ? 'center' : 'left' }; c.border = { bottom: { style: 'thin', color: { argb: GOLD } } }; }); ws.getRow(r).height = 28; }
function rowv(ws, r, vals, o) { o = o || {}; vals.forEach(function (v, i) { var c = ws.getCell(r, i + 1); c.value = v; if (typeof v === 'number') { c.numFmt = INR; c.alignment = { horizontal: 'right' }; } if (o.bold) c.font = { bold: true }; if (o.total) { c.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: LIGHT } }; c.border = { top: { style: 'thin' }, bottom: { style: 'double' } }; } }); }
function widths(ws, w) { w.forEach(function (x, i) { ws.getColumn(i + 1).width = x; }); }
function footer(ws, r, ncol) { ws.mergeCells(r, 1, r, ncol); ws.getCell(r, 1).value = 'Working paper prepared from data supplied by the client. Figures are not a filed return, have not been uploaded to the GST Portal and are subject to review and approval by the responsible professional. Rates and thresholds depend on the user-maintained rate master/notification entries.'; ws.getCell(r, 1).font = { size: 8, italic: true }; ws.getCell(r, 1).alignment = { wrapText: true }; ws.getRow(r).height = 30; }
function page(ws, land) { ws.pageSetup = { paperSize: 9, orientation: land ? 'landscape' : 'portrait', fitToPage: true, fitToWidth: 1, fitToHeight: 0 }; ws.headerFooter = { oddFooter: '&LMADIVA ARTHNITI ADVISORS LLP - Working paper&CPage &P of &N&R&D' }; }
function sheet(wb, D, name, title, cols, rows, w, opt) {
  opt = opt || {}; var ws = wb.addWorksheet(name, { views: [{ state: 'frozen', ySplit: 5 }] }); var r = head(ws, D, title, cols.length); hdr(ws, r, cols); var first = r + 1;
  rows.forEach(function (v, i) { rowv(ws, first + i, v, {}); });
  r = first + rows.length;
  if (opt.totals) { var t = ['Total']; for (var c = 1; c < cols.length; c++) { if (opt.totals.indexOf(c) >= 0) { var L = colL(c + 1); t.push({ formula: 'SUM(' + L + first + ':' + L + (r - 1 < first ? first : r - 1) + ')', result: rows.reduce(function (a, v) { return a + (typeof v[c] === 'number' ? v[c] : 0); }, 0) }); } else t.push(''); } rowv(ws, r, t, { bold: true, total: true }); t.forEach(function (v, i) { if (v && v.formula) ws.getCell(r, i + 1).numFmt = INR; }); r++; }
  if (!rows.length) { ws.getCell(first, 1).value = 'No records'; }
  widths(ws, w); ws.autoFilter = { from: { row: 5, column: 1 }, to: { row: 5, column: cols.length } }; footer(ws, r + 2, cols.length); page(ws, cols.length > 7); return ws;
}
function colL(n) { var s = ''; while (n > 0) { var m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); } return s; }
function nz(x) { return typeof x === 'number' ? x : (x === '' || x == null ? '' : x); }
function buildExcel(ExcelJS, D) {
  var wb = new ExcelJS.Workbook(); wb.creator = 'MADIVA ARTHNITI ADVISORS LLP'; wb.created = new Date(); wb.title = 'GST working papers ' + per(D) + ' ' + D.client.name;
  var R1 = D.r1, W = D.w3b;
  // Cover
  var ws = wb.addWorksheet('Cover'); head(ws, D, 'GST RETURN WORKING PAPERS', 4); widths(ws, [34, 30, 20, 20]);
  var info = [['Client', D.client.name], ['GSTIN', D.client.gstin], ['Return period (MM/YYYY)', per(D)], ['Status', status(D)], ['Source rows (sales)', R1.counts.source_rows], ['Lines computed', R1.counts.computed_lines], ['Exceptions (all)', R1.counts.exceptions], ['Exceptions (errors)', R1.counts.errors], ['Rate master entries', (D.cfg.rateMaster || []).length], ['Prepared', D.generated], ['Approval', D.approval && D.approval.by ? D.approval.by + ' / ' + D.approval.at : 'Pending']];
  info.forEach(function (x, i) { ws.getCell(5 + i, 1).value = x[0]; ws.getCell(5 + i, 1).font = { bold: true }; ws.getCell(5 + i, 2).value = x[1]; });
  ws.getCell(18, 1).value = 'Sheets: GSTR-1 Working, GSTR-1 Invoices, HSN Summary, GSTR-3B Working, GST Liability Summary, Sales vs GSTR-1, Purchase vs GSTR-2B, ITC Mismatch, Vendor GSTIN-wise, Month-wise Summary, Exceptions, Audit Log.'; ws.mergeCells(18, 1, 18, 4); ws.getCell(18, 1).alignment = { wrapText: true }; ws.getRow(18).height = 45; footer(ws, 20, 4); page(ws);
  // GSTR-1 working
  var T = R1.totals, sec = function (n, a) { return [n, a.length, a.reduce(function (s, x) { return s + x.txval; }, 0), a.reduce(function (s, x) { return s + x.iamt; }, 0), a.reduce(function (s, x) { return s + x.camt; }, 0), a.reduce(function (s, x) { return s + x.samt; }, 0), a.reduce(function (s, x) { return s + x.csamt; }, 0)]; };
  var rows = [sec('4A B2B (incl. RCM flag in invoices)', R1.b2b), sec('5 B2C Large', R1.b2cl), ['7 B2C Others', R1.b2cs.length, R1.b2cs.reduce(function (s, x) { return s + x.txval; }, 0), R1.b2cs.reduce(function (s, x) { return s + x.iamt; }, 0), R1.b2cs.reduce(function (s, x) { return s + x.camt; }, 0), R1.b2cs.reduce(function (s, x) { return s + x.samt; }, 0), R1.b2cs.reduce(function (s, x) { return s + x.csamt; }, 0)], sec('6A Exports', R1.exp), sec('6B SEZ', R1.sez), sec('9B CDNR (credit/debit notes, registered)', R1.cdnr), sec('9B CDNUR', R1.cdnur), ['8 Nil rated', '', R1.nil.reduce(function (s, x) { return s + x.nil; }, 0), 0, 0, 0, 0], ['8 Exempted', '', R1.nil.reduce(function (s, x) { return s + x.expt; }, 0), 0, 0, 0, 0], ['8 Non-GST', '', R1.nil.reduce(function (s, x) { return s + x.ngsup; }, 0), 0, 0, 0, 0]];
  rows = rows.map(function (r) { return r.map(function (v, i) { return i === 1 ? (v === '' ? '' : v) : v; }); });
  var w1 = sheet(wb, D, 'GSTR-1 Working', 'GSTR-1 WORKING: table-wise summary (credit notes shown with sign in their own table)', ['Table', 'Records', 'Taxable value', 'IGST', 'CGST', 'SGST/UTGST', 'Cess'], rows, [44, 10, 18, 16, 16, 16, 12]);
  var rr = 5 + rows.length + 2; ['Outward taxable (net of CN/DN, excl. zero-rated)', 'Zero-rated (exports + SEZ)', 'Total liability (taxable + zero-rated)'].forEach(function (n, i) { var t = i === 0 ? T.taxable : i === 1 ? T.zero : T.tot; rowv(w1, rr + i, [n, '', t.txval, t.iamt, t.camt, t.samt, t.csamt], { bold: true, total: true }); });
  // invoices
  var inv = []; ['b2b', 'b2cl', 'exp', 'sez', 'cdnr', 'cdnur'].forEach(function (k) { R1[k].forEach(function (l) { inv.push([k.toUpperCase(), l.inv, l.date, l.ctin, l.party || '', l.pos, l.doc === 'cn' ? 'Credit note' : l.doc === 'dn' ? 'Debit note' : 'Invoice', l.hsn, l.rate, l.txval, l.iamt, l.camt, l.samt, l.csamt, l.src]); }); });
  sheet(wb, D, 'GSTR-1 Invoices', 'GSTR-1 INVOICE-WISE (source row shown for traceability)', ['Table', 'Document no.', 'Date', 'GSTIN', 'Party', 'POS', 'Type', 'HSN/SAC', 'Rate %', 'Taxable', 'IGST', 'CGST', 'SGST', 'Cess', 'Source row'], inv, [8, 16, 12, 18, 24, 6, 12, 10, 8, 14, 12, 12, 12, 10, 9], { totals: [9, 10, 11, 12, 13] });
  sheet(wb, D, 'HSN Summary', 'HSN-WISE SUMMARY OF OUTWARD SUPPLIES (Table 12)', ['HSN/SAC', 'Description', 'UQC', 'Quantity', 'Rate %', 'Total value', 'Taxable', 'IGST', 'CGST', 'SGST', 'Cess'], R1.hsn.map(function (h) { return [h.hsn, h.desc, h.uqc, h.qty, h.rate, h.val, h.txval, h.iamt, h.camt, h.samt, h.csamt]; }), [12, 28, 7, 10, 8, 14, 14, 12, 12, 12, 10], { totals: [5, 6, 7, 8, 9, 10] });
  // 3B working in firm layout
  var w3 = wb.addWorksheet('GSTR-3B Working', { views: [{ state: 'frozen', ySplit: 5 }] }); var r = head(w3, D, 'STATEMENT OF GSTR-3B (WORKING SHEET LAYOUT)', 6); widths(w3, [46, 16, 16, 16, 16, 16]);
  var H = function (t) { hdr(w3, r, [t, 'IGST', 'CGST', 'SGST/UTGST', 'Cess', 'Total']); r++; };
  var L = function (n, v, b) { rowv(w3, r, [n, v.i, v.c, v.s, v.cs, Math.round((v.i + v.c + v.s + v.cs) * 100) / 100], b); r++; };
  var o = D.in3b.out || {}, g = function (k) { var x = o[k] || {}; return { i: x.iamt || 0, c: x.camt || 0, s: x.samt || 0, cs: x.csamt || 0 }; };
  H('3.1 Outward and RCM supplies (tax)'); L('(a) Outward taxable supplies', g('taxable')); L('(b) Zero rated', g('zero')); L('(d) Inward supplies liable to reverse charge', W.t31d); L('Total liability (incl. RCM)', { i: W.liability.i + W.rcmLiability.i, c: W.liability.c + W.rcmLiability.c, s: W.liability.s + W.rcmLiability.s, cs: W.liability.cs + W.rcmLiability.cs }, { bold: true, total: true });
  r++; H('4. Eligible ITC'); L('(A) ITC available (incl. imports, ISD, misc.)', W.itc.A); L('RCM ITC (4A(3))', W.itc.rcmItc); L('(B) ITC reversed (rules 38/42/43, others)', W.itc.B); L('(C) Net ITC available', W.itc.net, { bold: true, total: true }); L('Ineligible ITC (information)', W.itc.ineligible);
  r++; H('Set-off (s.49, rule 88A order)'); var u = W.setoff.creditUsed;
  rowv(w3, r++, ['IGST credit used (IGST / CGST / SGST)', u.i.i, u.i.c, u.i.s, '', '']); rowv(w3, r++, ['CGST credit used (CGST / IGST)', u.c.i, u.c.c, '', '', '']); rowv(w3, r++, ['SGST credit used (SGST / IGST)', u.s.i, '', u.s.s, '', '']); rowv(w3, r++, ['Cess credit used', '', '', '', u.cs, '']);
  L('Tax payable in cash after credit (other than RCM)', W.setoff.payableCash); L('Closing credit carried forward', W.setoff.closingCredit);
  r++; H('Cash payment'); L('RCM tax (cash only)', W.cash.components.rcm); L('Late fee', W.cash.components.lateFee); L('Interest', W.cash.components.interest); L('Total payable in cash', W.cash.due, { bold: true }); L('Opening cash ledger balance', W.cash.opening); L('Cash ledger used', W.cash.used); L('CHALLAN REQUIRED (shortfall)', W.cash.shortfall, { bold: true, total: true });
  r++; w3.getCell(r, 1).value = 'Total challan amount'; w3.getCell(r, 2).value = W.challanTotal; w3.getCell(r, 2).numFmt = INR; w3.getCell(r, 1).font = { bold: true };
  if (W.setoff.warnings.length) { r += 2; W.setoff.warnings.forEach(function (x) { w3.getCell(r, 1).value = 'NOTE: ' + x; w3.getCell(r++, 1).font = { color: { argb: 'FFB00020' } }; }); }
  footer(w3, r + 2, 6); page(w3);
  // liability summary
  sheet(wb, D, 'GST Liability Summary', 'GST LIABILITY SUMMARY', ['Head', 'Outward tax', 'RCM tax', 'Net ITC', 'Credit used', 'Cash payable'], ['i', 'c', 's', 'cs'].map(function (h, i) { var used = h === 'i' ? u.i.i + u.c.i + u.s.i : h === 'c' ? u.i.c + u.c.c : h === 's' ? u.i.s + u.s.s : u.cs; return [['IGST', 'CGST', 'SGST/UTGST', 'Cess'][i], W.liability[h], W.rcmLiability[h], W.itc.net[h], Math.round(used * 100) / 100, W.cash.due[h]]; }), [20, 16, 16, 16, 16, 16], { totals: [1, 2, 3, 4, 5] });
  // reconciliations
  var rec = function (name, title, rc, a, b) { var rw = (rc ? rc.rows : []).map(function (x) { return [x.status, x.inv, x.gstin, nz(x.booksTaxable), nz(x.portalTaxable), nz(x.diffTaxable), nz(x.booksTax), nz(x.portalTax), nz(x.diffTax), x.note || '']; }); sheet(wb, D, name, title + (rc ? '   [Summary: ' + Object.keys(rc.summary).map(function (k) { return k + ' ' + rc.summary[k]; }).join(', ') + ']' : '   (no data imported)'), ['Status', 'Document no.', 'GSTIN', a + ' taxable', b + ' taxable', 'Diff taxable', a + ' tax', b + ' tax', 'Diff tax', 'Remark / action'], rw, [18, 16, 18, 14, 14, 12, 12, 12, 12, 60]); };
  rec('Sales vs GSTR-1', 'SALES REGISTER (BOOKS) vs GSTR-1 DATA', D.recSales, 'Books', 'GSTR-1');
  rec('Purchase vs GSTR-2B', 'PURCHASE REGISTER (BOOKS) vs GSTR-2B', D.recPurch, 'Books', 'GSTR-2B');
  var mm = (D.recPurch ? D.recPurch.rows : []).filter(function (x) { return x.status !== 'Exact match'; }).map(function (x) { return [x.status, x.inv, x.gstin, nz(x.booksTax), nz(x.portalTax), nz(x.diffTax), x.note || '']; });
  sheet(wb, D, 'ITC Mismatch', 'ITC MISMATCH: books vs GSTR-2B (eligibility under s.16/17 is a separate legal review; not assumed)', ['Status', 'Document no.', 'GSTIN', 'ITC per books', 'ITC per GSTR-2B', 'Difference', 'Remark'], mm, [18, 16, 18, 14, 14, 12, 60], { totals: [3, 4, 5] });
  var vm = {}; (D.recPurch ? D.recPurch.rows : []).forEach(function (x) { var k = x.gstin || '(blank)'; var v = vm[k] = vm[k] || { n: 0, b: 0, p: 0 }; v.n++; v.b += +x.booksTax || 0; v.p += +x.portalTax || 0; });
  sheet(wb, D, 'Vendor GSTIN-wise', 'VENDOR (GSTIN)-WISE TAX: books vs GSTR-2B', ['GSTIN', 'Documents', 'Tax per books', 'Tax per GSTR-2B', 'Difference'], Object.keys(vm).sort().map(function (k) { return [k, vm[k].n, Math.round(vm[k].b * 100) / 100, Math.round(vm[k].p * 100) / 100, Math.round((vm[k].b - vm[k].p) * 100) / 100]; }), [22, 11, 16, 16, 16], { totals: [2, 3, 4] });
  sheet(wb, D, 'Month-wise Summary', 'MONTH-WISE GST SUMMARY (periods saved for this client in this browser)', ['Period', 'Taxable (3.1a)', 'IGST', 'CGST', 'SGST', 'Net ITC (total)', 'Cash challan', 'Status'], (D.monthly || []).map(function (m) { return [m.period, m.taxable, m.igst, m.cgst, m.sgst, m.itc, m.challan, m.status]; }), [12, 16, 14, 14, 14, 16, 14, 40], { totals: [1, 2, 3, 4, 5, 6] });
  sheet(wb, D, 'Exceptions', 'EXCEPTION REGISTER (source row, issue, severity)', ['Source row', 'Document no.', 'Severity', 'Code', 'Issue'], R1.exceptions.map(function (e) { return [e.src === '' ? '' : String(e.src), e.inv, e.sev, e.code, e.msg]; }), [10, 16, 10, 20, 100]);
  sheet(wb, D, 'Audit Log', 'AUDIT LOG (actions recorded in this browser for this client/period)', ['Time', 'User', 'Action', 'Detail'], (D.audit || []).map(function (a) { return [a.t, a.u, a.a, a.d]; }), [22, 18, 22, 90]);
  return wb;
}
// ---------- PDF
function buildPDF(jsPDFCtor, D, autoTable) {
  var doc = new jsPDFCtor({ unit: 'mm', format: 'a4' }); var R1 = D.r1, W = D.w3b, y;
  doc.setProperties({ title: 'GST working papers ' + per(D) + ' - ' + D.client.name, author: 'MADIVA ARTHNITI ADVISORS LLP', subject: 'GST working paper (not a filed return)', keywords: 'GSTR-1, GSTR-3B, reconciliation' });
  var navy = [11, 37, 69], gold = [201, 162, 39];
  var cover = function () { doc.setFillColor.apply(doc, navy); doc.rect(0, 0, 210, 40, 'F'); doc.setTextColor(255); doc.setFontSize(18); doc.text('MADIVA ARTHNITI ADVISORS LLP', 14, 18); doc.setFontSize(11); doc.setTextColor.apply(doc, gold); doc.text('GST RETURN WORKING PAPERS', 14, 28); doc.setDrawColor.apply(doc, gold); doc.setLineWidth(1); doc.line(14, 33, 196, 33); doc.setTextColor(0); doc.setFontSize(11); y = 52; [['Client', D.client.name], ['GSTIN', D.client.gstin], ['Return period', per(D)], ['Status', status(D)], ['Prepared', D.generated]].forEach(function (x) { doc.setFont(undefined, 'bold'); doc.text(x[0], 14, y); doc.setFont(undefined, 'normal'); doc.text(doc.splitTextToSize(String(x[1]), 140), 55, y); y += 8; }); y += 6; };
  cover();
  var fm = function (n) { return typeof n === 'number' ? n.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : (n == null ? '' : String(n)); };
  var tbl = function (title, cols, rows, o) { o = o || {}; if (y > 250) { doc.addPage(); y = 20; } doc.setFontSize(11); doc.setFont(undefined, 'bold'); doc.setTextColor.apply(doc, navy); doc.text(title, 14, y); y += 3; autoTable(doc, { startY: y, head: [cols], body: rows.map(function (r) { return r.map(fm); }), styles: { fontSize: o.fs || 8, cellPadding: 1.4 }, headStyles: { fillColor: navy, textColor: 255 }, alternateRowStyles: { fillColor: [247, 244, 234] }, columnStyles: o.cs || {}, margin: { left: 14, right: 14 }, didDrawPage: function () { } }); y = doc.lastAutoTable.finalY + 8; doc.setTextColor(0); };
  var T = R1.totals, num = { 1: { halign: 'right' }, 2: { halign: 'right' }, 3: { halign: 'right' }, 4: { halign: 'right' }, 5: { halign: 'right' }, 6: { halign: 'right' } };
  tbl('1. GSTR-1 working: totals', ['Category', 'Taxable', 'IGST', 'CGST', 'SGST', 'Cess'], [['Outward taxable (net of CN/DN)', T.taxable.txval, T.taxable.iamt, T.taxable.camt, T.taxable.samt, T.taxable.csamt], ['Zero-rated (export/SEZ)', T.zero.txval, T.zero.iamt, T.zero.camt, T.zero.samt, T.zero.csamt], ['Total liability', T.tot.txval, T.tot.iamt, T.tot.camt, T.tot.samt, T.tot.csamt], ['Nil rated', T.nil, '', '', '', ''], ['Exempted', T.exempt, '', '', '', ''], ['Non-GST', T.nongst, '', '', '', '']], { cs: { 1: { halign: 'right' }, 2: { halign: 'right' }, 3: { halign: 'right' }, 4: { halign: 'right' }, 5: { halign: 'right' } } });
  tbl('2. GSTR-1 table-wise record count', ['Table', 'Records'], [['4A B2B', R1.b2b.length], ['5 B2CL', R1.b2cl.length], ['7 B2CS (rate/POS groups)', R1.b2cs.length], ['6A Exports', R1.exp.length], ['6B SEZ', R1.sez.length], ['9B CDNR', R1.cdnr.length], ['9B CDNUR', R1.cdnur.length], ['12 HSN lines', R1.hsn.length], ['13 Document series', R1.docs.length]].map(function (x) { return [x[0], String(x[1])]; }));
  tbl('3. HSN summary', ['HSN/SAC', 'Rate', 'Taxable', 'IGST', 'CGST', 'SGST'], R1.hsn.map(function (h) { return [h.hsn, h.rate, h.txval, h.iamt, h.camt, h.samt]; }), { cs: num });
  var Z = function (v) { return [v.i, v.c, v.s, v.cs]; };
  tbl('4. GSTR-3B working', ['Item', 'IGST', 'CGST', 'SGST', 'Cess'], [['Outward tax 3.1(a)+(b)', W.liability.i, W.liability.c, W.liability.s, W.liability.cs], ['RCM tax 3.1(d)'].concat(Z(W.rcmLiability)), ['Net ITC 4(C)'].concat(Z(W.itc.net)), ['Tax payable in cash after credit'].concat(Z(W.setoff.payableCash)), ['Closing credit'].concat(Z(W.setoff.closingCredit)), ['Total cash payable (incl. RCM, fee, interest)'].concat(Z(W.cash.due)), ['CHALLAN REQUIRED'].concat(Z(W.cash.shortfall))], { cs: { 1: { halign: 'right' }, 2: { halign: 'right' }, 3: { halign: 'right' }, 4: { halign: 'right' } } });
  var rs = function (rc) { return rc ? Object.keys(rc.summary).map(function (k) { return [k, String(rc.summary[k])]; }) : [['No data imported', '']]; };
  tbl('5. Sales (books) vs GSTR-1 data', ['Status', 'Count'], rs(D.recSales)); tbl('6. Purchases (books) vs GSTR-2B', ['Status', 'Count'], rs(D.recPurch));
  var ex = R1.exceptions.slice(0, 80).map(function (e) { return [e.src === '' ? '-' : String(e.src), e.inv, e.sev, e.code, e.msg]; });
  tbl('7. Exceptions (' + R1.exceptions.length + (R1.exceptions.length > 80 ? ', first 80 shown; full list in Excel' : '') + ')', ['Row', 'Doc', 'Severity', 'Code', 'Issue'], ex.length ? ex : [['', '', '', '', 'None']], { fs: 7, cs: { 4: { cellWidth: 85 } } });
  var n = doc.getNumberOfPages(); for (var i = 1; i <= n; i++) { doc.setPage(i); doc.setFontSize(8); doc.setTextColor(90); doc.text('MADIVA ARTHNITI ADVISORS LLP | Working paper: not a filed return | ' + status(D), 14, 290); doc.text('Page ' + i + ' of ' + n, 196, 290, { align: 'right' }); }
  return doc;
}
var API = { buildExcel: buildExcel, buildPDF: buildPDF };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.GWR = API;
})(typeof window !== 'undefined' ? window : this);
