# -*- coding: utf-8 -*-
"""MADIVA Normal & Advance Tax Suite. Runs in the browser. Statute: Income-tax Act, 2025 (print 25/08/2026); rates marked where only a secondary source was available."""
import os, shutil
from gstcentre import F, shell, HEAD

def p_suite():
    f = lambda i, l, k='text', h='': F(i, l, k, '', h)
    n = lambda i, l, h='': F(i, l, 'number', '', h)
    d = lambda i, l, h='': F(i, l, 'date', '', h)
    sel = lambda i, l, o, h='': F(i, l, 'select', '', h, o)
    row = lambda *a: '<div class="gx-row">' + ''.join(a) + '</div>'
    btn = lambda i, t, ghost=False: '<button class="gx-b' + (' ghost' if ghost else '') + '" id="' + i + '" type="button">' + t + '</button>'
    chk = lambda i, t: '<label style="display:block;margin:4px 0"><input type="checkbox" id="' + i + '"> ' + t + '</label>'
    tabs = [('t-in', '1. Taxpayer & income'), ('t-norm', '2. Normal tax'), ('t-cmp', '3. Old vs New regime'), ('t-adv', '4. Advance tax'), ('t-dash', '5. Integrated dashboard'), ('t-rec', '6. Payment reconciliation'), ('t-exp', '7. Reports')]
    pays = ''.join(row(d('ap%dd' % k, 'Advance tax payment %d: date' % k), n('ap%da' % k, 'Amount Rs.')) for k in range(1, 6))
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>Normal Tax &amp; Advance Tax Computation Suite</h2>'
      '<p class="gx-n ok">Tax Year 2026-27 (Income-tax Act, 2025) and FY 2025-26 / AY 2026-27 (Income-tax Act, 1961) are loaded. Other years are blocked, not guessed. Everything is calculated in this browser; inputs stay in this browser only.</p>'
      '<div class="gx-n" id="ver"></div>'
      '<div id="ma-tabs" class="gw-tabs">' + ''.join('<button type="button" data-t="' + i + '">' + t + '</button>' for i, t in tabs) + '</div>'
      '<div id="t-in"><div class="gw-box"><h3>Taxpayer</h3>' +
      row(f('tp-name', 'Taxpayer name'), f('tp-pan', 'PAN'), sel('tp-ty', 'Tax year / financial year', [('2026-27', 'Tax Year 2026-27 (Act 2025)'), ('2025-26', 'FY 2025-26 / AY 2026-27 (Act 1961)')]), sel('tp-cat', 'Category', [('IND', 'Individual'), ('HUF', 'HUF'), ('FIRM', 'Firm'), ('LLP', 'LLP'), ('COMP', 'Company')]), sel('tp-res', 'Residential status', [('RES', 'Resident'), ('NR', 'Non-resident')]), sel('tp-age', 'Age (individual)', [('u60', 'Below 60'), ('s60', '60 to below 80'), ('s80', '80 or above')])) +
      '<div id="tp-regbox">' + row(sel('tp-reg', 'Regime for computation', [('new', 'New regime (default)'), ('old', 'Old regime (optional)')])) + '</div><div id="tp-compbox" hidden>' + row(sel('tp-comp', 'Company rate', [('N25', 'Domestic - 25% (turnover within limit)'), ('N30', 'Domestic - 30%'), ('C22', 'Concessional 22%'), ('C15', 'New manufacturing 15%')])) + '</div>' +
      chk('tp-biz', 'Taxpayer has business / professional income (affects the senior-citizen exemption)') + chk('tp-pres', 'Presumptive taxpayer (s.58(2) Sl.1 or 3 / s.44AD, 44ADA): whole advance tax by 15 March') +
      '<h3>Income</h3>' + row(n('s-gross', 'Gross salary Rs.', 'Standard deduction is applied automatically.'), n('s-ex', 'Exempt allowances (old regime) Rs.'), n('s-pt', 'Professional tax (old regime) Rs.')) +
      row(n('h-rent', 'House property: annual rent received Rs.'), n('h-muni', 'Municipal tax paid Rs.'), n('h-int', 'Interest on housing loan Rs.')) + chk('h-self', 'Self-occupied property (interest allowed only under the old regime, up to Rs 2,00,000)') +
      row(n('b-inc', 'Business / profession income (after computation) Rs.')) +
      row(n('g-stcgeq', 'STCG on listed equity (STT paid) Rs.'), n('g-stcgot', 'STCG - other (normal rates) Rs.'), n('g-ltcgeq', 'LTCG on listed equity (STT paid) Rs.'), n('g-ltcgot', 'LTCG - other at 12.5% Rs.')) +
      row(n('o-int', 'Interest income Rs.'), n('o-div', 'Dividend Rs.'), n('o-oth', 'Other income Rs.'), n('o-win', 'Winnings (lottery, games) Rs.'), n('o-vda', 'Virtual digital asset gains Rs.')) +
      '<h3>Chapter VI-A deductions (old regime; employer NPS also in new regime)</h3>' + row(n('d-80c', '80C etc. Rs.'), n('d-1b', '80CCD(1B) Rs.'), n('d-ccd2', '80CCD(2) Rs.'), n('d-80d', '80D Rs.'), n('d-80e', '80E Rs.'), n('d-80g', '80G Rs.'), n('d-tta', '80TTA/TTB Rs.'), n('d-oth', 'Other Rs.')) +
      '<h3>Credits and payments</h3>' + row(n('c-tds', 'TDS (per Form 26AS / AIS) Rs.'), n('c-tcs', 'TCS Rs.'), n('c-rel', 'Foreign tax relief Rs.')) + pays + row(d('sat-d', 'Self-assessment tax: date'), n('sat-a', 'Amount Rs.')) +
      '<h3>Return and payment dates (for interest and fee)</h3>' + row(d('r-due', 'Due date of return'), d('r-date', 'Date return furnished'), d('pay-date', 'Date of payment of balance tax')) +
      '<div class="gx-btns">' + btn('x-test', 'Load TEST DATA', True) + btn('x-clear', 'Clear saved inputs', True) + '</div></div></div>'
      '<div id="t-norm" hidden><div class="gw-box"><div id="n-out"></div></div></div>'
      '<div id="t-cmp" hidden><div class="gw-box"><h3>Old vs New regime</h3><div id="c-out"></div></div></div>'
      '<div id="t-adv" hidden><div class="gw-box"><h3>Advance tax working (s.403 to 410; instalments 15 June, 15 September, 15 December, 15 March)</h3><div id="a-out"></div></div></div>'
      '<div id="t-dash" hidden><div class="gw-box"><h3>Integrated tax comparison</h3><div id="d-out"></div><p class="gx-n">Deductor-side TDS and TCS: <a href="tds-tcs-suite">TDS &amp; TCS Compliance Suite</a>. Salary and payroll TDS: <a href="payroll-compliance-tools">Payroll Compliance Tools</a>.</p></div></div>'
      '<div id="t-rec" hidden><div class="gw-box"><h3>Tax payment reconciliation</h3><div id="p-out"></div></div></div>'
      '<div id="t-exp" hidden><div class="gw-box"><h3>Instalment-wise Excel working</h3><div class="gx-btns">' + btn('x-xl', 'Download Excel') + '</div><h3>A4 PDF reports</h3><div class="gx-btns">' + btn('x-p1', 'Normal tax computation', True) + btn('x-p2', 'Advance tax computation', True) + btn('x-p3', 'Old vs New regime', True) + btn('x-p4', 'Payment reconciliation', True) + btn('x-p5', 'Annual tax summary', True) + '</div><div id="x-msg" class="gx-n"></div></div></div>'
      '</div></div>')
    js = '(function(){var s=["engine.js","ui.js"],i=0;function n(){if(i>=s.length)return;var e=document.createElement("script");e.src="assets/taxwork/"+s[i++]+"?v=20261217";e.onload=n;document.body.appendChild(e)}n()})();'
    basis = ['Income-tax Act, 2025 (print 25/08/2026, as amended by Act No. 4 of 2026): s.202 (new-regime slabs), s.156 (rebate), s.196, 197, 198 (capital gains), s.58(2) (presumptive), ss.403 to 410 (advance tax), s.423 (return interest), s.424 and 425 (advance-tax interest), s.428 (late fee). These are verified against the supplied statute text.',
             'Old-regime slabs, surcharge, cess and company, firm and LLP rates are fixed by the Finance Act each year and are not in the supplied statute. They were taken from commentary sites and are marked SECONDARY SOURCE - OFFICIAL CHECK PENDING. Do not rely on them for filing until checked against the Finance Act, 2026.',
             'FY 2025-26 / AY 2026-27 uses Income-tax Act, 1961 section numbers (115BAC, 87A, 234A/B/C/F); the 1961 Act text was not in the supplied sources, so those references are not verified. MAT/AMT, loss carry-forward, clubbing, section 44 presumptive computation and cases outside the listed inputs are not computed.',
             'Computation working paper only. It does not file a return, pay tax or replace professional review.']
    return ('tax-suite.html', 'Normal & Advance Tax Computation Suite | MADIVA ARTHNITI ADVISORS LLP',
            'Normal income-tax computation, old vs new regime comparison, advance tax instalments with interest, dashboard, Excel and A4 PDF reports. Runs in your browser.',
            'Normal &amp; Advance Tax Computation Suite', 'Normal tax, regime comparison, advance tax instalments, reconciliation, Excel and PDF working papers.', 'Tax Computation Suite', inner, js, basis)

PAGES = [p_suite]

def build_pages(page, hero, cta, OUT):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'taxwork')
    os.makedirs(os.path.join(OUT, 'assets', 'taxwork'), exist_ok=True)
    for f in ('engine.js', 'ui.js'):
        shutil.copy(os.path.join(here, f), os.path.join(OUT, 'assets', 'taxwork', f))
    for fn in PAGES:
        f, title, desc, h1, intro, crumb, inner, js, basis = fn()
        page(f, title, desc, f, shell(hero, cta, h1, intro, crumb, inner, js, basis), HEAD)
