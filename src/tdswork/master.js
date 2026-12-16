/* MADIVA TDS/TCS statutory master, Tax Year 2026-27 onwards (Income-tax Act, 2025 as amended by Finance Act 2026; Income-tax Rules, 2026).
   Source: supplied Act text (print dated 25/08/2026) and Rules text (print dated 22/09/2026). Every row carries its provision reference.
   Items whose rate is "rates in force" carry no rate here: the user must enter it from the Finance Act / First Schedule for the year.
   Status of every row: EXTRACTED (from supplied statute text; table layout of the print is irregular, so cross-check with the official PDF before production approval). */
(function (root) {
'use strict';
var SRC_ACT = 'Income-tax Act, 2025 (as amended by Finance Act 2026), print 25/08/2026';
var SRC_RULES = 'Income-tax Rules, 2026, print 22/09/2026';
function T(kind, amount, extra) { var o = { kind: kind, amount: amount }; if (extra) for (var k in extra) o[k] = extra[k]; return o; }
function R(pct, extra) { var o = { type: 'fixed', pct: pct }; if (extra) for (var k in extra) o[k] = extra[k]; return o; }
var INF = { type: 'inForce' };
var D = function (sec, no, nature, payer, payee, thr, thrText, rate, rateText, o) {
  var r = { id: sec + ':' + no, tax: 'TDS', sec: sec, sl: no, nature: nature, payer: payer, payee: payee, threshold: thr, thresholdText: thrText, rate: rate, rateText: rateText,
    timing: 'Earlier of credit to the payee account or payment (s.393(1)(c))', deposit: 'std', form: '140', cert: '131', ret: 'Quarterly statement', source: SRC_ACT + ', s.' + sec + ' Table Sl. ' + no, status: 'EXTRACTED' };
  if (o) for (var k in o) r[k] = o[k]; return r; };
var A = { kind: 'aggregate' }, N0 = T('none', 0);
var TDS = [
 // ---- 393(1) payments to residents
 D('393(1)', '1(i)', 'Remuneration or reward for soliciting or procuring insurance business (incl. renewal/revival)', 'Any person', 'Resident', T('aggregate', 20000), 'Rs. 20,000 (aggregate)', INF, 'Rates in force'),
 D('393(1)', '1(ii)', 'Commission (not insurance commission) or brokerage', 'Specified person', 'Resident', T('aggregate', 20000), 'Rs. 20,000 (aggregate)', R(2), '2%'),
 D('393(1)', '2(i)', 'Rent', 'Person other than specified person', 'Resident', T('monthly', 50000), 'Rs. 50,000 for a month or part of a month', R(2), '2%', { deposit: 'cs141', cert: '132', form: '141', ret: 'Challan-cum-statement Form 141 within 30 days from end of month (r.219(5))', timing: 'Credit/payment, whichever earlier, for the last month of the tax year or last month of tenancy (Note 1)', capNote: 'If higher rate applies for no PAN, deduction shall not exceed rent payable for the last month of the year/tenancy (s.397(2)(e))' }),
 D('393(1)', '2(ii)', 'Rent (specified person): machinery, plant, equipment 2%; land, building, furniture, fittings 10%', 'Specified person', 'Resident', T('monthly', 50000), 'Rs. 50,000 for a month or part of a month', { type: 'variants', variants: [{ key: 'a', label: 'Machinery / plant / equipment', pct: 2 }, { key: 'b', label: 'Land / building / furniture / fittings', pct: 10 }] }, '2% (machinery) / 10% (land, building, furniture, fittings)'),
 D('393(1)', '3(i)', 'Consideration for transfer of immovable property (other than agricultural land)', 'Transferee (not covered by 3(iii) payers)', 'Resident', T('propertyGE', 5000000), 'Consideration or stamp duty value of Rs. 50 lakh or more (Note 3)', R(1), '1% of higher of consideration or stamp duty value', { deposit: 'cs141', cert: '132', form: '141', ret: 'Challan-cum-statement Form 141 within 30 days from end of month (r.219(5))', base: 'higherOfConsiderationOrSDV' }),
 D('393(1)', '3(ii)', 'Consideration (not in kind) under agreement referred to in s.67(14)', 'Any person', 'Resident', N0, 'Nil', R(10), '10%'),
 D('393(1)', '3(iii)', 'Compensation / enhanced compensation / consideration on compulsory acquisition of immovable property (other than agricultural land)', 'Any person', 'Resident', T('aggregate', 500000), 'Rs. 5,00,000', R(10), '10%'),
 D('393(1)', '4(i)', 'Income from units of specified Mutual Fund / Administrator of specified undertaking / specified company', 'Any person', 'Resident', T('aggregate', 10000), 'Rs. 10,000', R(10), '10%'),
 D('393(1)', '4(ii)', 'Distributed income by Business Trust (s.223) to unitholder', 'Business trust', 'Resident', N0, 'Nil', R(10), '10%'),
 D('393(1)', '4(iii)', 'Income from units of investment fund (s.224) to unitholder (other than exempt proportion)', 'Investment fund', 'Resident', N0, 'Nil', R(10), '10%'),
 D('393(1)', '4(iv)', 'Income from investment in securitisation trust (s.221) to investor', 'Securitisation trust', 'Resident', N0, 'Nil', R(10), '10%'),
 D('393(1)', '5(i)', 'Interest on securities', 'Any person', 'Resident', T('aggregate', 10000), 'Rs. 10,000', INF, 'Rates in force'),
 D('393(1)', '5(ii)', 'Interest other than on securities (banking company / co-operative bank / post office)', 'Banking company, co-operative society carrying on banking, post office (notified scheme)', 'Resident', { kind: 'aggregate', amount: 50000, amountSenior: 100000 }, 'Rs. 1,00,000 senior citizen; Rs. 50,000 others (branch-wise for time deposits, Note 1)', INF, 'Rates in force', { seniorFlag: true }),
 D('393(1)', '5(iii)', 'Interest other than on securities (specified person other than 5(ii) payers)', 'Specified person', 'Resident', T('aggregate', 10000), 'Rs. 10,000', INF, 'Rates in force'),
 D('393(1)', '6(i)', 'Contractor payments (incl. supply of labour) by designated person', 'Designated person', 'Resident', { kind: 'singleOrAggregate', single: 30000, amount: 100000 }, 'Rs. 30,000 any such sum, or Rs. 1,00,000 aggregate', { type: 'variants', variants: [{ key: 'ind', label: 'Contractor is individual / HUF', pct: 1 }, { key: 'oth', label: 'Contractor other than individual / HUF', pct: 2 }] }, '1% (individual/HUF); 2% (others)', { deposit: 'std', note: 'Where work is specified in s.402(47)(e), tax on invoice value excluding material value if shown separately, else on whole invoice value.' }),
 D('393(1)', '6(ii)', 'Work/contract, professional fees, commission or brokerage paid by individual/HUF not covered by 6(i), 6(iii), 1(ii)', 'Individual or HUF (not covered above)', 'Resident', T('aggregate', 5000000), 'Rs. 50 lakh', R(2), '2%', { deposit: 'cs141', cert: '132', form: '141', ret: 'Challan-cum-statement Form 141 within 30 days from end of month (r.219(5))', base: 'excessOverThreshold', baseVerify: true }),
 D('393(1)', '6(iii)', 'Professional / technical fees, director remuneration (non-salary), royalty, s.26(2)(h) sum', 'Specified person', 'Resident', { kind: 'aggregate', amount: 50000, directorNil: true }, 'Rs. 50,000 for fees/royalty/s.26(2)(h); Nil for director remuneration', { type: 'variants', variants: [{ key: 'a', label: 'Technical fees (not professional), film royalty, call-centre payee', pct: 2 }, { key: 'b', label: 'Professional fees, director remuneration, other royalty, s.26(2)(h)', pct: 10 }] }, '2% (technical fees, film royalty, call centre); 10% otherwise'),
 D('393(1)', '7', 'Dividend (incl. on preference shares)', 'Domestic company', 'Resident', N0, 'Nil as shown in the Table', R(10), '10%', { note: 'Table shows threshold Nil. No-deduction cases in s.393(4) Sl. 10 (e.g. non-cash dividend to individual up to Rs. 10,000).' }),
 D('393(1)', '8(i)', 'Sum under life insurance policy incl. bonus (other than amount exempt under Schedule II Sl. 2)', 'Any person', 'Resident', T('aggregate', 100000), 'Rs. 1,00,000', R(2), '2% on income comprised in such sum', { base: 'incomeComponent' }),
 D('393(1)', '8(ii)', 'Purchase of goods exceeding Rs. 50 lakh', 'Buyer', 'Resident', T('excess', 5000000), 'Tax on the sum exceeding Rs. 50 lakh (Note 1)', R(0.1), '0.1%', { base: 'excessOverThreshold', note: 'Not applicable where tax is deductible/collectible under any other provision (Note 1(a)).' }),
 D('393(1)', '8(iii)', 'Total income of specified senior citizen after Chapter VIII deductions and s.156 rebate', 'Specified bank', 'Resident', T('asApplicable', 0), 'As applicable', INF, 'Rates in force', { form: '138', cert: '130', note: 'Takes precedence over other provisions (Note 5).' }),
 D('393(1)', '8(iv)', 'Benefit or perquisite arising from business or profession', 'Specified person', 'Resident', T('aggregate', 20000), 'Rs. 20,000', R(10), '10% of value'),
 D('393(1)', '8(v)', 'E-commerce: sale of goods/services by e-commerce participant', 'E-commerce operator', 'Resident', N0, 'Nil', R(0.1), '0.1% of gross amount', { note: 'No deduction in s.393(4) Sl. 11 case (individual/HUF participant, gross sales up to Rs. 5,00,000, PAN or Aadhaar furnished).' }),
 D('393(1)', '8(vi)', 'Consideration for transfer of virtual digital asset', 'Any person', 'Resident', N0, 'Nil (see s.393(4) Sl. 12 thresholds Rs. 50,000 / Rs. 10,000)', R(1), '1%', { deposit: 'cs141', cert: '132', form: '141', ret: 'Challan-cum-statement Form 141 within 30 days from end of month (r.219(5))' }),
 // ---- 393(3) payments to any person
 D('393(3)', '1', 'Winnings from lottery, crossword, card/other game, gambling or betting (other than online games)', 'Any person', 'Any person', T('single', 10000), 'Rs. 10,000 single transaction', INF, 'Rates in force', { timing: 'At the time of payment (s.393(3)(c))' }),
 D('393(3)', '2', 'Winnings from online game', 'Any person', 'Any person', T('asApplicable', 0), 'As per Note 1 (net winnings in user account)', INF, 'Rates in force', { timing: 'On withdrawal and at end of tax year on net winnings (Note 1)' }),
 D('393(3)', '3', 'Winnings from horse race', 'Bookmaker / licensed race-course person', 'Any person', T('single', 10000), 'Rs. 10,000 single transaction', INF, 'Rates in force', { timing: 'At the time of payment (s.393(3)(c))' }),
 D('393(3)', '4', 'Commission, remuneration or prize on lottery tickets', 'Any person', 'Any person', T('aggregate', 20000), 'Rs. 20,000', R(2), '2%'),
 D('393(3)', '5', 'Cash payment from accounts (cash withdrawal)', 'Banking company / co-operative bank / post office', 'Any person', T('aggregate', 10000000, { amountCoop: 30000000 }), 'Rs. 3 crore (co-operative society recipient); Rs. 1 crore (others)', R(2), '2%', { coopFlag: true, base: 'excessOverThreshold', baseVerify: true }),
 D('393(3)', '6', 'Amount referred to in s.80CCA(2)(a) of the 1961 Act', 'Any person', 'Any person', T('aggregate', 2500), 'Rs. 2,500', R(10), '10%'),
 D('393(3)', '7', 'Salary, remuneration, commission, bonus or interest paid to a partner of a firm', 'Firm', 'Any person', T('aggregate', 20000), 'Rs. 20,000', R(10), '10%')
];
// ---- 393(2) payments to non-residents (no threshold; rate in column E)
function NR(no, nature, payee, payer, rate, rateText, o) { return D('393(2)', no, nature, payer, 'Non-resident: ' + payee, N0, 'No threshold', rate, rateText, { form: '144', cert: '131', ret: 'Quarterly statement (Form 144 per r.219(1) Sl. 2; verify payee category)', timing: 'Credit/payment, whichever earlier (s.393(2)(b))', infoForm: 'Form 145 (r.220)' , o: o }); }
var NRS = [
 NR('1', 'Income referred to in s.211 (sportsman/athlete/entertainer not an Indian citizen; non-resident sports association)', 'Sportsman, entertainer or sports association', 'Any person', R(20), '20%'),
 NR('2', 'Interest on foreign-currency borrowings (loan agreement/infrastructure bond 1.7.2012 to before 1.7.2023; long-term bond 1.10.2014 to before 1.7.2023)', 'Non-resident (not company) or foreign company', 'Indian company or business trust', R(5), '5%'),
 NR('3', 'Interest on rupee denominated bond before 1.7.2023', 'Non-resident (not company) or foreign company', 'Indian company or business trust', R(5), '5%'),
 NR('4', 'Interest on long-term / rupee denominated bond listed only on IFSC exchange', 'Non-resident (not company) or foreign company', 'Indian company or business trust', { type: 'variants', variants: [{ key: 'a', label: 'Bonds issued on/after 1.4.2020 but before 1.7.2023', pct: 4 }, { key: 'b', label: 'Bonds issued on/after 1.7.2023', pct: 9 }] }, '4% / 9%'),
 NR('5', 'Interest from infrastructure debt fund (Schedule VII Sl. 46)', 'Non-resident (not company) or foreign company', 'Any infrastructure debt fund', R(5), '5%'),
 NR('6', 'Distributed income by business trust (s.223) to unitholder', 'Unit holder, non-resident (not company) or foreign company', 'Any business trust', { type: 'variants', variants: [{ key: 'a', label: 'Schedule V Sl. 3.B(a) income', pct: 5 }, { key: 'b', label: 'Schedule V Sl. 3.B(b) income', pct: 10 }] }, '5% / 10%'),
 NR('7', 'Distributed income by business trust, nature of Schedule V Sl. 4', 'Unitholder', 'Any business trust', INF, 'Rates in force'),
 NR('8', 'Income from investment fund units (s.224) other than exempt proportion', 'Unitholder', 'Investment fund', INF, 'Rates in force'),
 NR('9', 'Income from securitisation trust (s.221)', 'Investor', 'Securitisation trust', INF, 'Rates in force'),
 NR('10', 'Income from units of specified Mutual Fund / specified company', 'Non-resident (not company) or foreign company', 'Any person', { type: 'note2' }, '20%, or lower treaty rate if s.159 agreement and s.159(8) certificate (Note 2)'),
 NR('11', 'Income from units referred to in s.208', 'Offshore fund', 'Any person', R(10), '10%'),
 NR('12', 'Long-term capital gains from transfer of units referred to in s.208', 'Offshore fund', 'Any person', R(12.5), '12.5%'),
 NR('13', 'Interest or dividend on bonds / GDRs referred to in s.209', 'Non-resident', 'Any person', R(10), '10%'),
 NR('14', 'Long-term capital gains from transfer of bonds / GDRs referred to in s.209', 'Non-resident', 'Any person', R(12.5), '12.5%'),
 NR('15', 'Income from securities referred to in s.210(1) Sl. 1', 'Foreign Institutional Investor', 'Any person', { type: 'note2' }, '20%, or lower treaty rate (Note 2)'),
 NR('16', 'Income from securities referred to in s.210(1) Sl. 1', 'Specified fund (Schedule VI Note 1(g))', 'Any person', R(10), '10%'),
 NR('17', 'Any other interest or sum chargeable under the Act (not salary, not interest at serial 2 to 5)', 'Non-resident (not company) or foreign company', 'Any person', INF, 'Rates in force', { appropriateProportion: 'Application under s.395(2) / Form 129 (r.214) may fix the chargeable proportion.' })
];
NRS.forEach(function (x) { delete x.o; });
// salary
var SAL = [
 { id: '392:1', tax: 'TDS', sec: '392', sl: '(1)', nature: 'Salary: tax at average rate on estimated income under the head Salaries, at the time of payment', payer: 'Person responsible for paying salary', payee: 'Employee', threshold: { kind: 'salary' }, thresholdText: 'Estimated income computation (use the Salary TDS working in Payroll Compliance Tools)', rate: { type: 'average' }, rateText: 'Average rate (rates in force for the tax year)', timing: 'At the time of payment (s.392(1))', deposit: 'std', form: '138', cert: '130', ret: 'Quarterly statement Form 138 (r.219(1) Sl. 1)', source: SRC_ACT + ', s.392(1)', status: 'EXTRACTED', note: 'Computation is in Payroll Compliance Tools > Salary TDS working. Rates and slabs are entered by the user.' },
 { id: '392:7', tax: 'TDS', sec: '392', sl: '(7)', nature: 'Accumulated balance due to employee under Employees\' Provident Funds Scheme, 1952 (where Schedule XI Part A para 8 does not apply)', payer: 'Trustees of EPF Scheme / authorised person', payee: 'Employee', threshold: T('aggregateGE', 50000), thresholdText: 'Aggregate payment of Rs. 50,000 or more', rate: R(10), rateText: '10%', timing: 'At the time of payment', deposit: 'std', form: '140', cert: '131', ret: 'Form 140 (or Form 144 for non-resident / RNOR deductee) per r.219(1)', source: SRC_ACT + ', s.392(7)', status: 'EXTRACTED' }
];
// ---- TCS s.394
function C(no, nature, payer, rate, rateText, thr, thrText, o) {
  var r = { id: '394(1):' + no, tax: 'TCS', sec: '394(1)', sl: no, nature: nature, payer: payer, payee: 'Buyer / licensee / lessee', threshold: thr, thresholdText: thrText, rate: rate, rateText: rateText,
    timing: 'Earlier of debit to buyer\'s account or receipt of amount (s.394(1)(c))', deposit: 'std', form: '143', cert: '133', ret: 'Quarterly statement Form 143 (r.219(1) Sl. 4)', source: SRC_ACT + ', s.394(1) Table Sl. ' + no, status: 'EXTRACTED' };
  if (o) for (var k in o) r[k] = o[k]; return r; }
var TCS = [
 C('1', 'Sale of alcoholic liquor for human consumption', 'Seller', R(2), '2%', N0, 'No threshold in the Table', { exemptible: true }),
 C('2', 'Sale of tendu leaves', 'Seller', R(2), '2%', N0, 'No threshold in the Table', { exemptible: true }),
 C('3', 'Sale of timber (forest lease or otherwise) or other forest produce (not timber/tendu leaves) under a forest lease', 'Seller', R(2), '2%', N0, 'No threshold in the Table', { exemptible: true }),
 C('4', 'Sale of scrap', 'Seller', R(2), '2%', N0, 'No threshold in the Table', { exemptible: true }),
 C('5', 'Sale of minerals: coal, lignite or iron ore', 'Seller', R(2), '2%', N0, 'No threshold in the Table', { exemptible: true }),
 C('6', 'Sale consideration exceeding Rs. 10 lakh: motor vehicle, or other goods notified by Central Government', 'Seller', R(1), '1%', T('excess', 1000000), 'Sale consideration exceeding Rs. 10 lakh', { base: 'excessOverThreshold', baseVerify: true }),
 C('7', 'Remittance under Liberalised Remittance Scheme exceeding Rs. 10 lakh (amount or aggregate)', 'Authorised dealer', { type: 'variants', variants: [{ key: 'edu', label: 'Education or medical treatment', pct: 2 }, { key: 'oth', label: 'Purposes other than education or medical treatment', pct: 20 }] }, '2% (education/medical); 20% (other purposes)', T('excess', 1000000), 'Amount or aggregate exceeding Rs. 10 lakh', { base: 'excessOverThreshold', baseVerify: true, note: 'No collection: amount already taxed by seller under Sl. 8, or education loan from a financial institution (s.394(4)); no collection if buyer deducted tax under another provision (s.394(5)).' }),
 C('8', 'Sale of overseas tour programme package (incl. travel, hotel, boarding, lodging and similar related expenditure)', 'Seller', R(2), '2%', N0, 'No threshold in the Table'),
 C('9', 'Use of parking lot, toll plaza, mine or quarry for business (excluding mining/quarrying of mineral oil incl. petroleum and natural gas)', 'Licensor or lessor', R(2), '2%', N0, 'No threshold in the Table', { exemptible: false })
];
// ---- No-deduction / exemption conditions, s.393(4)-(9)
var NODED = [
 ['393(4) Sl.1', '1(ii)', 'Commission/brokerage payable by BSNL or MTNL to their public call office franchisees'],
 ['393(4) Sl.2', '2(ii)', 'Rent paid to a REIT for real estate asset owned directly by the business trust'],
 ['393(4) Sl.3', '3(iii)', 'Compensation exempt under s.96 of the Right to Fair Compensation and Transparency in Land Acquisition Act, 2013'],
 ['393(4) Sl.4', '4(i)', 'Income of the nature of capital gain'],
 ['393(4) Sl.5', '4(ii)', 'Income from units of a business trust of the nature in Schedule V Sl. 3.B(b) where SPV has not exercised the s.200 option'],
 ['393(4) Sl.6', '5(i)', 'Interest on specified securities (National Development Bonds, notified debentures, Central/State Government securities other than those named, LIC/GIC/insurers/business trust SPV interest)'],
 ['393(4) Sl.7', '5(ii)/5(iii)', 'Interest credited or paid to banks, financial corporations, LIC, UTI, insurers; co-operative society cases; Central Government interest; certain deposits; MACT compensation interest; zero coupon bonds; firm to partner (see statute for conditions)'],
 ['393(4) Sl.8', '6(i)', 'Goods-carriage contractor owning ten or fewer carriages with PAN declaration; sums paid by individual/HUF exclusively for personal purposes'],
 ['393(4) Sl.9', '6(iii)', 'Fees for professional/technical services paid by individual/HUF exclusively for personal purposes'],
 ['393(4) Sl.10', '7', 'Dividend to LIC, GIC and subsidiaries, other insurers, business trust SPV, notified persons; individual shareholder if non-cash dividend and total not above Rs. 10,000'],
 ['393(4) Sl.11', '8(v)', 'E-commerce participant who is individual/HUF, gross sales not above Rs. 5,00,000, and PAN or Aadhaar furnished'],
 ['393(4) Sl.12', '8(vi)', 'VDA consideration not above Rs. 50,000 (specified individual/HUF) or Rs. 10,000 (others)'],
 ['393(4) Sl.13', '393(2) Sl.6', 'Business trust income under Schedule V Sl. 3.B(b) where SPV has not exercised the s.200 option'],
 ['393(4) Sl.14', '393(2) Sl.8', 'Investment fund income not chargeable to tax'],
 ['393(4) Sl.15', '393(2) Sl.10', 'UTI units to NRI/non-resident HUF acquired from NRE account or foreign-currency remittance (r.210)'],
 ['393(4) Sl.16', '393(2) Sl.15', 'FII capital gains from securities under s.210'],
 ['393(4) Sl.17', '393(2) Sl.16', 'Specified fund income exempt under Schedule VI Sl. 1 to 4'],
 ['393(4) Sl.18', '393(3) Sl.5', 'Cash payment to Government, banks, co-operative banks, post office, business correspondents, white-label ATM operators'],
 ['393(4) Sl.19', '393(3) Sl.6', 'Payment to heirs of an assessee under National Savings Scheme etc.'],
 ['393(5)', 'All', 'No deduction from amounts payable to Government, RBI, corporation exempt by Central Act, specified Mutual Fund (interest/dividend/other income)'],
 ['393(6)', 'Declaration', 'Nil-tax declaration (Form 121 per r.211) by resident individual (items 392(7), 1(i), 2(ii), 4(i), 5, 8(i), 7) or other non-company/non-firm person (items 392(7) to 5, 8(i)); invalid without valid PAN (s.397(2)(f))'],
 ['393(8)', 'All', 'No deduction from interest paid by an Offshore Banking Unit on borrowing/deposit from 1.4.2005 by non-resident or not ordinarily resident'],
 ['393(9)', 'All', 'No deduction from payments to or on behalf of the NPS Trust (Schedule VII Sl. 41)'],
 ['393(10)', 'Gross-up', 'Where the payer bears the tax under agreement, income is grossed up so that the net payable equals the agreed amount']
];
var VERSION = { taxYearFrom: '2026-27', effectiveFrom: '2026-04-01', act: SRC_ACT, rules: SRC_RULES, builtOn: '2026-12-17', status: 'EXTRACTED - pending official cross-check and professional approval' };
root.MTDSM = { TDS: TDS.concat(NRS, SAL), TCS: TCS, NODED: NODED, VERSION: VERSION, SRC_ACT: SRC_ACT, SRC_RULES: SRC_RULES };
if (typeof module !== 'undefined' && module.exports) module.exports = root.MTDSM;
})(typeof window !== 'undefined' ? window : globalThis);
