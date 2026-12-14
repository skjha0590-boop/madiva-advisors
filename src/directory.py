# Contact & Client Support Directory. Uses ONLY the firm's own verified details from CFG (content.py).
CATS=[
 ('General Business Enquiries','Start here for new work',['Business enquiries','Professional consultation','New client registration'],'General enquiry'),
 ('Taxation & Compliance Support','Statutory compliance queries',['Income Tax','GST','TDS and TCS','ROC and MCA','West Bengal Professional Tax','PF and ESIC'],'Taxation and compliance'),
 ('Corporate & Accounting Services','Company, books and reporting',['Company and LLP formation','Accounting and bookkeeping','Financial reporting','Corporate compliance'],'Corporate and accounting'),
 ('Client Portal Support','For registered clients',['Login assistance','Registration assistance','Compliance status enquiries','Document submission assistance'],'Client portal support'),
]
CSS='''<style>
.cd{background:#fff;padding:56px 0}.cd-w{max-width:1100px;margin:0 auto;padding:0 16px}
.cd h2{font-family:Georgia,'Times New Roman',serif;color:#0A1830;font-size:30px;margin:0 0 6px}
.cd-sub{color:#4a5568;margin:0 0 6px;max-width:760px}
.cd-head{display:grid;grid-template-columns:1.1fr 1.2fr 1.2fr;gap:24px;padding:12px 0;margin-top:22px;border-bottom:2px solid #B8892B;color:#0A1830;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase}
.cd-row{display:grid;grid-template-columns:1.1fr 1.2fr 1.2fr;gap:24px;padding:26px 0;border-bottom:1px solid #e3d9c2}
.cd-row:last-child{border-bottom:2px solid #0A1830}
.cd-row h3{margin:0 0 4px;font-family:Georgia,serif;color:#0A1830;font-size:20px;line-height:1.25}
.cd-row .tg{color:#8a6a1f;font-size:13px;margin:0 0 10px}
.cd-row ul{margin:0;padding:0 0 0 18px;color:#2d3748;font-size:14px;line-height:1.7}
.cd-row ul li::marker{color:#B8892B}
.cd-c{display:flex;flex-direction:column;gap:12px;font-size:15px;color:#1a202c}
.cd-c small{display:block;color:#6b7280;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:2px}
.cd-c a{color:#0A1830;font-weight:600;text-decoration:none;border-bottom:1px solid #C6A15B;word-break:break-word}
.cd-c a:hover,.cd-c a:focus{color:#8a6a1f}
.cd-btn{display:inline-block;margin-top:4px;padding:8px 14px;border:1px solid #0A1830;border-radius:4px;background:#0A1830;color:#fff!important;border-bottom:1px solid #0A1830!important;font-size:13px;font-weight:600}
.cd-btn.g{background:#B8892B;border-color:#B8892B;color:#0A1830!important}
.cd-note{margin-top:20px;padding:14px 16px;background:#FFFDF8;border-left:3px solid #B8892B;color:#4a5568;font-size:13px;line-height:1.6}
.cd-ml{display:none}
@media(max-width:820px){.cd-head{display:none}.cd-row{grid-template-columns:1fr;gap:14px;padding:22px 0}.cd-ml{display:block}}
</style>'''
def build(C,WA,e):
    ph='+91'+C['phone']
    hours=C['hours'] if not C['hours'].startswith('[') else 'Office hours will be displayed here once confirmed by the firm'
    rows=''
    for t,tag,items,svc in CATS:
        rows+=('<div class="cd-row"><div><h3>%s</h3><p class="tg">%s</p><ul>%s</ul></div>'
         '<div class="cd-c"><div><small>Phone</small><a href="tel:%s">%s</a><br><a href="tel:+91%s">%s</a></div><div><small>WhatsApp</small><a href="%s" target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a></div></div>'
         '<div class="cd-c"><div><small>Email</small><a href="mailto:%s?subject=%s">%s</a><br><a href="mailto:%s?subject=%s">%s</a></div><div><small>Operating hours</small>%s</div>'
         '<div><a class="cd-btn" href="#enquiry">Send an enquiry</a></div></div></div>')%(
         e(t),e(tag),''.join('<li>%s</li>'%e(i) for i in items),ph,e(C['phone_disp']),C['phone2'],e(C['phone2_disp']),WA,C['email'],e(svc).replace(' ','%20'),C['email'],C['email2'],e(svc).replace(' ','%20'),C['email2'],e(hours))
    return (CSS+'<section class="cd" id="directory"><div class="cd-w"><h2>Official Contact &amp; Client Support Directory</h2>'
     '<p class="cd-sub">%s<br>Website: <a href="https://madiva.in/" style="color:#0A1830">madiva.in</a> &middot; Office: %s</p>'
     '<div class="cd-head"><div>Department / service</div><div>Phone &amp; WhatsApp</div><div>Email &amp; operating hours</div></div>%s'
     '<p class="cd-note">These are the firm&rsquo;s own business contact details. MADIVA is not part of, or endorsed by, the Income Tax Department, GST Council, MCA, EPFO, ESIC or any other government body. For government helplines, use the official portals. Please do not send PAN, Aadhaar, passwords, OTPs or bank details by email or WhatsApp.</p></div></section>')%(
     e(C['name']),e(C['addr']),rows)
