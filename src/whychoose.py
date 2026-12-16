# Premium "Why choose MADIVA" section for about.html#why (plain concatenation, no %-formatting)
def _i(p):
    return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'

IC = {
 'partner': _i('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 11l2 2 4-4"/>'),
 'law': _i('<path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 7a3 3 0 006 0zM19 7l-3 7a3 3 0 006 0z"/>'),
 'valid': _i('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>'),
 'lock': _i('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/><circle cx="12" cy="16" r="1.2"/>'),
 'clock': _i('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>'),
 'team': _i('<circle cx="8" cy="9" r="2.8"/><circle cx="17" cy="10" r="2.3"/><path d="M2.5 20c0-3 2.5-5.2 5.5-5.2S13.5 17 13.5 20M14.5 15.2c.8-.3 1.5-.4 2.5-.4 2.5 0 4.5 1.8 4.5 4.6"/>'),
 'flow': _i('<path d="M4 7h12l-3-3M20 17H8l3 3"/><circle cx="4" cy="17" r="0.8"/><circle cx="20" cy="7" r="0.8"/>'),
 'grid': _i('<rect x="3.5" y="3.5" width="7" height="7" rx="1.2"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.2"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.2"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.2"/>'),
 'net': _i('<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="18" r="2.2"/><circle cx="19" cy="18" r="2.2"/><path d="M10.8 7l-4.6 9M13.2 7l4.6 9M7.2 18h9.6"/>'),
 'pin': _i('<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0113 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>'),
}
def _ci(p): return '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'
IND = {
 'Transport & logistics': '<rect x="2" y="7" width="12" height="9" rx="1"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>',
 'Pharma & healthcare': '<path d="M12 4v16M4 12h16"/><rect x="3" y="3" width="18" height="18" rx="4"/>',
 'Trading & distribution': '<path d="M3 17l5-5 4 3 8-8"/><path d="M15 7h5v5"/>',
 'Manufacturing': '<path d="M3 20V9l6 4V9l6 4V5h6v15z"/>',
 'Garments & textiles': '<path d="M8 4l-5 4 3 3 2-1v10h8V10l2 1 3-3-5-4a4 4 0 01-8 0z"/>',
 'Real estate & leasing': '<path d="M4 20V8l8-5 8 5v12z"/><path d="M10 20v-6h4v6"/>',
 'Tea, oil & allied': '<path d="M12 3s5 5.5 5 10a5 5 0 01-10 0c0-4.5 5-10 5-10z"/>',
 'Export & import': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 'Food & beverages': '<path d="M6 3v8a2 2 0 004 0V3M8 11v10M16 3c-2 2-2 6 0 8v10"/>',
 'Fuel retail': '<rect x="4" y="3" width="9" height="18" rx="1"/><path d="M13 9h3a2 2 0 012 2v5a1.5 1.5 0 003 0V8l-3-3M7 8h3"/>',
 'Technology & services': '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/>',
 'Education': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
}
SV_SERVE = '<path d="M12 3l8 9-8 9-8-9z"/>'

CSS = """
.wm{--n:#102442;--g:#C6A15B;--iv:#FAF8F2;background:var(--iv);padding:56px 0 60px}
.wm .wrap{max-width:1120px}
.wm h2.wm-h{font-family:Georgia,'Times New Roman',serif;color:var(--n);font-size:clamp(1.7rem,3.4vw,2.4rem);text-align:center;margin:0 0 6px}
.wm .wm-sub{text-align:center;color:#4a5668;margin:0 auto 6px;max-width:560px}
.wm .wm-rule{width:64px;height:3px;background:var(--g);margin:12px auto 34px;border-radius:2px}
.wm-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.wm-card{position:relative;background:#fff;border:1px solid rgba(198,161,91,.55);border-radius:14px;padding:26px 24px 24px;box-shadow:0 6px 20px rgba(16,36,66,.07);transition:transform .25s,box-shadow .25s,border-color .25s;display:flex;flex-direction:column;min-height:176px}
.wm-card:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(16,36,66,.14);border-color:var(--g)}
.wm-top{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:12px}
.wm-num{font-family:Georgia,serif;font-size:2.7rem;line-height:1;color:var(--g);font-weight:700;letter-spacing:-1px}
.wm-ico{color:var(--g);border:1px solid rgba(198,161,91,.6);border-radius:50%;width:48px;height:48px;display:flex;align-items:center;justify-content:center;background:var(--iv)}
.wm-card h3{font-family:Georgia,serif;color:var(--n);font-size:1.12rem;letter-spacing:.09em;text-transform:uppercase;margin:0 0 6px}
.wm-card p{margin:0;color:#3d4a5e;font-size:.97rem;line-height:1.5}
.wm-ban{margin-top:30px;background:linear-gradient(135deg,#0c1c36,#102442 60%,#17305a);border-radius:14px;display:grid;grid-template-columns:repeat(3,1fr);box-shadow:0 10px 28px rgba(16,36,66,.25);border-top:3px solid var(--g)}
.wm-bi{display:flex;gap:16px;align-items:center;padding:26px 26px}
.wm-bi+.wm-bi{border-left:1px solid rgba(198,161,91,.4)}
.wm-bi .wm-bic{color:var(--g);flex:none;border:1px solid rgba(198,161,91,.55);border-radius:50%;width:54px;height:54px;display:flex;align-items:center;justify-content:center}
.wm-bi h3{color:#fff;font-size:.92rem;letter-spacing:.1em;margin:0 0 4px;font-family:Georgia,serif}
.wm-bi p{color:#d9dfeb;margin:0;font-size:.93rem;line-height:1.45}
.wm-sec{margin-top:46px}
.wm-sec h3.wm-t{font-family:Georgia,serif;color:var(--n);font-size:1.4rem;margin:0 0 4px}
.wm-sec .wm-r{width:44px;height:3px;background:var(--g);border-radius:2px;margin:8px 0 18px}
.wm-chips{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:0;list-style:none}
.wm-chips li{display:inline-flex;align-items:center;gap:8px;background:#fff;color:var(--n);border:1px solid var(--g);border-radius:999px;padding:8px 16px;font-size:.93rem;font-weight:500;box-shadow:0 2px 6px rgba(16,36,66,.05);transition:background .2s,transform .2s}
.wm-chips li:hover{background:var(--n);color:#fff;transform:translateY(-2px)}
.wm-chips li svg{color:var(--g);flex:none}
.wm-map{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:30px;align-items:center}
.wm-st li{border-radius:8px;padding:8px 14px}
.wm-st li b{font-family:Georgia,serif;color:var(--g);font-size:.8rem;margin-right:2px}
.wm-in{width:100%;height:auto;max-width:240px;margin:0 auto;display:block}
.wm-note{margin-top:18px;color:#5a6577;font-size:.9rem;font-style:italic}
@media(max-width:980px){.wm-grid{grid-template-columns:repeat(2,1fr)}.wm-ban{grid-template-columns:1fr}.wm-bi+.wm-bi{border-left:0;border-top:1px solid rgba(198,161,91,.4)}.wm-map{grid-template-columns:1fr}.wm-in{max-width:200px}}
@media(max-width:560px){.wm{padding:40px 0}.wm-grid{gap:12px}.wm-card{padding:16px 14px;min-height:0}.wm-num{font-size:2rem}.wm-ico{width:38px;height:38px}.wm-ico svg{width:20px;height:20px}.wm-card h3{font-size:.86rem;letter-spacing:.05em}.wm-card p{font-size:.86rem}.wm-chips{gap:7px}.wm-chips li{padding:6px 11px;font-size:.84rem}.wm-bi{padding:18px}}
@media(max-width:380px){.wm-grid{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.wm-card,.wm-chips li{transition:none}.wm-card:hover,.wm-chips li:hover{transform:none}}
"""

MAP = ('<svg class="wm-in" viewBox="0 0 232 232" role="img" aria-label="Stylised outline of India, illustration only">'
 '<path d="M58 15 L80 26 L94 37 L91 48 L102 62 L109 66 L130 76 L159 81 L163 90 L172 89 L188 88 L210 80 L224 78 L217 87 L210 94 L202 105 L195 116 L192 123 L184 112 L177 120 L159 125 L148 138 L138 143 L120 159 L103 170 L104 188 L100 207 L89 218 L84 224 L76 213 L66 192 L58 170 L51 156 L50 138 L48 127 L33 132 L22 121 L33 116 L19 112 L37 105 L33 94 L44 80 L55 69 L62 58 L58 44z" fill="#C6A15B" fill-opacity=".14" stroke="#C6A15B" stroke-width="2" stroke-linejoin="round"/>'
 '<circle cx="158" cy="116" r="4" fill="#C6A15B"/><circle cx="158" cy="116" r="9" fill="none" stroke="#C6A15B" stroke-opacity=".5"/></svg>')

def section(promises, serve, industries, states):
    cards = ''
    icons = ['partner', 'law', 'valid', 'lock', 'clock', 'team']
    for n, (a, t) in enumerate(promises):
        cards += ('<article class="wm-card"><div class="wm-top"><span class="wm-num" aria-hidden="true">' + ('%02d' % (n + 1)) + '</span><span class="wm-ico">' + IC[icons[n]] + '</span></div><h3>' + a + '</h3><p>' + t + '.</p></article>')
    ban = [('flow', 'End-to-end compliance', 'From accounting to regulatory filings.'),
           ('grid', 'Multi-disciplinary expertise', 'Tax, GST, ROC and beyond.'),
           ('net', 'Practitioner network', 'Backed by experienced professionals.')]
    b = ''.join('<div class="wm-bi"><span class="wm-bic">' + IC[k] + '</span><div><h3>' + h.upper() + '</h3><p>' + p + '</p></div></div>' for k, h, p in ban)
    sv = ''.join('<li>' + _ci(SV_SERVE) + x.replace('&', '&amp;') + '</li>' for x in serve)
    ind = ''.join('<li>' + _ci(IND.get(x, SV_SERVE)) + x.replace('&', '&amp;') + '</li>' for x in industries)
    st = ''.join('<li><b>' + ('%02d' % (i + 1)) + '</b> ' + x + '</li>' for i, x in enumerate(states))
    return ('<section class="sec wm" id="why"><style>' + CSS + '</style><div class="wrap">'
      '<h2 class="wm-h">Why choose MADIVA</h2><p class="wm-sub">Six commitments behind every engagement.</p><div class="wm-rule"></div>'
      '<div class="wm-grid">' + cards + '</div><div class="wm-ban">' + b + '</div>'
      '<div class="wm-sec"><h3 class="wm-t">Whom we serve</h3><div class="wm-r"></div><ul class="wm-chips">' + sv + '</ul></div>'
      '<div class="wm-sec"><h3 class="wm-t">Industries we know</h3><div class="wm-r"></div><ul class="wm-chips">' + ind + '</ul></div>'
      '<div class="wm-sec"><h3 class="wm-t">GST footprint: eleven states</h3><div class="wm-r"></div><div class="wm-map"><ul class="wm-chips wm-st">' + st + '</ul>' + MAP + '</div>'
      '<p class="wm-note">Figures are approximate. In keeping with our duty of confidentiality, no client is named.</p></div>'
      '</div></section>')
