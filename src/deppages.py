# -*- coding: utf-8 -*-
"""MADIVA Fixed Asset & Depreciation Calculator (replaces the basic toolkit page). Runs in the browser.
Companies Act, 2013 Schedule II (book) and Income-tax block depreciation (Act 2025 s.33 / Rules 2026 App. I; 1961 Act years flagged not verified)."""
import os, shutil, re
from gstcentre import F, shell, HEAD

CLASSES_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'depwork', 'engine.js')

def class_opts():
    t = open(CLASSES_SRC, encoding='utf-8').read()
    out = [('', '-- select class --')]
    for m in re.finditer(r"C\('([A-Z_]+)','([^']*)','((?:[^'\\]|\\.)*)',(\d+)", t):
        out.append((m.group(1), m.group(2) + ' - ' + m.group(3).replace("\\'", "&#39;")))
    return out

def block_opts():
    t = open(CLASSES_SRC, encoding='utf-8').read()
    out = []
    for m in re.finditer(r"B\('([A-Z0-9_]+)','([^']*)',(\d+)", t):
        out.append((m.group(1), m.group(1) + ' - ' + m.group(2) + ' (' + m.group(3) + '%)'))
    return out

def p_dep():
    f = lambda i, l, h='', ph='': F(i, l, 'text', '', h, None, ph)
    n = lambda i, l, h='': F(i, l, 'number', '', h)
    d = lambda i, l, h='': F(i, l, 'date', '', h)
    sel = lambda i, l, o, h='': F(i, l, 'select', '', h, o)
    row = lambda *a: '<div class="gx-row">' + ''.join(a) + '</div>'
    btn = lambda i, t, ghost=False: '<button class="gx-b' + (' ghost' if ghost else '') + '" id="' + i + '" type="button">' + t + '</button>'
    fys = [(y, 'FY ' + y) for y in ['%d-%02d' % (a, (a + 1) % 100) for a in range(2026, 2014, -1)]]
    tabs = [('t-set', '1. Setup and asset master'), ('t-co', '2. Companies Act depreciation'), ('t-tx', '3. Income-tax depreciation'), ('t-sc', '4. Working schedules'), ('t-rc', '5. Tax vs book and deferred tax'), ('t-ov', '6. Overrides and audit trail'), ('t-ru', '7. Statutory rules'), ('t-ex', '8. Excel and PDF')]
    asset = ('<h3>Asset master</h3>' +
      row(f('a-id', 'Asset ID', 'Unique, e.g. FA-001'), f('a-name', 'Asset name'), sel('a-cat', 'Asset category (Companies Act Schedule II class)', class_opts(), 'Selecting the class loads the Schedule II useful life automatically.')) +
      row(f('a-desc', 'Asset description'), f('a-inv', 'Invoice number'), f('a-loc', 'Asset location')) +
      row(d('a-pur', 'Purchase date'), d('a-use', 'Date put to use', 'Depreciation starts from this date.'), d('a-disp', 'Disposal date, if applicable')) +
      row(n('a-orig', 'Original asset cost (excluding GST) Rs.'), n('a-gst', 'GST amount Rs.'), sel('a-itc', 'GST input tax credit', [('ELIGIBLE', 'Eligible (GST not capitalised)'), ('INELIGIBLE', 'Ineligible (GST capitalised)')])) +
      row(n('a-cap', 'Capitalised cost Rs. (auto)', 'Leave blank for automatic: cost + GST if credit is ineligible. A different figure is an override and needs a reason.'), n('a-res', 'Residual value Rs.', 'Blank = 5% of cost assumed (Schedule II ceiling).'), n('a-life', 'Useful life (years)', 'Blank = Schedule II life of the class. A different life is an override and needs a reason.')) +
      row(sel('a-method', 'Depreciation method (book)', [('SLM', 'Straight line method'), ('WDV', 'Written down value method')]), n('a-open', 'Opening WDV (book) Rs.', 'Only for assets put to use in an earlier year, when you do not want a roll-forward. Blank = roll forward from the year put to use.'), n('a-sale', 'Sale consideration Rs. (if disposed)')) +
      row(sel('a-tax', 'Income-tax block (tax only)', [('', 'Automatic suggestion (confirm)')] + block_opts(), 'Tax depreciation uses its own rates, never the Companies Act figures.'), sel('a-shift', 'Shift working (book)', [('1', 'Single shift'), ('2', 'Double shift (+50%)'), ('3', 'Triple shift (+100%)')], 'Applied only to classes where extra-shift depreciation is allowed.'), '<div class="gx-f"><label>Additional depreciation (tax)</label><label style="font-weight:400"><input type="checkbox" id="a-addl"> New plant/machinery eligible for additional depreciation</label><small>Tick only after confirming eligibility (manufacture/production or power business; not ships, aircraft, office or residential premises, office appliances, road transport vehicles).</small></div>') +
      f('a-reason', 'Reason / basis for any override (mandatory when an override is entered)') +
      '<div class="gx-btns">' + btn('a-save', 'Add / update asset') + btn('a-new', 'Clear form', True) + btn('x-test', 'Load TEST DATA', True) + btn('x-clear', 'Clear saved data', True) + '</div><div id="st-msg" class="gx-n"></div>' +
      '<h3>Automatic calculation for the asset being entered</h3><div id="as-live"></div>' +
      '<h3>Assets entered</h3><div id="as-list"></div>')
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>Fixed Asset and Depreciation Calculator</h2>'
      '<p class="gx-n ok">Book depreciation under the Companies Act, 2013 (Schedule II) and tax depreciation under the Income-tax block system are calculated separately, each with its own rule table, source and effective date. Everything runs in this browser; entries stay in this browser only.</p>'
      '<div id="ma-tabs" class="gw-tabs">' + ''.join('<button type="button" data-t="' + i + '">' + t + '</button>' for i, t in tabs) + '</div>'
      '<div id="t-set"><div class="gw-box"><h3>Entity and year</h3>' +
      row(f('e-name', 'Company name'), sel('e-fy', 'Financial year', fys), n('e-dt', 'Tax rate for deferred tax (%)', 'Enter the rate you are using; none is assumed.')) +
      '<div class="gx-f"><label style="font-weight:400"><input type="checkbox" id="e-cap40"> Apply the 40% ceiling of Rule 25(2), Income-tax Rules, 2026 (domestic company / eligible taxpayer that has exercised the concessional option; Tax Year 2026-27 only)</label></div>' +
      asset +
      '<h3>Block brought-forward WDV override (optional)</h3>' + row(sel('bo-block', 'Block', block_opts()), n('bo-val', 'WDV at start of the selected year Rs.'), f('bo-reason', 'Reason (mandatory)')) + '<div class="gx-btns">' + btn('bo-add', 'Apply override', True) + '</div><div id="bo-list"></div>' +
      '<h3>Dashboard</h3><div id="ds-out"></div></div></div>'
      '<div id="t-co" hidden><div class="gw-box"><div id="co-out"></div></div></div>'
      '<div id="t-tx" hidden><div class="gw-box"><div id="tx-out"></div></div></div>'
      '<div id="t-sc" hidden><div class="gw-box"><div id="sc-out"></div></div></div>'
      '<div id="t-rc" hidden><div class="gw-box"><div id="rc-out"></div></div></div>'
      '<div id="t-ov" hidden><div class="gw-box"><h3>Override audit trail</h3><div id="ov-out"></div></div></div>'
      '<div id="t-ru" hidden><div class="gw-box"><div id="ru-out"></div></div></div>'
      '<div id="t-ex" hidden><div class="gw-box"><h3>Excel workbook (14 sheets, linked formulas)</h3><div class="gx-btns">' + btn('x-xl', 'Download Excel workbook') + '</div>'
      '<h3>A4 PDF reports</h3><div class="gx-btns">' + btn('x-p1', 'Fixed Asset Register', True) + btn('x-p2', 'Asset-wise Depreciation Schedule', True) + btn('x-p3', 'Companies Act Working', True) + btn('x-p4', 'Income-tax Working', True) + btn('x-p5', 'Block-wise WDV Statement', True) + btn('x-p6', 'Annual Depreciation Summary', True) + btn('x-p7', 'Tax vs Book Reconciliation', True) + '</div><div id="x-msg" class="gx-n"></div></div></div>'
      '</div></div>')
    js = '(function(){var s=["engine.js","ui.js","reports.js"],i=0;function n(){if(i>=s.length)return;var e=document.createElement("script");e.src="assets/depwork/"+s[i++]+"?v=20261218";e.onload=n;document.body.appendChild(e)}n()})();'
    basis = ['Book depreciation: Companies Act, 2013, Schedule II Part C useful lives (effective 01-04-2014). The life table was taken from the ICAI Navi Mumbai Branch summary and AdvocateKhoj; the MCA gazette text was not retrieved, so every life is marked as a secondary-source copy to be verified. Intangible assets follow the applicable accounting standard, not Schedule II.',
             'Tax depreciation, Tax Year 2026-27: Income-tax Act, 2025, section 33 and Income-tax Rules, 2026, Rule 25 with Appendix I - verified against the supplied statute text (half-rate where put to use for less than 180 days; additional depreciation 20% / 10%). FY 2022-23 to 2025-26 use the Income-tax Act, 1961 (section 32 and Rule 5): not verified against official text. Years outside these ranges are blocked, not guessed.',
             'Not modelled: the profit limitation on depreciation, unabsorbed depreciation carry-forward, special-rate items outside the loaded blocks, power-generation Appendix II rates, transitional Schedule II adjustments for FY 2014-15, and component accounting. Pro-rata uses actual days. Residual value defaults to the 5% ceiling only when left blank. Computation working paper only; it is not an audit report, return or certificate.']
    return ('calc-depreciation.html', 'Fixed Asset and Depreciation Calculator | MADIVA ARTHNITI ADVISORS LLP',
            'Companies Act Schedule II and Income-tax block depreciation calculator with asset register, year-wise schedules, tax vs book reconciliation, Excel workbook and A4 PDF reports. Runs in your browser.',
            'Fixed Asset &amp; Depreciation Calculator', 'Companies Act (SLM and WDV) and Income-tax block depreciation, schedules, reconciliation, Excel and PDF reports.', 'Depreciation Calculator', inner, js, basis)

PAGES = [p_dep]

def build_pages(page, hero, cta, OUT):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'depwork')
    os.makedirs(os.path.join(OUT, 'assets', 'depwork'), exist_ok=True)
    for fn in ('engine.js', 'ui.js', 'reports.js'):
        shutil.copy(os.path.join(here, fn), os.path.join(OUT, 'assets', 'depwork', fn))
    for fn in PAGES:
        f, title, desc, h1, intro, crumb, inner, js, basis = fn()
        page(f, title, desc, f, shell(hero, cta, h1, intro, crumb, inner, js, basis), HEAD)
