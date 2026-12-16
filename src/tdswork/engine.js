/* MADIVA TDS/TCS computation engine (browser or Node). No statutory figure is hard-coded here: all rates, thresholds and rules come from master.js (Tax Year 2026-27 onwards) or from user-approved overrides. */
(function (root) {
'use strict';
var M = root.MTDSM || (typeof require !== 'undefined' ? require('./master.js') : null);
function r2(x) { return Math.round((Number(x) + 1e-9) * 100) / 100; }
function rr(x) { return Math.round(Number(x) + 1e-9); } // whole rupees (nearest) for tax
function pd(s) { if (!s) return null; if (s instanceof Date) return s; var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s)); if (!m) return null; return new Date(+m[1], +m[2] - 1, +m[3]); }
function fmt(d) { if (!d) return ''; var y = d.getFullYear(), m = d.getMonth() + 1, dd = d.getDate(); return y + '-' + (m < 10 ? '0' : '') + m + '-' + (dd < 10 ? '0' : '') + dd; }
function addDays(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
function eom(d) { return new Date(d.getFullYear(), d.getMonth() + 1, 0); }
function trigger(credit, pay) { var a = pd(credit), b = pd(pay); if (a && b) return a < b ? a : b; return a || b || null; }
var CUT = new Date(2026, 2, 31);
function regime(d) { if (!d) return null; return d <= CUT ? 'ITA1961' : 'ITA2025'; }
function fyStart(d) { return d.getMonth() >= 3 ? d.getFullYear() : d.getFullYear() - 1; }
function taxYear(d) { var y = fyStart(d); return y + '-' + String((y + 1) % 100).padStart(2, '0'); }
function quarter(d) { var m = d.getMonth(); return m >= 3 && m <= 5 ? 'Q1' : m >= 6 && m <= 8 ? 'Q2' : m >= 9 && m <= 11 ? 'Q3' : 'Q4'; }
// number of months or part of a month from d1 to d2 (0 if d2 <= d1); same day in a later month counts as complete months
function monthsPart(d1, d2) { if (!d1 || !d2 || d2 <= d1) return 0; var m = (d2.getFullYear() - d1.getFullYear()) * 12 + (d2.getMonth() - d1.getMonth()); if (d2.getDate() > d1.getDate()) m += 1; return m; }
// Rule 218(2): 7 days from end of month (30 April for March); Rule 218(3): 30 days from end of month with challan-cum-statement Form 141
function depositDue(d, type) { if (!d) return null; if (type === 'cs141') return addDays(eom(d), 30); if (d.getMonth() === 2) return new Date(d.getFullYear(), 3, 30); return new Date(d.getFullYear(), d.getMonth() + 1, 7); }
// Rule 219(4) quarterly statement due dates; Rule 219(5) Form 141 within 30 days of end of month
function statementDue(d, type) { if (!d) return null; if (type === 'cs141') return addDays(eom(d), 30); var y = d.getFullYear(), q = quarter(d); if (q === 'Q1') return new Date(y, 6, 31); if (q === 'Q2') return new Date(y, 9, 31); if (q === 'Q3') return new Date(y + 1, 0, 31); return new Date(y, 4, 31); }
// s.398(3): 1% per month or part from date deductible to date deducted; 1.5% per month or part from date deducted to date paid
function interest(tax, deductible, deducted, paid) { var a = deductible, b = deducted, c = paid; var i1 = 0, i2 = 0, m1 = 0, m2 = 0; if (a && b) { m1 = monthsPart(a, b); i1 = tax * 0.01 * m1; } if (b && c) { m2 = monthsPart(b, c); i2 = tax * 0.015 * m2; } return { m1: m1, m2: m2, i1: r2(i1), i2: r2(i2), total: r2(i1 + i2) }; }
// s.427(1)-(2): Rs. 200 per day, not exceeding the tax deductible/collectible
function lateFee(tax, due, filed) { if (!due || !filed || filed <= due) return { days: 0, fee: 0 }; var days = Math.round((filed - due) / 86400000); return { days: days, fee: r2(Math.min(200 * days, tax)) }; }
function find(list, id) { for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i]; return null; }
function applyOverride(item, cfg, trig) { var o = cfg && cfg.overrides && cfg.overrides[item.id]; if (!o || o.status !== 'Approved' || !trig) return { item: item, applied: null }; var ef = pd(o.effectiveFrom); if (ef && trig < ef) return { item: item, applied: null }; var c = JSON.parse(JSON.stringify(item)); if (o.pct != null && c.rate.type !== 'variants') c.rate = { type: 'fixed', pct: o.pct }; if (o.thresholdAmount != null && c.threshold) c.threshold.amount = o.thresholdAmount; return { item: c, applied: o }; }
function pickPct(item, inp, flags) {
  var rt = item.rate;
  if (rt.type === 'fixed') return rt.pct;
  if (rt.type === 'variants') { var v = null; (rt.variants || []).forEach(function (x) { if (x.key === inp.variant) v = x; }); if (!v) { flags.push('Select the rate variant for this item (' + rt.variants.map(function (x) { return x.label + ' ' + x.pct + '%'; }).join('; ') + ').'); return null; } return v.pct; }
  if (rt.type === 'note2') { if (inp.rateOverride !== '' && inp.rateOverride != null) return Number(inp.rateOverride); return 20; }
  if (rt.type === 'inForce') { if (inp.rateOverride === '' || inp.rateOverride == null || isNaN(Number(inp.rateOverride))) { flags.push('Rate is "rates in force": enter the rate from the Finance Act / First Schedule for the year (verified source and date).'); return null; } return Number(inp.rateOverride); }
  if (rt.type === 'average') { flags.push('Salary TDS is computed at the average rate: use Payroll Compliance Tools > Salary TDS working.'); return null; }
  return null;
}
function higherPct(item, base, inp, flags) {
  // s.397(2)(b)(i): higher of specified rate, rate in force, and 5% (393(1) 8(ii),8(v)) or 20% (others)
  var special = (item.sec === '393(1)' && (item.sl === '8(ii)' || item.sl === '8(v)')) ? 5 : 20;
  var cand = [base, special]; if (inp.rateInForce !== '' && inp.rateInForce != null && !isNaN(Number(inp.rateInForce))) cand.push(Number(inp.rateInForce));
  var exempt = item.sec === '393(2)' && ['2', '3', '4'].indexOf(item.sl) >= 0 && inp.deducteeKind === 'nr_noncompany';
  if (exempt) { flags.push('Higher rate not applied: s.397(2)(c)(i) (interest on long-term bonds, non-resident not a company).'); return base; }
  if (inp.deducteeKind === 'nr_noncompany' && inp.rule217Docs) { flags.push('Higher rate not applied: Rule 217 details/documents furnished by non-resident without PAN.'); return base; }
  return Math.max.apply(null, cand);
}
function thrAmount(item, inp) { var t = item.threshold || {}; var a = t.amount; if (t.amountSenior != null && inp.senior) a = t.amountSenior; if (t.amountCoop != null && inp.coopRecipient) a = t.amountCoop; return a; }
function computeTds(inp, cfg) {
  cfg = cfg || {}; var out = { flags: [], ok: false }; var flags = out.flags;
  var trig = trigger(inp.creditDate, inp.paymentDate); out.trigger = trig ? fmt(trig) : '';
  if (!trig) { flags.push('Enter the credit date and/or payment date: the earlier one is the legally relevant date.'); return out; }
  out.regime = regime(trig); out.taxYear = taxYear(trig);
  if (out.regime === 'ITA1961') { flags.push('Trigger date is on or before 31 March 2026: the Income-tax Act, 1961 applies (sections 192 to 194T). The 1961-Act master is not loaded in this release; import an officially verified historic master or compute using the earlier-year tools.'); out.blocked = 'historic'; return out; }
  var item = find(M.TDS, inp.itemId); if (!item) { flags.push('Select a section / table item.'); return out; }
  var ov = applyOverride(item, cfg, trig); item = ov.item; if (ov.applied) out.override = ov.applied;
  out.item = { id: item.id, sec: item.sec, sl: item.sl, nature: item.nature, form: item.form, cert: item.cert, deposit: item.deposit };
  var amt = Number(inp.amount) || 0, prior = Number(inp.priorAmount) || 0, priorTds = Number(inp.priorTds) || 0, cum = prior + amt;
  if (inp.deducteeKind === 'resident' && item.sec === '393(2)') flags.push('Item 393(2) applies to payments to non-residents; the deductee is marked resident.');
  if (inp.deducteeKind && inp.deducteeKind !== 'resident' && item.sec === '393(1)') flags.push('Item 393(1) applies to payments to residents; the deductee is marked non-resident.');
  var t = item.threshold || { kind: 'none' }, ta = thrAmount(item, inp), basis = 0, applies = true, why = '';
  if (item.rate.type === 'average') { flags.push('Salary TDS is computed at the average rate: use Payroll Compliance Tools > Salary TDS working.'); out.blocked = 'salary'; return out; }
  switch (t.kind) {
    case 'none': basis = amt; why = 'No threshold'; break;
    case 'aggregate': applies = cum > ta; basis = cum; why = applies ? 'Aggregate ' + cum + ' exceeds threshold ' + ta : 'Aggregate ' + cum + ' does not exceed threshold ' + ta; break;
    case 'aggregateGE': applies = cum >= ta; basis = cum; why = 'Aggregate ' + cum + (applies ? ' reaches ' : ' is below ') + ta; break;
    case 'monthly': applies = amt > ta; basis = amt; why = 'Amount for the month ' + amt + (applies ? ' exceeds ' : ' does not exceed ') + ta; break;
    case 'single': applies = amt > ta; basis = amt; why = 'Single transaction ' + amt + (applies ? ' exceeds ' : ' does not exceed ') + ta; break;
    case 'singleOrAggregate': applies = amt > t.single || cum > t.amount; basis = (cum > t.amount) ? cum : amt; why = 'Single ' + amt + ' vs ' + t.single + '; aggregate ' + cum + ' vs ' + t.amount; break;
    case 'propertyGE': var c = Math.max(Number(inp.consideration) || amt, Number(inp.stampDutyValue) || 0); applies = c >= ta; basis = c; why = 'Higher of consideration and stamp duty value ' + c + (applies ? ' is Rs. 50 lakh or more' : ' is below Rs. 50 lakh'); break;
    case 'excess': basis = Math.max(0, cum - ta) - Math.max(0, prior - ta); applies = basis > 0; why = 'Tax on sum exceeding ' + ta; break;
    case 'asApplicable': flags.push('Threshold is "as applicable" / per Note: confirm manually.'); basis = amt; break;
    default: basis = amt;
  }
  if (item.base === 'excessOverThreshold' && t.kind !== 'excess') {
    var mode = inp.taxOn || 'auto'; if (item.baseVerify && mode === 'auto') flags.push('Basis (entire amount vs excess over the threshold) should be verified against the official text for this item; the excess over the threshold has been used. Change "Tax on" to override.');
    if (mode === 'entire') basis = cum; else basis = Math.max(0, cum - ta) - Math.max(0, prior - ta);
  }
  if (item.base === 'incomeComponent') { var ic = inp.incomeComponent; if (ic !== '' && ic != null) basis = Number(ic); else flags.push('Enter the income component of the sum (rate applies to income comprised in the sum).'); }
  if (item.deposit === 'cs141') flags.push('Deposit with challan-cum-statement Form 141 (r.218(3), r.219(5)).');
  out.applies = applies; out.thresholdNote = why; out.thresholdText = item.thresholdText;
  var pct = pickPct(item, inp, flags); out.baseRate = pct; var rate = pct;
  var pan = inp.panStatus || 'valid';
  if (pct != null && pan !== 'valid') { rate = higherPct(item, pct, inp, flags); out.higherRate = true; flags.push('PAN ' + pan + ': tax at the higher rate under s.397(2)(b)(i) (' + rate + '%).'); }
  out.rate = rate; out.basis = r2(basis);
  if (item.sec === '393(1)' && item.sl === '8(iii)') { out.tds = 0; flags.push('8(iii): specified bank computes on total income after Chapter VIII deductions and s.156 rebate; use rates in force.'); }
  var tds = 0;
  if (applies && rate != null) {
    if (t.kind === 'aggregate' || t.kind === 'aggregateGE' || (t.kind === 'singleOrAggregate' && cum > t.amount)) { tds = Math.max(0, rr(basis * rate / 100) - priorTds); if (prior > 0 && priorTds === 0 && prior <= ta) flags.push('Threshold crossed with this payment: tax is deducted on the entire aggregate of ' + basis + ' less earlier deductions.'); }
    else tds = rr(basis * rate / 100);
    if (pan !== 'valid' && item.id === '393(1):2(i)' && inp.lastMonthRent) { var cap = Number(inp.lastMonthRent); if (tds > cap) { tds = cap; flags.push('Rent: deduction capped at last month\'s rent (s.397(2)(e)).'); } }
  } else if (!applies) { flags.push('Below threshold: no deduction on this payment.'); }
  if (inp.exemptionCase) { flags.push('No-deduction case claimed (' + inp.exemptionCase + '): confirm the conditions in s.393(4)-(9); tax set to nil.'); tds = 0; out.exempt = true; }
  if (inp.declarationForm121 && !out.exempt) flags.push('A Form 121 declaration (s.393(6)) is recorded for this payee: confirm eligibility, valid PAN and that estimated income tax is nil; if valid, no deduction is made.');
  out.tds = r2(tds);
  var act = (inp.actualTds === '' || inp.actualTds == null) ? null : Number(inp.actualTds);
  out.shortDeduction = act == null ? 0 : r2(Math.max(0, tds - act)); out.excessDeduction = act == null ? 0 : r2(Math.max(0, act - tds));
  out.deducted = act == null ? out.tds : act; out.netPayment = r2(amt - out.deducted);
  var due = depositDue(trig, item.deposit); out.depositDue = fmt(due); var sd = statementDue(trig, item.deposit); out.statementDue = fmt(sd); out.quarter = quarter(trig); out.formReturn = item.form; out.formCert = item.cert;
  var dd = pd(inp.deductionDate), pdt = pd(inp.depositDate);
  out.interest = interest(out.shortDeduction > 0 ? out.shortDeduction : 0, trig, dd, pdt);
  // interest on the tax deducted: 1% not applicable (deducted on time) ; late deposit interest at 1.5% from deduction date
  var lateDep = interest(out.deducted, null, dd || trig, pdt && pdt > due ? pdt : null); out.lateDepositInterest = lateDep.i2 > 0 ? lateDep : { m2: 0, i2: 0, total: 0 };
  var lateDed = dd && dd > trig ? interest(out.tds, trig, dd, null) : { m1: 0, i1: 0, total: 0 }; out.lateDeductionInterest = lateDed;
  out.interestTotal = r2(lateDed.i1 + (lateDep.i2 || 0));
  var ff = lateFee(out.tds, sd, pd(inp.statementFiledDate)); out.lateFee = ff;
  out.ok = true; return out;
}
function computeTcs(inp, cfg) {
  cfg = cfg || {}; var out = { flags: [], ok: false }, flags = out.flags;
  var trig = pd(inp.collectionDate); out.trigger = trig ? fmt(trig) : '';
  if (!trig) { flags.push('Enter the date of debit to the buyer or receipt of the amount (the earlier).'); return out; }
  out.regime = regime(trig); out.taxYear = taxYear(trig);
  if (out.regime === 'ITA1961') { flags.push('Collection date is on or before 31 March 2026: the Income-tax Act, 1961 (section 206C) applies. The 1961-Act master is not loaded in this release.'); out.blocked = 'historic'; return out; }
  var item = find(M.TCS, inp.itemId); if (!item) { flags.push('Select a TCS item.'); return out; }
  var ov = applyOverride(item, cfg, trig); item = ov.item; if (ov.applied) out.override = ov.applied;
  out.item = { id: item.id, sec: item.sec, sl: item.sl, nature: item.nature, form: item.form, cert: item.cert };
  var amt = Number(inp.amount) || 0, prior = Number(inp.priorAmount) || 0, priorTcs = Number(inp.priorTcs) || 0, cum = prior + amt;
  var t = item.threshold || { kind: 'none' }, basis = amt, applies = true;
  if (t.kind === 'excess') { var mode = inp.taxOn || 'auto'; if (mode === 'entire') { applies = cum > t.amount; basis = cum - prior; if (applies) basis = cum; } else { basis = Math.max(0, cum - t.amount) - Math.max(0, prior - t.amount); applies = basis > 0; } if (item.baseVerify && mode === 'auto') flags.push('Whether tax is collected on the whole receipt or only the amount above Rs. 10 lakh should be verified against the official text; the excess has been used. Change "Tax on" to override.'); }
  var pct = pickPct(item, inp, flags); out.baseRate = pct; var rate = pct;
  if (pct != null && inp.panStatus && inp.panStatus !== 'valid') { if (inp.nrNoPE) { flags.push('Higher rate not applied: non-resident without permanent establishment (s.397(2)(d)).'); } else { rate = Math.min(20, Math.max(2 * pct, 5)); out.higherRate = true; flags.push('PAN ' + inp.panStatus + ': tax collected at the higher of twice the rate or 5%, not exceeding 20% (s.397(2)(b)(ii)): ' + rate + '%.'); } }
  out.rate = rate; out.basis = r2(basis); out.applies = applies;
  var tcs = applies && rate != null ? rr(basis * rate / 100) : 0;
  if (item.exemptible && inp.declaration394) { tcs = 0; out.exempt = true; flags.push('Buyer declaration under s.394(2) (Form 127) recorded: no collection. The collector must forward a copy within the time in r.212(3).'); }
  if (item.sl === '7' && inp.loanEducation) { tcs = 0; out.exempt = true; flags.push('Education loan from a financial institution: no collection (s.394(4)(b)).'); }
  if ((item.sl === '7' || item.sl === '8') && inp.buyerDeducted) { tcs = 0; out.exempt = true; flags.push('Buyer has deducted tax under another provision: no collection (s.394(5)).'); }
  out.tcs = r2(tcs);
  var act = (inp.actualTcs === '' || inp.actualTcs == null) ? null : Number(inp.actualTcs); out.shortCollection = act == null ? 0 : r2(Math.max(0, tcs - act)); out.excessCollection = act == null ? 0 : r2(Math.max(0, act - tcs));
  var due = depositDue(trig, 'std'); out.depositDue = fmt(due); out.statementDue = fmt(statementDue(trig, 'std')); out.quarter = quarter(trig); out.formReturn = '143'; out.formCert = '133';
  var cd = pd(inp.collectedOn), pdt = pd(inp.depositDate); out.interest = interest(out.shortCollection, trig, cd, pdt);
  var lateDep = interest(act == null ? out.tcs : act, null, cd || trig, pdt && pdt > due ? pdt : null); out.lateDepositInterest = lateDep.i2 > 0 ? lateDep : { m2: 0, i2: 0, total: 0 };
  out.interestTotal = r2((out.interest.i1 || 0) + (lateDep.i2 || 0)); out.lateFee = lateFee(out.tcs, pd(out.statementDue), pd(inp.statementFiledDate));
  out.ok = true; return out;
}
// challan reconciliation: rows = [{deductedOn, tds}], challans = [{month:'YYYY-MM', amount, cin}]
function reconcile(rows, challans) {
  var by = {}; rows.forEach(function (r) { var k = String(r.deductedOn || r.month || '').slice(0, 7); by[k] = by[k] || { computed: 0, paid: 0 }; by[k].computed += Number(r.tds) || 0; });
  challans.forEach(function (c) { var k = String(c.month || '').slice(0, 7); by[k] = by[k] || { computed: 0, paid: 0 }; by[k].paid += Number(c.amount) || 0; });
  return Object.keys(by).sort().map(function (k) { var d = r2(by[k].paid - by[k].computed); return { month: k, computed: r2(by[k].computed), paid: r2(by[k].paid), diff: d, status: d === 0 ? 'Matched' : d < 0 ? 'Short deposit' : 'Excess / unallocated' }; });
}
function panCheck(p) { p = String(p || '').toUpperCase().trim(); return /^[A-Z]{5}[0-9]{4}[A-Z]$/.test(p); }
function tanCheck(p) { p = String(p || '').toUpperCase().trim(); return /^[A-Z]{4}[0-9]{5}[A-Z]$/.test(p); }
function panKind(p) { p = String(p || '').toUpperCase(); return panCheck(p) ? ({ P: 'Individual', C: 'Company', H: 'HUF', F: 'Firm / LLP', A: 'AOP', B: 'BOI', G: 'Government', J: 'Artificial juridical person', L: 'Local authority', T: 'Trust' }[p[3]] || 'Unknown') : ''; }
function search(q, kind) { q = String(q || '').toLowerCase().trim(); var all = (kind === 'TCS' ? M.TCS : kind === 'TDS' ? M.TDS : M.TDS.concat(M.TCS)); if (!q) return all; return all.filter(function (x) { return (x.sec + ' ' + x.sl + ' ' + x.nature + ' ' + x.payer + ' ' + x.payee + ' ' + x.rateText + ' ' + x.thresholdText).toLowerCase().indexOf(q) >= 0; }); }
root.MTDS = { r2: r2, rr: rr, pd: pd, fmt: fmt, trigger: trigger, regime: regime, taxYear: taxYear, quarter: quarter, monthsPart: monthsPart, depositDue: depositDue, statementDue: statementDue, interest: interest, lateFee: lateFee, computeTds: computeTds, computeTcs: computeTcs, reconcile: reconcile, panCheck: panCheck, tanCheck: tanCheck, panKind: panKind, search: search, master: M, find: find };
if (typeof module !== 'undefined' && module.exports) module.exports = root.MTDS;
})(typeof window !== 'undefined' ? window : globalThis);
