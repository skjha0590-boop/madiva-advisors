/* MADIVA payroll engine part 2: salary TDS working, PF/ESI working, TDS reconciliation, employee validation. No statutory rate/slab/threshold is built in: all are inputs. */
(function (root) {
'use strict';
var P = (typeof require !== 'undefined' && typeof module !== 'undefined') ? require('./payroll.js') : root.MPY;
var r2 = P.r2, n = P.n;
// slabs: [{upto:number|null (null = no upper limit), rate:%}] in ascending order, applied to taxable income.
function slabTax(inc, slabs) { var prev = 0, t = 0; for (var i = 0; i < slabs.length; i++) { var up = slabs[i].upto == null || slabs[i].upto === '' ? Infinity : n(slabs[i].upto); if (inc > prev) t += (Math.min(inc, up) - prev) * n(slabs[i].rate) / 100; prev = up; if (inc <= up) break; } return r2(t); }
function tdsSalary(a) {
  var w = [], inc = n(a.income), std = n(a.stdDed), od = n(a.otherDed), taxable = Math.max(0, r2(inc - std - od));
  if (!a.slabs || !a.slabs.length) w.push('No slab table entered: tax cannot be computed. Enter the slabs for the tax year and regime from the Finance Act / notification.');
  var base = a.slabs && a.slabs.length ? slabTax(taxable, a.slabs) : 0, rebate = 0, mr = 0;
  if (n(a.rebateLimit) > 0 && taxable <= n(a.rebateLimit)) rebate = Math.min(base, n(a.rebateMax));
  else if (a.marginalRelief && n(a.rebateLimit) > 0 && taxable > n(a.rebateLimit) && base > taxable - n(a.rebateLimit)) mr = r2(base - (taxable - n(a.rebateLimit)));
  var after = r2(base - rebate - mr), sur = 0;
  if (a.surcharge && a.surcharge.length) { var rate = 0; a.surcharge.forEach(function (s) { if (taxable > n(s.above)) rate = n(s.rate); }); sur = r2(after * rate / 100); if (rate) w.push('Surcharge applied at ' + rate + '% without marginal relief on surcharge: verify manually.'); }
  var cess = r2((after + sur) * n(a.cess) / 100), total = r2(after + sur + cess), done = n(a.tdsDone), left = Math.max(1, Math.round(n(a.monthsLeft) || 1)), bal = Math.max(0, r2(total - done));
  if (inc <= 0) w.push('Annual income is nil.');
  return { taxable: taxable, slabTax: base, rebate: r2(rebate), marginalRelief: mr, surcharge: sur, cess: cess, total: total, tdsDone: done, balance: bal, perMonth: r2(bal / left), monthsLeft: left, warnings: w, note: 'Working only. Rates, slabs, rebate, standard deduction and cess are as entered; confirm for the tax year and regime. Employer must also consider other income and declarations furnished by the employee.' };
}
// rows: [{name,uan,basic,gross,days,workingDays}] cfg: {pfRate, erPfRate, epsRate, edliRate, adminRate, pfWageCeiling, esiRate, erEsiRate, esiLimit, roundRupee}
function pfEsi(rows, cfg) {
  var rd = function (x) { return cfg.roundRupee ? Math.round(x) : r2(x); }, out = [], T = { ee: 0, epf: 0, eps: 0, edli: 0, admin: 0, eeEsi: 0, erEsi: 0, wages: 0, esiWages: 0 }, w = [];
  rows.forEach(function (r) { var basic = n(r.basic), gross = n(r.gross), cap = n(cfg.pfWageCeiling), wage = cap ? Math.min(basic, cap) : basic, pf = rd(wage * n(cfg.pfRate) / 100), erTot = rd(wage * n(cfg.erPfRate) / 100), eps = rd(wage * n(cfg.epsRate) / 100), epf = r2(erTot - eps), edli = rd(wage * n(cfg.edliRate) / 100), adm = rd(wage * n(cfg.adminRate) / 100);
    var esiOn = n(cfg.esiLimit) > 0 && gross <= n(cfg.esiLimit), ee = esiOn ? rd(gross * n(cfg.esiRate) / 100) : 0, er = esiOn ? rd(gross * n(cfg.erEsiRate) / 100) : 0;
    if (!r.uan) w.push((r.name || 'Employee') + ': UAN missing.');
    out.push({ name: r.name, uan: r.uan, basic: basic, gross: gross, pfWage: wage, ee: pf, epf: epf, eps: eps, edli: edli, admin: adm, esiWages: esiOn ? gross : 0, eeEsi: ee, erEsi: er });
    T.ee += pf; T.epf += epf; T.eps += eps; T.edli += edli; T.admin += adm; T.eeEsi += ee; T.erEsi += er; T.wages += wage; T.esiWages += esiOn ? gross : 0; });
  Object.keys(T).forEach(function (k) { T[k] = r2(T[k]); });
  T.pfPayable = r2(T.ee + T.epf + T.eps + T.edli + T.admin); T.esiPayable = r2(T.eeEsi + T.erEsi);
  return { rows: out, totals: T, warnings: w, note: 'Contribution heads and rates are as entered in Settings; the EPS/EPF split, EDLI and administration charges depend on current EPFO rules: verify before payment.' };
}
// rows: [{key,books,returnAmt,challan}] -> status
function tdsRecon(rows, tol) {
  tol = n(tol); return rows.map(function (r) { var b = r2(n(r.books)), t = r2(n(r.returnAmt)), c = r2(n(r.challan)), s = [];
    if (Math.abs(b - t) > tol) s.push('Books vs return differ by ' + r2(b - t)); if (Math.abs(t - c) > tol) s.push('Return vs challan differ by ' + r2(t - c));
    return { key: r.key, books: b, ret: t, challan: c, diffBooksReturn: r2(b - t), diffReturnChallan: r2(t - c), status: s.length ? 'Mismatch' : 'Agreed', remarks: s.join('; ') }; });
}
function empCheck(e) { var w = [];
  if (e.pan && !/^[A-Z]{5}[0-9]{4}[A-Z]$/.test(String(e.pan).toUpperCase())) w.push('PAN format invalid');
  if (!e.pan) w.push('PAN missing (TDS at higher rate may apply: verify)');
  if (e.uan && !/^\d{12}$/.test(String(e.uan))) w.push('UAN must be 12 digits');
  if (e.ifsc && !/^[A-Z]{4}0[A-Z0-9]{6}$/.test(String(e.ifsc).toUpperCase())) w.push('IFSC format invalid');
  if (e.esic && !/^\d{10,17}$/.test(String(e.esic))) w.push('ESIC number format unusual');
  return w; }
var API = { slabTax: slabTax, tdsSalary: tdsSalary, pfEsi: pfEsi, tdsRecon: tdsRecon, empCheck: empCheck };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.MPY2 = API;
})(typeof window !== 'undefined' ? window : this);
