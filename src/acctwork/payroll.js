/* MADIVA payroll / accounting engine. Pure functions. Statutory rates, ceilings and caps are NEVER built in: the user enters them (with notification / verified date) in settings. */
(function (root) {
'use strict';
function r2(x) { return Math.round((Number(x) + Number.EPSILON) * 100) / 100; }
function n(x) { if (x == null || x === '') return 0; var v = parseFloat(String(x).replace(/[,\s\u20b9]/g, '')); return isFinite(v) ? v : 0; }
var ONES = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'], TENS = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety'];
function two(x) { return x < 20 ? ONES[x] : TENS[Math.floor(x / 10)] + (x % 10 ? ' ' + ONES[x % 10] : ''); }
function three(x) { var s = ''; if (x >= 100) { s = ONES[Math.floor(x / 100)] + ' Hundred'; x %= 100; if (x) s += ' '; } return s + (x ? two(x) : ''); }
function inWords(v) { v = r2(v); var neg = v < 0; v = Math.abs(v); var rs = Math.floor(v), ps = Math.round((v - rs) * 100); if (!rs && !ps) return 'Zero Rupees Only'; var p = [], cr = Math.floor(rs / 1e7), lk = Math.floor(rs % 1e7 / 1e5), th = Math.floor(rs % 1e5 / 1e3), rest = rs % 1e3; if (cr) p.push(three(cr) + ' Crore'); if (lk) p.push(two(lk) + ' Lakh'); if (th) p.push(two(th) + ' Thousand'); if (rest) p.push(three(rest)); return (neg ? 'Minus ' : '') + (p.join(' ') || 'Zero') + ' Rupees' + (ps ? ' and ' + two(ps) + ' Paise' : '') + ' Only'; }
// ---- salary slip. inp: {gross components monthly (full month): basic,hra,conv,special,medical,other,bonus,arrears}, days:{working,paid}, ded:{pt,tds,loan,other}
// cfg: {pfRate, pfWageCeiling, pfOnCeiling(bool), pfBase:'basic', erPfRate, esiRate, erEsiRate, esiLimit, prorate:true}
function slip(inp, cfg) {
  var wd = n(inp.working) || 30, pd = inp.paid == null || inp.paid === '' ? wd : n(inp.paid), lop = r2(Math.max(0, wd - pd)), f = Math.min(1, pd / wd);
  var full = { basic: n(inp.basic), hra: n(inp.hra), conv: n(inp.conv), special: n(inp.special), medical: n(inp.medical), other: n(inp.other) };
  var earn = {}; Object.keys(full).forEach(function (k) { earn[k] = r2(full[k] * f); });
  earn.bonus = r2(n(inp.bonus)); earn.arrears = r2(n(inp.arrears));
  var gross = r2(Object.keys(earn).reduce(function (s, k) { return s + earn[k]; }, 0));
  var fullGross = r2(Object.keys(full).reduce(function (s, k) { return s + full[k]; }, 0));
  var pfWage = n(cfg.pfWageCeiling) && cfg.pfOnCeiling ? Math.min(earn.basic, n(cfg.pfWageCeiling)) : earn.basic;
  var pf = r2(pfWage * n(cfg.pfRate) / 100), erPf = r2(pfWage * n(cfg.erPfRate) / 100);
  var esiOn = n(cfg.esiLimit) > 0 && fullGross <= n(cfg.esiLimit), esiBase = r2(gross - earn.arrears * 0);
  var rd = function (x) { return cfg.esiRoundUpRupee ? Math.ceil(x - 1e-9) : r2(x); };
  var esi = esiOn ? rd(esiBase * n(cfg.esiRate) / 100) : 0, erEsi = esiOn ? rd(esiBase * n(cfg.erEsiRate) / 100) : 0;
  var d = inp.ded || {}, ded = { pf: pf, esi: r2(esi), pt: r2(n(d.pt)), tds: r2(n(d.tds)), loan: r2(n(d.loan)), other: r2(n(d.other)) };
  var totalDed = r2(Object.keys(ded).reduce(function (s, k) { return s + ded[k]; }, 0)), net = r2(gross - totalDed);
  var er = { pf: erPf, esi: r2(erEsi) }, erTot = r2(er.pf + er.esi), ctcM = r2(fullGross + erTot), warn = [];
  if (net < 0) warn.push('Net salary is negative: deductions exceed earnings.'); if (pd > wd) warn.push('Paid days exceed working days.');
  return { earn: earn, gross: gross, fullGross: fullGross, ded: ded, totalDed: totalDed, net: net, words: inWords(net), employer: er, employerTotal: erTot, ctcMonthly: ctcM, ctcAnnual: r2(ctcM * 12), lop: lop, paidDays: pd, workingDays: wd, esiApplicable: esiOn, warnings: warn };
}
// HRA exemption working (old-regime style): least of (a) HRA received, (b) rent paid - 10% of salary, (c) 50%/40% of salary. Percentages entered/verified by user. salary = basic + DA (+ commission on % of turnover if any).
function hra(a) { var sal = n(a.salary), rec = n(a.hraReceived), rent = n(a.rentPaid), pct = n(a.metro ? a.metroPct : a.nonMetroPct), tenPct = n(a.rentLessPct), w = [];
  if (!rent) w.push('No rent paid: no exemption.'); if (rent > 100000 && !a.landlordPan) w.push('Annual rent exceeds ₹1,00,000: landlord PAN is required to be furnished to the employer (verify current rule).');
  var A = rec, B = Math.max(0, r2(rent - sal * tenPct / 100)), C = r2(sal * pct / 100), ex = r2(Math.min(A, B, C));
  return { A: A, B: B, C: C, exempt: rent ? ex : 0, taxable: r2(rec - (rent ? ex : 0)), basis: ['(a) HRA received', '(b) rent paid less ' + tenPct + '% of salary', '(c) ' + pct + '% of salary (' + (a.metro ? 'metro' : 'non-metro') + ')'], warnings: w, note: 'Exemption is available only where the taxpayer opts for a regime that allows it; verify the current provision and rule for the tax year.' }; }
function yearsOfService(fromISO, toISO, roundUp6m) { var a = new Date(fromISO), b = new Date(toISO); if (isNaN(a) || isNaN(b) || b < a) return null; var y = b.getFullYear() - a.getFullYear(), m = b.getMonth() - a.getMonth(), d = b.getDate() - a.getDate() + 1; if (d < 0) { m--; } if (m < 0) { y++; m += 12; y--; } var months = y * 12 + m; if (d >= new Date(b.getFullYear(), b.getMonth() + 1, 0).getDate()) { } var yrs = Math.floor(months / 12), rem = months % 12; return { years: yrs, months: rem, counted: roundUp6m && rem > 6 ? yrs + 1 : yrs }; }
function gratuity(a) { var lw = n(a.lastWages), days = n(a.daysPerYear) || 15, div = n(a.divisor) || 26, yrs = n(a.years), cap = n(a.cap), raw = r2(lw * days / div * yrs), w = []; var g = cap ? Math.min(raw, cap) : raw; if (a.minYears && yrs < n(a.minYears)) { g = 0; w.push('Service ' + yrs + ' years is below the qualifying period (' + a.minYears + ' years entered): not payable unless an exception applies (death/disablement).'); } if (cap && raw > cap) w.push('Capped at the configured ceiling ' + cap + '; tax exemption limits differ from the payable limit: check separately.'); return { raw: raw, payable: r2(g), formula: 'last wages x ' + days + '/' + div + ' x ' + yrs + ' years', warnings: w, note: 'Wage definition, qualifying period, ceiling and divisor are user-entered; the Labour Codes may change them: verify the current law.' }; }
function leaveEnc(a) { var base = n(a.basicDA), div = n(a.divisor) || 30, days = n(a.days); var amt = r2(base / div * days); return { amount: amt, formula: base + ' / ' + div + ' x ' + days + ' days' }; }
function arrears(a) { var m = n(a.months), diff = r2(n(a.newMonthly) - n(a.oldMonthly)), tot = r2(diff * m), pfDiff = a.pfRate ? r2(n(a.newBasic) - n(a.oldBasic)) * n(a.pfRate) / 100 * m : 0; return { monthlyDiff: diff, total: tot, pfOnArrears: r2(pfDiff) }; }
function ff(a) { var lines = [['Salary for last month (net of LOP)', n(a.salary)], ['Leave encashment', n(a.leave)], ['Gratuity', n(a.gratuity)], ['Bonus / incentive due', n(a.bonus)], ['Other dues to employee', n(a.otherDue)]], rec = [['Notice period shortfall recovery', n(a.notice)], ['Loan / advance recovery', n(a.loan)], ['TDS on settlement', n(a.tds)], ['Other recoveries', n(a.otherRec)]]; var d = r2(lines.reduce(function (s, x) { return s + x[1]; }, 0)), r = r2(rec.reduce(function (s, x) { return s + x[1]; }, 0)); return { dues: lines, recoveries: rec, totalDues: d, totalRecoveries: r, net: r2(d - r), words: inWords(d - r) }; }
function ctc(a) { var basic = n(a.annualCtc) * n(a.basicPct) / 100, hra = basic * n(a.hraPct) / 100, erPf = n(a.erPfMonthly) * 12, other = n(a.otherFixed), special = r2(n(a.annualCtc) - basic - hra - erPf - other - n(a.gratuityAnnual) - n(a.bonusAnnual)); return { annual: { basic: r2(basic), hra: r2(hra), erPf: r2(erPf), gratuity: r2(n(a.gratuityAnnual)), bonus: r2(n(a.bonusAnnual)), other: r2(other), special: special }, monthlySpecial: r2(special / 12), warnings: special < 0 ? ['Components exceed CTC: special allowance is negative.'] : [] }; }
function rentReceipts(a) { var out = [], s = new Date(a.from + '-01T00:00:00'), per = a.freq === 'quarterly' ? 3 : a.freq === 'annual' ? 12 : 1, no = n(a.startNo) || 1, mths = n(a.months); for (var i = 0; i < mths; i += per) { var d = new Date(s.getFullYear(), s.getMonth() + i, 1), e = new Date(s.getFullYear(), s.getMonth() + Math.min(i + per, mths) - 1, 1), k = Math.min(per, mths - i); var ym = function (x) { return x.getFullYear() + '-' + ('0' + (x.getMonth() + 1)).slice(-2); };
    out.push({ no: (a.prefix || 'RR') + '/' + String(no++).padStart(3, '0'), from: ym(d), to: ym(e), months: k, amount: r2(n(a.rent) * k) }); } return out; }
var API = { r2: r2, n: n, inWords: inWords, slip: slip, hra: hra, gratuity: gratuity, yearsOfService: yearsOfService, leaveEnc: leaveEnc, arrears: arrears, ff: ff, ctc: ctc, rentReceipts: rentReceipts };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.MPY = API;
})(typeof window !== 'undefined' ? window : this);
