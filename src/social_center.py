# -*- coding: utf-8 -*-
"""Employment & Social Security: official government resources (EPFO and ESIC) for payroll-professional-tax.html."""
import re
import gst_center as G
VERIFIED = '14 December 2026'
EPFO = 'https://www.epfindia.gov.in/'
EMP = 'https://unifiedportal-emp.epfindia.gov.in/epfo/'
ESIC = 'https://esic.gov.in/'
TITLE = 'Employment & Social Security: Official Government Resources'
SUB = "Direct Access to India's Statutory Social Security, Provident Fund and Employee Insurance Administration Platforms."
EPFO_TILES = [('Employer Login', 'user', 'Employer Unified Portal', EMP), ('Electronic Challan-cum-Return (ECR)', 'doc', 'Via the Employer Portal', EMP),
 ('Monthly PF Contributions', 'ret', 'Via the Employer Portal', EMP), ('Employee Joining and Exit Updates', 'track', 'Via the Employer Portal', EMP),
 ('UAN and Member Management', 'user', 'Via the Employer Portal', EMP), ('Employer Profile', 'portal', 'Via the Employer Portal', EMP),
 ('PF Payment and Challan', 'pay', 'Via the Employer Portal', EMP), ('Digital Signature Services', 'scale', 'Via the Employer Portal', EMP),
 ('EPF Notifications and Circulars', 'bell', 'Official EPFO website', EPFO)]
ESIC_TILES = [('Employer Login', 'user', 'On the official ESIC homepage', ESIC), ('Insured Person Login', 'user', 'On the official ESIC homepage', ESIC),
 ('Employee Insurance Registration', 'doc', 'On the official ESIC homepage', ESIC), ('Monthly Contribution Compliance', 'ret', 'On the official ESIC homepage', ESIC),
 ('E-Challan Payment', 'pay', 'On the official ESIC homepage', ESIC), ('Employee Insurance Records', 'track', 'On the official ESIC homepage', ESIC),
 ('Medical Benefits Information', 'help', 'On the official ESIC homepage', ESIC), ('Grievance Services', 'help', 'On the official ESIC homepage', ESIC),
 ('Official Circulars and Notifications', 'bell', 'On the official ESIC homepage', ESIC)]
AR = '&#8599;'
CSS = """<style>
.ss{background:#FAF6EC;padding:56px 0}.ss .wrap{max-width:1160px;margin:0 auto;padding:0 16px}
.ss-hd{background:linear-gradient(120deg,#0A1830,#12284D);border-radius:18px 18px 0 0;padding:28px 30px;color:#fff;border-bottom:3px solid #B8892B}
.ss-hd small{color:#DDB760;font-weight:700;letter-spacing:.07em;font-size:.74rem;text-transform:uppercase}
.ss-hd h2{color:#fff;font-size:clamp(1.3rem,3vw,1.9rem);margin:8px 0 8px;line-height:1.25;font-family:Georgia,'Times New Roman',serif}
.ss-hd p{color:#D8DEE9;margin:0;max-width:760px}
.ss-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px;background:#fff;border:1px solid #E4D9BC;border-top:0;border-radius:0 0 18px 18px;padding:24px}
@media(max-width:900px){.ss-grid{grid-template-columns:1fr}}
.ss-card{background:#fff;border:1px solid #E4D9BC;border-radius:16px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 10px 26px rgba(10,24,48,.08);transition:transform .2s,box-shadow .2s}
.ss-card:hover{transform:translateY(-3px);box-shadow:0 16px 34px rgba(10,24,48,.15)}
.ss-ch{background:#0A1830;padding:18px 20px;display:flex;gap:14px;align-items:center}
.ss-mark{flex:0 0 auto;width:54px;height:54px;border-radius:12px;background:#F3ECD9;color:#0A1830;font-weight:800;font-size:.95rem;display:flex;align-items:center;justify-content:center;border:2px solid #B8892B;letter-spacing:.02em}
.ss-ch h3{color:#fff;font-size:1.08rem;margin:0 0 2px;line-height:1.25}.ss-ch span{color:#DDB760;font-size:.78rem}
.ss-pill{margin-left:auto;background:rgba(40,160,90,.18);color:#47C27F;border-radius:999px;padding:3px 11px;font-size:.72rem;font-weight:700;white-space:nowrap}
.ss-d{padding:16px 20px 4px;color:#4A5568;font-size:.93rem;margin:0}
.ss-t{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:14px 20px;list-style:none;margin:0}
@media(max-width:560px){.ss-t{grid-template-columns:1fr}.ss-pill{display:none}}
.ss-t a{display:flex;gap:10px;align-items:center;text-decoration:none;color:#0A1830;background:#F6F2E8;border:1px solid #EFE7D1;border-radius:12px;padding:10px 12px;height:100%;box-sizing:border-box;transition:background .15s,border-color .15s}
.ss-t a:hover{background:#fff;border-color:#B8892B}
.ss-t svg{flex:0 0 22px;width:22px;height:22px;stroke:#B8892B;fill:none;stroke-width:1.6}
.ss-t b{display:block;font-size:.88rem;line-height:1.25}.ss-t small{display:block;color:#6B7280;font-size:.72rem;margin-top:2px}
.ss-t .go{margin-left:auto;color:#8A6720;font-size:.9rem}
.ss-ft{margin-top:auto;border-top:1px solid #E4D9BC;background:#F6F2E8;padding:16px 20px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.ss-btn{display:inline-block;background:#0A1830;color:#fff;text-decoration:none;font-weight:700;font-size:.82rem;letter-spacing:.03em;padding:11px 18px;border-radius:10px;border:1px solid #B8892B;box-shadow:0 3px 0 #B8892B}
.ss-btn:hover{background:#12284D}.ss-btn2{color:#0A1830;font-weight:700;font-size:.8rem;text-decoration:underline}
.ss-note{margin:18px 0 0;background:#fff;border:1px solid #E4D9BC;border-radius:12px;padding:14px 18px;color:#4A5568;font-size:.86rem}
@media(prefers-reduced-motion:reduce){.ss-card{transition:none}.ss-card:hover{transform:none}}
</style>"""

def _tiles(items, e):
    return ''.join('<li><a href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens an official government website in a new tab)"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><span><b>%s</b><small>%s</small></span><span class="go" aria-hidden="true">%s</span></a></li>' % (u, e(t), G.IC[i], e(t), e(c), AR) for t, i, c, u in items)

def section(e):
    epfo = ('<article class="ss-card"><div class="ss-ch"><span class="ss-mark" aria-hidden="true">EPFO</span><div><h3>EPFO &ndash; Provident Fund Administration</h3><span>Employees&rsquo; Provident Fund Organisation, Ministry of Labour &amp; Employment</span></div><span class="ss-pill">Government Resource</span></div>'
            '<p class="ss-d">Official access to employer services, PF contributions, ECR filing, member administration and statutory provident fund resources.</p><ul class="ss-t">%s</ul>'
            '<div class="ss-ft"><a class="ss-btn" href="%s" target="_blank" rel="noopener noreferrer">ACCESS OFFICIAL EPFO PORTAL %s</a><a class="ss-btn2" href="%s" target="_blank" rel="noopener noreferrer">EMPLOYER UNIFIED PORTAL %s</a></div></article>') % (_tiles(EPFO_TILES, e), EPFO, AR, EMP, AR)
    esic = ('<article class="ss-card"><div class="ss-ch"><span class="ss-mark" aria-hidden="true">ESIC</span><div><h3>ESIC &ndash; Employee State Insurance Administration</h3><span>Employees&rsquo; State Insurance Corporation, Ministry of Labour &amp; Employment</span></div><span class="ss-pill">Government Resource</span></div>'
            '<p class="ss-d">Official access to employer registration, employee insurance, contribution payments, e-Challan and statutory insurance resources.</p><ul class="ss-t">%s</ul>'
            '<div class="ss-ft"><a class="ss-btn" href="%s" target="_blank" rel="noopener noreferrer">ACCESS OFFICIAL ESIC PORTAL %s</a></div></article>') % (_tiles(ESIC_TILES, e), ESIC, AR)
    html = ('<section class="ss" id="social-security"><div class="wrap"><div class="ss-hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h2>EMPLOYMENT &amp; SOCIAL SECURITY &ndash; OFFICIAL GOVERNMENT RESOURCES</h2><p>@SUB@</p></div>'
            '<div class="ss-grid">@EPFO@@ESIC@</div><p class="ss-note"><b>Official resources, not MADIVA services.</b> EPFO and ESIC are Government of India bodies. These links open their own websites in a new tab, last checked on @V@. Each tile opens the portal or homepage where that service is found; sign in with your own credentials. MADIVA never asks for your password, OTP or DSC PIN, and is not part of or endorsed by EPFO or ESIC. Our PF, ESI and payroll compliance services are on the Payroll, PF, ESI and Professional Tax page.</p></div></section>')
    for k, v in (('@SUB@', e(SUB)), ('@EPFO@', epfo), ('@ESIC@', esic), ('@V@', VERIFIED)):
        html = html.replace(k, v)
    return CSS + html

def inject(html, e):
    """Payroll page: plain navy hero (no photo) with the full official-resources section directly below it."""
    m = re.search(r'<section class="phero".*?<h1>(.*?)</h1>.*?</section>', html, flags=re.S)
    h1 = m.group(1) if m else 'Payroll, PF, ESI and Professional Tax'
    html = re.sub(r'<section class="phero".*?</section>', '<h1 class="sr">' + h1 + '</h1>', html, count=1, flags=re.S)
    html = re.sub(r'<h2>Official sources</h2><ul class="ticks">.*?</ul>', '<h2>Official sources</h2><p>EPFO and ESIC official portals and quick-access links are in the <a href="#social-security">Employment &amp; Social Security: Official Government Resources</a> section near the top of this page.</p>', html, count=1, flags=re.S)
    return html.replace('<main id="main">', section(e) + '<main id="main">', 1)
