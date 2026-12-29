import re
# -*- coding: utf-8 -*-
# Premium redesign generator. Run: SITE_URL=https://USER.github.io/REPO python src/build.py
import os, html, json
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'content.py'),encoding='utf-8').read())
exec(open(os.path.join(HERE,'content2.py'),encoding='utf-8').read())
exec(open(os.path.join(HERE,'content4.py'),encoding='utf-8').read())
SERVICE_LIST=list(SERVICE_LIST)+list(REG_LIST)
import service_config as SCFG
SERVICE_LIST=[x for x in SERVICE_LIST if x[0] not in SCFG.OLD_FILES]+[(SCFG.FILE,SCFG.NAME,'roc',SCFG.SVC_BLURB)]
SERVICE_LIST=[((x[0],SCFG.TDS_NAME,x[2],SCFG.TDS_BLURB) if x[0]==SCFG.TDS_FILE else x) for x in SERVICE_LIST]
SERVICE_LIST=[((x[0],SCFG.IT_NAME,x[2],SCFG.IT_BLURB) if x[0]==SCFG.IT_FILE else x) for x in SERVICE_LIST]
SERVICE_LIST=[x for x in SERVICE_LIST if x[0]!=SCFG.WB_FILE]+[(SCFG.WB_FILE,SCFG.WB_NAME,[y[2] for y in SERVICE_LIST if y[0]=='gst-consultancy.html'][0],SCFG.WB_BLURB)]
# Positioning update: the eight professional service areas lead the list (same page files, new headings and descriptions).
_NEW={
'gst-consultancy.html':('GST and Indirect Tax Advisory','Registration strategy, input tax credit governance, return and reconciliation oversight, and representation in notices and assessments.'),
SCFG.IT_FILE:(SCFG.IT_NAME,SCFG.IT_BLURB),
SCFG.TDS_FILE:(SCFG.TDS_NAME,SCFG.TDS_BLURB),
'accounting-bookkeeping.html':('Accounting, Financial Reporting and MIS','Books of account, financial statements under applicable frameworks, and management information built for decisions.'),
'management-reporting.html':('Financial Management and Business Analytics','Cash-flow monitoring, ratio and variance analysis, budgeting support and performance reporting.'),
SCFG.FILE:(SCFG.NAME,SCFG.SVC_BLURB),
SCFG.WB_FILE:(SCFG.WB_NAME,SCFG.WB_BLURB),
'business-advisory.html':('Business Structuring, MSME and Startup Advisory','Entity selection, Udyam and Startup India registrations, and compliance roadmaps for growing enterprises.')}
_by={x[0]:x for x in SERVICE_LIST}
_lead=[(f,_NEW[f][0],_by[f][2],_NEW[f][1]) for f in _NEW if f in _by]
SERVICE_LIST=_lead+[x for x in SERVICE_LIST if x[0] not in _NEW]
SERVICE_AZ=sorted(SERVICE_LIST,key=lambda x:x[1].lower())
OUT=os.path.join(HERE,'..','dist')
SITE_URL=os.environ.get('SITE_URL','').rstrip('/')
if 'github.io' in SITE_URL: SITE_URL='https://madiva.in'  # official domain is canonical
e=html.escape
C=CFG
WA='https://wa.me/%s?text=%s'%(C['wa'],'Hello%20MADIVA%20ARTHNITI%20ADVISORS%20LLP%2C%20I%20would%20like%20to%20make%20an%20enquiry.')
MAP='https://www.google.com/maps/search/?api=1&query=Holding+No+366+Malipara+Santanu+Bastralay+Boral+Kolkata+700154'
MAPEMBED='https://maps.google.com/maps?q=Boral%2C%20Kolkata%20700154&output=embed'
def raw(p,s=20): return '<svg class="ic" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'%(s,s,p)
PHI='<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
WAI='<path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c.5 2.5 2.5 4.5 5 5l1-1.5-2-1-1 .8c-.8-.4-1.5-1.1-1.9-1.9l.8-1-1-2z"/>'
MLI='<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'

# ---------------- QUICK ACCESS ----------------
QA_CARDS='<a class="qa-card" href="https://www.whatsapp.com/" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="#25D366" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></span><span class="qa-t"><b>WhatsApp</b><small>Message us or your own contacts</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">WhatsApp (opens the official website in a new tab)</span></a><a class="qa-card" href="https://mail.google.com/" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="#EA4335" aria-hidden="true"><path d="M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145C21.69 2.28 24 3.434 24 5.457z"/></svg></span><span class="qa-t"><b>Gmail</b><small>Google email</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">Gmail (opens the official website in a new tab)</span></a><a class="qa-card" href="https://www.google.com/" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="#4285F4" aria-hidden="true"><path d="M12.48 10.92v3.28h7.84c-.24 1.84-.853 3.187-1.787 4.133-1.147 1.147-2.933 2.4-6.053 2.4-4.827 0-8.6-3.893-8.6-8.72s3.773-8.72 8.6-8.72c2.6 0 4.507 1.027 5.907 2.347l2.307-2.307C18.747 1.44 16.133 0 12.48 0 5.867 0 .307 5.387.307 12s5.56 12 12.173 12c3.573 0 6.267-1.173 8.373-3.36 2.16-2.16 2.84-5.213 2.84-7.667 0-.76-.053-1.467-.173-2.053H12.48z"/></svg></span><span class="qa-t"><b>Google</b><small>Search and Google account</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">Google (opens the official website in a new tab)</span></a><a class="qa-card" href="https://mail.yahoo.com/" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#6001D2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></span><span class="qa-t"><b>Yahoo Mail</b><small>Yahoo email</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">Yahoo Mail (opens the official website in a new tab)</span></a><a class="qa-card" href="https://outlook.live.com/" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#0A64AD" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></span><span class="qa-t"><b>Microsoft Outlook</b><small>Microsoft email and calendar</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">Microsoft Outlook (opens the official website in a new tab)</span></a>'

LI_CARD='''<a class="qa-card" href="https://www.linkedin.com/company/145581775/" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="#0A66C2" aria-hidden="true"><path d="M6.9 8.9H3.7V20h3.2V8.9zM5.3 4a1.9 1.9 0 1 0 0 3.8 1.9 1.9 0 0 0 0-3.8zM20.3 13.5c0-3-1.6-4.8-4.2-4.8-1.3 0-2.3.7-2.7 1.4V8.9h-3.1V20h3.2v-5.9c0-1.6.8-2.6 2-2.6s1.8.9 1.8 2.6V20h3.2z"/></svg></span><span class="qa-t"><b>LinkedIn</b><small>Connect with us</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">LinkedIn (opens in a new tab)</span></a>'''
def _pc(name,sub,url,ab):
    return ('<a class="qa-card" href="%s" target="_blank" rel="noopener noreferrer"><span class="qa-ic"><span class="qa-ab" aria-hidden="true">%s</span></span><span class="qa-t"><b>%s</b><small>%s</small></span><span class="qa-go" aria-hidden="true">Open &#8599;</span><span class="sr">%s (opens the official website in a new tab)</span></a>')%(url,ab,name,sub,name)
PU_TOOLS=''.join(_pc(*x) for x in [
 ('Google Maps','Maps, locations and directions','https://maps.google.com/','Mp'),
 ('YouTube','Video learning and tutorials','https://www.youtube.com/','YT'),
 ('Google Docs','Collaborative online documents','https://docs.google.com/','Dc'),
 ('Google Sheets','Online spreadsheets and data','https://sheets.google.com/','Sh'),
 ('Google Forms','Online forms and surveys','https://forms.google.com/','Fm'),
 ('ICAI UDIN Search','Search the ICAI website for UDIN information','https://search.icai.org/search?querystring=udin','IC'),
 ('ChatGPT','Opens the official ChatGPT website (OpenAI)','https://chatgpt.com/','GP'),
 ('Claude AI','Opens the official Claude website (Anthropic)','https://claude.ai/','Cl')])
QA_CARDS+=''.join(_pc(*x) for x in [
 ('Groww','Investing and trading platform','https://groww.in/','Gr'),
 ('Motilal Oswal','Broking and investment services','https://www.motilaloswal.com/','MO')])
PU_GOV=''.join(_pc(*x) for x in [
 ('Income Tax','Returns, e-proceedings and statements','https://www.incometax.gov.in/','IT'),
 ('Income Tax e-Filing Portal','Taxpayer services on the e-filing portal','https://www.incometax.gov.in/iec/foportal/','EF'),
 ('GST Portal','Registration, returns, payments and notices','https://www.gst.gov.in/','GS'),
 ('GSTR-2B','View GSTR-2B summary (login required)','https://gstr2b.gst.gov.in/gstr2b/auth/gstr2b/summary','2B'),
 ('MCA','Company and LLP filings and records','https://www.mca.gov.in/content/mca/global/en/home.html','MC'),
 ('TRACES','TDS and TCS statements, certificates and defaults','https://traces.tdscpc.gov.in/','TR'),
 ('EPFO','Provident fund member and employer services','https://www.epfindia.gov.in/','PF'),
 ('EPFO Employer Portal','Unified portal for employers (login required)','https://unifiedportal-emp.epfindia.gov.in/epfo/','EE'),
 ('ESIC','Employees\' State Insurance: employer and insured person services','https://www.esic.gov.in/','ES'),
 ('UIDAI','Aadhaar services and updates','https://uidai.gov.in/','UI'),
 ('DigiLocker','Authentic digital documents and certificates','https://www.digilocker.gov.in/','DL'),
 ('Udyam','MSME registration and certificate','https://udyamregistration.gov.in/','UD'),
 ('MSME','Ministry of Micro, Small and Medium Enterprises','https://msme.gov.in/','MS'),
 ('GeM','Government e-Marketplace for public procurement','https://gem.gov.in/','GM')])
def qa(h='qa'):
    return ('<section class="sec qa" id="quick-access" aria-labelledby="qa-h"><div class="wrap"><div class="sh"><div><p class="eyebrow dk">Digital communication</p><h2 id="qa-h">Quick Access</h2></div></div>'
     '<p class="qa-lead">Reach MADIVA directly, or open your own email, calendar and meeting tools in one click.</p>'
     '<div class="qa-contact"><a id="qa-wa" class="btn gold" href="%s" target="_blank" rel="noopener noreferrer">%s WhatsApp Contact Us</a><a id="qa-mail" class="btn navy" href="mailto:%s">%s Contact by Email</a></div>'
     '<h3 class="qa-h3">Official service links</h3><div class="qa-grid">%s</div>'
     '<h3 class="qa-h3">Public use: online tools</h3><div class="qa-grid">%s</div>'
     '<h3 class="qa-h3">Public use: government portals</h3><div class="qa-grid">%s</div>'
     '<p class="qa-note">These buttons open the official websites of each service in a new tab. You sign in with your own account on that service. This website never asks for, stores or sees your password, OTP or messages, and does not connect to any mailbox or drive. Government portals are official public websites; MADIVA is not affiliated with them. Service names and logos belong to their respective owners and are used only to identify the services. No endorsement is implied.</p></div></section>')%(WA,raw(WAI,18),C['email'],raw(MLI,18),QA_CARDS+LI_CARD,PU_TOOLS,PU_GOV)
QA_JS='<script>window.addEventListener("DOMContentLoaded",function(){var c=window.SITE_CONFIG||{},w=document.getElementById("qa-wa"),m=document.getElementById("qa-mail");if(w&&c.WHATSAPP){w.setAttribute("href",["https://wa.me",String(c.WHATSAPP).replace(/\\D/g,"")].join("/")+"?text=Hello%20MADIVA%20ARTHNITI%20ADVISORS%2C%20I%20would%20like%20to%20make%20an%20enquiry.")}if(m&&c.EMAIL){m.setAttribute("href",["mailto",c.EMAIL].join(":"))}});</script>'
PIN='<path d="M12 21s7-6 7-11a7 7 0 1 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>'
ARR='<path d="M5 12h14M13 6l6 6-6 6"/>'
def img(key,w=900,h=None,alt='',cls='',eager=False):
    src=U%(PH[key],w)+('&h=%d'%h if h else '')
    return '<img class="%s" src="%s" alt="%s" width="%d" height="%d" %sdecoding="async" referrerpolicy="no-referrer">'%(cls,src,e(alt),w,h or int(w*0.66),'' if eager else 'loading="lazy" ')
def bgurl(key,w=1600): return U%(PH[key],w)
ALLPAGES=[]
def _hd(m):
    # HD photos: ~2x width for retina screens and higher JPEG quality on the licensed Unsplash photos already used on the site.
    u=m.group(0)
    w=re.search(r'w=(\d+)',u)
    if w:
        nw=int(w.group(1)); u=u.replace('w=%d'%nw,'w=%d'%min(nw*2,2400) if nw<1000 else 'w=%d'%min(int(nw*1.2),1920))
    h=re.search(r'h=(\d+)',u)
    if h: u=u.replace('h=%s'%h.group(1),'h=%d'%(int(h.group(1))*2))
    return re.sub(r'q=\d+','q=82',u)
def _restructure(fn,body):
    """Homepage-only detailed footer pop-up; compact Contact Us on every page; slim legal bar on internal pages."""
    S=re.S
    m=re.search(r'<footer class="ft2".*?</footer>',body,S)
    if not m: return body
    ftx=m.group(0)
    body=re.sub(r'<section class="cta"[^>]*>.*?</section>','',body,flags=S)
    body=re.sub(r'<section class="rc-cta".*?</section>','',body,flags=S)
    body=re.sub(r'<a class="wa-float".*?</a>','',body,count=1,flags=S)
    body=re.sub(r'<div class="dock">.*?</div>','',body,count=1,flags=S)
    contact=('<div class="mdv-cu" id="mdv-cu"><button type="button" class="mdv-cu-b" id="mdv-cu-b" aria-expanded="false" aria-controls="mdv-cu-p">Contact Us</button>'
      '<div class="mdv-cu-p" id="mdv-cu-p" role="group" aria-label="Contact MADIVA"><a href="%s" target="_blank" rel="noopener">WhatsApp</a><a href="tel:+91%s">Call MADIVA</a><a href="contact.html#enquiry">Send Enquiry</a></div></div>')%(WA,C['phone'])
    contact=''  # floating Contact Us button removed; Contact Us page linked from header and footer
    if fn=='index.html':
        inner=re.sub(r'^<footer class="ft2"[^>]*>|</footer>$','',ftx).strip()
        cons=('<section class="mdv-blk"><h3>Book a consultation</h3><p>Tell us what you need. We will tell you what is involved, in writing.</p><p class="mdv-act"><a class="mdv-btn g" href="%s" target="_blank" rel="noopener">WhatsApp Enquiry</a><a class="mdv-btn" href="tel:+91%s">Customer care: %s</a><a class="mdv-btn" href="contact.html#enquiry">Send Enquiry</a></p></section>'
              '<section class="mdv-blk"><h3>Official portals and professional resources</h3><p>Government departments, statutory platforms and professional tools are now organised in one searchable Resource Centre.</p><p class="mdv-act"><a class="mdv-btn g" href="resource-centre.html">Open Resource Centre</a></p></section>')%(WA,C['phone'],C['phone_disp'])
        pop=('<button type="button" class="mdv-tab" id="mdv-tab" aria-controls="mdv-pop" aria-expanded="false">MADIVA &middot; Contact &amp; Information</button>'
             '<div class="mdv-pop" id="mdv-pop" role="region" aria-label="MADIVA contact, company information and legal disclosures"><div class="mdv-hd"><b>MADIVA</b><span><button type="button" id="mdv-min" aria-label="Minimise panel">&minus;</button><button type="button" id="mdv-max" aria-label="Expand panel">&#9650;</button><button type="button" id="mdv-x" aria-label="Close panel">&times;</button></span></div>'
             '<div class="mdv-body">'+cons+'<div class="ft2 mdv-ft">'+inner+'</div></div></div>')
        repl=pop+contact
    else:
        slim=('<footer class="mdv-slim" aria-label="Site notices"><div class="wrap"><p>&copy; <span id="yr">2026</span> %s &middot; <a href="legal.html">Legal &amp; Regulatory Disclosures</a> &middot; <a href="privacy.html">Privacy</a> &middot; <a href="terms.html">Terms</a> &middot; <a href="disclaimer.html">Disclaimer</a> &middot; <a href="contact.html">Contact Us</a> &middot; <a href="index.html">Home</a></p><p>This website is not an official government website. Professional disclaimer and full company details are available on the <a href="legal.html">Legal page</a> and the <a href="index.html">homepage</a>.</p></div></footer>')%C['name']
        repl=slim+contact
    body=body.replace(ftx,repl,1)
    body=body.replace('</head>','<link rel="stylesheet" href="assets/mdv-ui.css?v=20261302"></head>',1)
    body=body.replace('</body>','<script src="assets/mdv-ui.js?v=20261302" defer></script></body>',1)
    return body
MDV_CSS=""".mdv-cu{position:fixed;right:14px;bottom:14px;z-index:9990;font-family:inherit}.mdv-cu-b{background:#0A1830;color:#E3CB92;border:1.5px solid #B8892B;border-radius:999px;padding:10px 18px;font-weight:700;font-size:15px;cursor:pointer;box-shadow:0 6px 18px rgba(10,24,48,.35)}
.mdv-cu-p{display:none;position:absolute;right:0;bottom:48px;min-width:180px;background:#0A1830;border:1.5px solid #B8892B;border-radius:12px;padding:6px;box-shadow:0 10px 28px rgba(10,24,48,.4)}.mdv-cu.on .mdv-cu-p{display:block}
.mdv-cu-p a{display:block;color:#fff;text-decoration:none;padding:10px 12px;border-radius:8px;font-weight:600}.mdv-cu-p a:hover,.mdv-cu-p a:focus{background:#12284D;color:#E3CB92}
.mdv-slim{background:#0A1830;color:#cfd6e4;border-top:3px solid #B8892B;padding:16px 0 70px;font-size:13px;line-height:1.6}.mdv-slim p{margin:2px 0}.mdv-slim a{color:#E3CB92}
.mdv-tab{position:fixed;left:50%;transform:translateX(-50%);bottom:0;z-index:9985;background:linear-gradient(135deg,#0A1830,#12284D);color:#E3CB92;border:1.5px solid #B8892B;border-radius:12px 12px 0 0;padding:10px 16px;font-weight:700;font-size:14px;cursor:pointer;max-width:calc(100vw - 340px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-shadow:0 6px 18px rgba(10,24,48,.35)}
.mdv-pop{position:fixed;left:0;right:0;bottom:0;z-index:9995;background:#0A1830;color:#e8ecf5;border-top:3px solid #B8892B;box-shadow:0 -10px 40px rgba(0,0,0,.45);max-height:80vh;display:flex;flex-direction:column;transform:translateY(105%);visibility:hidden;transition:transform .35s ease,visibility 0s .35s}
.mdv-pop.open,.mdv-pop.min{visibility:visible;transition:transform .35s ease}.mdv-pop.open{transform:none}.mdv-pop.open.big{max-height:94vh;height:94vh}.mdv-pop.min{transform:translateY(0)}.mdv-pop.min .mdv-body{display:none}
.mdv-hd{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 16px;background:linear-gradient(90deg,#071122,#12284D);border-bottom:1px solid #B8892B;color:#E3CB92;font-family:Georgia,serif}
.mdv-hd button{background:transparent;color:#E3CB92;border:1px solid #B8892B;border-radius:6px;width:34px;height:34px;margin-left:6px;font-size:18px;cursor:pointer}
.mdv-body{overflow-y:auto;overflow-x:hidden;padding:18px 16px 28px;max-width:1200px;margin:0 auto;width:100%;box-sizing:border-box;-webkit-overflow-scrolling:touch}
.mdv-blk{border:1px solid rgba(184,137,43,.55);border-radius:12px;padding:14px 16px;margin-bottom:14px;background:rgba(18,40,77,.5)}.mdv-blk h3{margin:0 0 6px;color:#E3CB92;font-family:Georgia,serif}.mdv-blk p{margin:4px 0}
.mdv-act{display:flex;flex-wrap:wrap;gap:8px}.mdv-btn{display:inline-block;padding:10px 16px;border:1.5px solid #B8892B;border-radius:8px;color:#E3CB92;text-decoration:none;font-weight:700}.mdv-btn.g{background:#B8892B;color:#0A1830}
.mdv-ft{background:transparent!important;padding:0!important}.mdv-ft a{word-break:break-word}.mdv-pop *{max-width:100%}
@media(max-width:700px){.mdv-pop{max-height:88vh}.mdv-tab{left:10px;transform:none;bottom:60px;border-radius:12px;max-width:calc(100vw - 130px);font-size:13px;padding:9px 12px}.mdv-cu{right:10px;bottom:10px}}

.mdv-sec{padding:34px 0}.mdv-intro{display:flex;gap:16px;align-items:center;margin-bottom:22px}.mdv-intro img{border-radius:50%;background:#fff;border:2px solid #B8892B;flex:none}.mdv-intro h2,.mdv-sec h2{font-family:Georgia,serif;color:#0A1830;margin:0 0 6px}
.mdv-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-bottom:22px}.mdv-card{border:1.5px solid #B8892B;border-radius:14px;padding:18px;background:#fff;box-shadow:0 6px 18px rgba(10,24,48,.08)}.mdv-card h3{margin:0;font-family:Georgia,serif;color:#0A1830}.mdv-card .tag{margin:2px 0 10px;color:#8a6a1f;font-weight:600;font-size:13px}.mdv-card ol{padding-left:20px;margin:0 0 12px}.mdv-card li{margin:6px 0}
.mdv-sec .mdv-btn,.mdv-acct .mdv-btn,.mdv-tabs .mdv-btn{color:#0A1830;border-color:#B8892B;background:#fff;cursor:pointer;font-size:15px}.mdv-btn.g{background:#B8892B;color:#0A1830}.mdv-btn.off{background:#eee;color:#666;border-color:#ccc;cursor:not-allowed;font-weight:600}
.mdv-qr{display:flex;gap:24px;align-items:center;flex-wrap:wrap;border:1.5px solid #B8892B;border-radius:14px;padding:20px;background:#FFFDF8}.mdv-qr img{border:3px solid #0A1830;border-radius:10px;max-width:100%;height:auto}.mdv-st{margin:8px 0;font-weight:600;color:#1a6b3a}
.mdv-acct{max-width:640px;margin:0 auto;padding:30px 16px 50px}.mdv-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}.mdv-acct form{border:1.5px solid #B8892B;border-radius:14px;padding:22px;background:#fff;box-shadow:0 6px 18px rgba(10,24,48,.08)}.mdv-acct form[hidden]{display:none}.mdv-acct h2{font-family:Georgia,serif;color:#0A1830;margin:0 0 8px}
.mdv-acct label{display:block;margin:12px 0 0;font-weight:600;color:#0A1830}.mdv-acct input:not([type=checkbox]),.mdv-acct select{display:block;width:100%;box-sizing:border-box;margin-top:5px;padding:11px 12px;border:1.5px solid #9aa6bb;border-radius:8px;font-size:16px;background:#fff;color:#111}.mdv-acct input[type=checkbox]{margin-right:8px}.mdv-acct input:focus,.mdv-acct select:focus{outline:3px solid rgba(184,137,43,.45);border-color:#B8892B}.mdv-acct form>button{margin-top:16px}#msg{margin:8px 0;font-weight:600}
.mdv-home-access{padding:64px 0 34px}.mdv-home-access .mdv-cards{margin:0;align-items:stretch}.mdv-home-access .mdv-ha{display:flex;flex-direction:column;box-sizing:border-box}.mdv-home-access .mdv-ha .mdv-act{margin-top:auto;display:flex;flex-wrap:wrap;gap:10px}@media(max-width:640px){.mdv-home-access{padding:40px 0 24px}}.mdv-ha{background:linear-gradient(135deg,#0A1830,#12284D);color:#fff;border-color:#B8892B}.mdv-ha h3{color:#E3CB92}.mdv-ha p{margin:6px 0 12px}.mdv-ha .mdv-btn{color:#E3CB92;background:transparent}.mdv-ha .mdv-btn.g{background:#B8892B;color:#0A1830}
@media print{.mdv-cu,.mdv-tab,.mdv-pop{display:none}}"""
MDV_JS=r"""(function(){if(/type=recovery/.test(location.hash)&&!/account\.html/.test(location.pathname)){location.replace("account.html"+location.hash);return}var d=document,p=d.getElementById('mdv-pop'),t=d.getElementById('mdv-tab'),cu=d.getElementById('mdv-cu'),cb=d.getElementById('mdv-cu-b');
if(cu&&cb){cb.addEventListener('click',function(e){e.stopPropagation();var o=cu.classList.toggle('on');cb.setAttribute('aria-expanded',o)});d.addEventListener('click',function(e){if(!cu.contains(e.target)){cu.classList.remove('on');cb.setAttribute('aria-expanded',false)}});d.addEventListener('keydown',function(e){if(e.key==='Escape'){cu.classList.remove('on');cb.setAttribute('aria-expanded',false)}})}
if(!p||!t)return;function st(s){p.classList.remove('open','min');if(s==='open'||s==='big')p.classList.add('open');if(s==='min')p.classList.add('min');p.classList.toggle('big',s==='big');t.style.display=(s==='closed')?'':'none';t.setAttribute('aria-expanded',s!=='closed');if(s==='open'||s==='big'){var b=p.querySelector('.mdv-body');if(b)b.scrollTop=0}}
t.onclick=function(){st('open')};d.getElementById('mdv-x').onclick=function(){st('closed');t.focus()};d.getElementById('mdv-min').onclick=function(){st(p.classList.contains('min')?'open':'min')};d.getElementById('mdv-max').onclick=function(){st(p.classList.contains('big')?'open':'big')};
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&(p.classList.contains('open')||p.classList.contains('min'))){st('closed');t.focus()}});st('closed')})();"""
GA_TAG='<head><script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TS4P9LVB"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());</script>'
def write(fn,body):
    body=_restructure(fn,body)
    if fn not in ('about.html','legal.html'):  # brand standard: full name only on About and Legal; short name MADIVA elsewhere
        body=body.replace('<small>MADIVA ARTHNITI ADVISORS LLP</small>','<small>MADIVA</small>')
    body=re.sub(r'https://images\.unsplash\.com/[^"\'\s)<]*',_hd,body)
    if 'noindex' not in body and fn not in ('404.html','offline.html') and not fn.startswith('google') and 'googletagmanager.com/gtm.js' not in body:
        body=body.replace('<head>',GA_TAG,1)
    ALLPAGES.append(fn); open(os.path.join(OUT,fn),'w',encoding='utf-8').write(body)
def canon(fn): return '<link rel="canonical" href="%s/%s">'%(SITE_URL,fn if fn!='index.html' else '') if SITE_URL else ''
TITLE_FIX={'calc-emi.html':'EMI Calculator with Interest and Repayment Schedule | MADIVA','credits.html':'Photo Credits and Image Attribution | MADIVA','disclaimer.html':'Website Disclaimer: General Information, Not Advice | MADIVA','legal-library.html':'Legal Library: Official Tax, GST and Company Law Sources | MADIVA','privacy.html':'Privacy Policy: How We Collect and Protect Your Data | MADIVA','profile.html':'Company Profile: MADIVA Tax, GST and Compliance Advisory','terms.html':'Terms of Use: Website, Tools and Information | MADIVA','tallyprime-launcher.html':'TallyPrime Launcher: Open Your Licensed TallyPrime | MADIVA','404.html':'Page Not Found | MADIVA Tax, GST and Compliance Advisory'}
def head(fn,title,desc,extra='',ogimg='assets/og-image.jpg'):
    title=TITLE_FIX.get(fn,title)
    title=title.replace('MADIVA ARTHNITI ADVISORS LLP','MADIVA ARTHNITI ADVISORS™') if fn not in('contact.html','profile.html') else title
    if fn not in ('index.html','about.html','legal.html','contact.html','profile.html'):  # brand standard: short brand MADIVA in public page titles
        title=re.sub(r'(\s\|\s)MADIVA ARTHNITI ADVISORS(?:™|&trade;)?(?: LLP)?(?=$|,)',r'\1MADIVA',title)
        title=re.sub(r'(\s\|\s[^|]*?\s\|\s)MADIVA ARTHNITI ADVISORS(?:™|&trade;)?(?: LLP)?(?=$|,)',r'\1MADIVA',title)
    og='<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:image" content="%s/%s"><meta name="twitter:card" content="summary_large_image">'%(e(title),e(desc),SITE_URL,ogimg) if SITE_URL else ''
    ld=json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","@id":SITE_URL+"/#organization","description":TAGLINE,"logo":SITE_URL+"/assets/logo.png","name":"MADIVA ARTHNITI ADVISORS","alternateName":[C['name'],"MADIVA ARTHNITI","MADIVA"],"legalName":C['name'],"url":SITE_URL+"/","image":SITE_URL+"/assets/og-image.jpg","telephone":'+91'+C['phone'],"email":C['email'],
      "address":{"@type":"PostalAddress","streetAddress":C['addr1'],"addressLocality":C['city'],"postalCode":C['pin'],"addressRegion":C['state'],"addressCountry":"IN"},"areaServed":"Kolkata, West Bengal, India","hasMap":MAP,"sameAs":["https://share.google/9DDwvxOHp6lpATKd6","https://www.linkedin.com/company/145581775/","https://www.facebook.com/profile.php?id=61597587336312","https://www.instagram.com/madiva00/"]}) if fn=='index.html' else ''
    ws='<script type="application/ld+json">%s</script>'%json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"MADIVA ARTHNITI ADVISORS","alternateName":["MADIVA ARTHNITI ADVISORS LLP","MADIVA ARTHNITI"],"url":SITE_URL+"/"}) if fn=='index.html' and SITE_URL else ''
    og+='<meta property="og:site_name" content="MADIVA ARTHNITI ADVISORS">' if SITE_URL else ''
    # SEO: keep meta descriptions within ~160 chars (cut at a word boundary, no wording change otherwise)
    if len(desc)>160:
        cut=desc[:158].rsplit(' ',1)[0].rstrip(' ,;:-')
        desc=cut+('.' if not cut.endswith('.') else '')
    # SEO: pages with no structured data of their own get a WebPage + BreadcrumbList block (facts only, no ratings/reviews)
    if SITE_URL and fn!='index.html' and 'ld+json' not in extra:
        _t=ptype='ContactPage' if fn=='contact.html' else ('AboutPage' if fn in('about.html','profile.html') else 'WebPage')
        _u=SITE_URL+'/'+fn
        _ld={"@context":"https://schema.org","@graph":[
          {"@type":_t,"@id":_u+"#webpage","url":_u,"name":re.sub(r'<[^>]+>','',title),"description":desc,"inLanguage":"en-IN",
           "isPartOf":{"@type":"WebSite","name":"MADIVA ARTHNITI ADVISORS","url":SITE_URL+"/"},
           "publisher":{"@type":"ProfessionalService","@id":SITE_URL+"/#organization","name":"MADIVA ARTHNITI ADVISORS","url":SITE_URL+"/","logo":SITE_URL+"/assets/logo.png","sameAs":["https://share.google/9DDwvxOHp6lpATKd6","https://www.linkedin.com/company/145581775/","https://www.facebook.com/profile.php?id=61597587336312","https://www.instagram.com/madiva00/"]}},
          {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE_URL+"/"},
           {"@type":"ListItem","position":2,"name":re.sub(r'<[^>]+>','',title).split(' | ')[0],"item":_u}]}]}
        extra+='<script type="application/ld+json">%s</script>'%json.dumps(_ld)
    extra=ws+extra
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s">%s%s<meta name="theme-color" content="#0E1F3D">'
     '<script src="assets/maintenance.js"></script><link rel="icon" href="https://madiva.in/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="https://madiva.in/assets/favicon.png"><link rel="icon" type="image/png" sizes="48x48" href="https://madiva.in/assets/favicon-48.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png"><link rel="manifest" href="manifest.webmanifest"><meta name="application-name" content="MADIVA"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="MADIVA"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><link rel="preconnect" href="https://images.unsplash.com" crossorigin><link rel="stylesheet" href="assets/style.css"><link rel="stylesheet" href="assets/msme-cards.css?v=20261236"><link rel="stylesheet" href="assets/notify.css?v=20261233"><link rel="stylesheet" href="assets/alerts.css?v=20261234"><link rel="stylesheet" href="assets/resource-centre.css?v=20261223"><link rel="stylesheet" href="assets/header.css?v=20261238"><link rel="stylesheet" href="assets/showcase.css?v=20261226"><link rel="stylesheet" href="assets/pwa.css?v=20261224">%s%s</head><body>')%(e(title),e(desc),canon(fn),og,'<script type="application/ld+json">%s</script>'%ld if ld else '',extra)
import resources_data as _RD
def links(items,cls=''): return ''.join('<a href="%s">%s</a>'%(a,b) for a,b in items)
def mega():
    svc=''.join('<a href="%s"><b>%s</b><small>%s</small></a>'%(f,l,s) for f,l,k,s in SERVICE_AZ)
    ind=''.join('<a href="industries.html#%s"><b>%s</b></a>'%(s,n) for s,n,k in INDUSTRY_LIST)
    ins=''.join('<a href="insights.html?cat=%s"><b>%s</b></a>'%(c.replace(' ','+'),c) for c in INSIGHT_CATS)
    feat=lambda k,t,txt,href: '<a class="feat" href="%s">%s<span><b>%s</b>%s</span></a>'%(href,img(k,420,260,''),t,txt)
    know='<div class="mp one">%s%s</div>'%(links(ABOUT_MENU),links([('industries.html','Industries'),('insights.html','Insights'),('resources.html','Resources')]))
    return [
     ('about.html','About Us','%s%s'%(know,feat('about','Who we are','<small>Partner-led tax, finance and compliance practice in Kolkata.</small>','about.html'))),
     ('services.html','Our Services','<div class="mp two">%s</div>%s'%(svc,feat('services','All services','<small>See every service and how we work.</small>','services.html'))),
     ('ranchi-regional-office.html','Branch',None),('master-compliance-calendar.html','Compliance Calendar',None),
     ('news.html','Tax Updates &amp; Notifications','<div class="mp one">%s</div>%s'%(''.join('<a href="news.html"><b>%s</b></a>'%t for t in ['Latest updates','GST updates','Income Tax updates','MCA / ROC updates','Labour law updates','Daily digest','Archive']),feat('insights','News and regulatory updates','<small>Daily official and market updates, with source links.</small>','news.html'))),
     ('resource-centre.html','Resource Centre','<div class="mp one rc-m1">%s</div>%s'%(''.join('<a href="resource-centre.html#dept-%s"><b>%s</b></a>'%(d[0],d[2]) for d in _RD.DEPTS),feat('insights','Resource &amp; Government Portal Centre','<small>Official portals, statutory platforms, professional tools and institutions in one directory.</small>','resource-centre.html'))),
     ('contact.html','Contact Us','<div class="mp one">%s</div>%s'%(links(CONTACT_MENU),feat('contact','Talk to us','<small>%s</small>'%C['phone_disp'],'contact.html'))),
    ]
def header(cur):
    items='' if cur=='index.html' else '<li><a href="index.html"%s>Home</a></li>'%''
    for href,label,panel in ([] if cur=='index.html' else mega()):
        if label=='Contact Us': items+='<li><a href="apps.html"%s>MADIVA App</a></li>'%(' aria-current="page"' if cur=='apps.html' else '')
        if panel is None:
            items+='<li><a href="%s"%s>%s</a></li>'%(href,' aria-current="page"' if (cur==href or (href=='client-portal.html' and cur in ('client-signup.html','client-login.html','client-dashboard.html'))) else '',label); continue
        on=cur==href or (label=='Our Services' and cur in [s[0] for s in SERVICE_LIST]+['llp-company-incorporation.html']) or (label=='About Us' and (cur.startswith('insight-') or cur.startswith('industry-')))
        items+='<li class="has-mega"><a href="%s"%s>%s</a><button class="tg" aria-label="Open %s menu" aria-expanded="false">%s</button><div class="mega"><div class="wrap mega-in">%s</div></div></li>'%(href,' aria-current="page"' if on else '',label,label,raw(ARR,14),panel)
    CALL='<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
    top=('<a class="skip" href="#main">Skip to content</a><div class="mdv-cs" style="background:#0B1F3A;color:#fff;text-align:center;font-size:13px;line-height:1;padding:9px 12px;letter-spacing:.2px"><a href="mailto:info@madiva.in" style="color:#fff;text-decoration:none">info@madiva.in</a><span style="color:#C9A227;margin:0 10px" aria-hidden="true">|</span><a href="tel:+919051234504" style="color:#fff;text-decoration:none">+91 90512 34504</a></div><div class="topbar"><div class="wrap tb-in"><span class="tb-l">Trust <i>|</i> Precision <i>|</i> Excellence</span>'
     '<span class="tb-r" id="hdutil"><label class="lg"><span class="sr">Language</span><select id="hdlang" aria-label="Language"><option value="en">English</option></select></label>'
     '<span class="fs" role="group" aria-label="Text size"><button type="button" data-fs="-1" aria-label="Decrease text size">A&minus;</button><button type="button" data-fs="0" aria-label="Reset text size">A</button><button type="button" data-fs="1" aria-label="Increase text size">A+</button></span>'
     '<button type="button" class="hc-b" id="hdhc" aria-pressed="false" aria-label="High contrast mode">&#9680; Contrast</button>'
     '<a class="tb-c" href="tel:+919051234504">Call Us</a><a class="tb-c" href="'+WA+'" target="_blank" rel="noopener">WhatsApp</a><a href="apps.html" class="tb-c" style="font-weight:700;color:#F1DEA6">Install MADIVA App</a><a href="account.html" class="tb-c">Account: Login / Register</a><a href="admin/login.html" rel="nofollow" class="stf">Staff &amp; Admin Login</a></span></div></div>')
    qa=('<div class="qa"><a class="qa-i" href="tel:+91%s" aria-label="Call us on +91 90512 34504" title="Call us">%s</a><a class="qa-i qa-wa" href="%s" target="_blank" rel="noopener" aria-label="WhatsApp enquiry" title="WhatsApp enquiry">%s</a>'
     '</div>')%('%s',CALL,'%s','%s')
    drawer=('<li class="qa-m"><a href="apps.html">MADIVA App</a><a href="account.html">Account: Login / Register</a><a href="tel:+91%s">Call Us</a><a href="%s" target="_blank" rel="noopener">WhatsApp Enquiry</a></li>')
    return (top+'<header class="hd"><div class="wrap hd-in"><a class="brand" href="index.html" aria-label="MADIVA - Home"><img src="assets/logo.png" alt="MADIVA logo" width="54" height="54"><span><b>MADIVA<sup style="font-size:.45em;font-weight:600;margin-left:2px;vertical-align:super">&trade;</sup></b><small>Strategic Financial Advisory</small></span></a>'+(('<span class="mdv-365h" role="status" aria-label="Live 365 days 24 by 7">LIVE &middot; 365 &middot; 24/7</span><style>@keyframes mdvc365{0%{background:#c0392b}25%{background:#e67e22}50%{background:#1e8449}75%{background:#2471a3}100%{background:#c0392b}}@keyframes mdvb365{0%,100%{opacity:1}50%{opacity:.35}}.mdv-365h{display:inline-block;margin-left:12px;padding:5px 12px;border-radius:999px;color:#fff;font-weight:700;font-size:12px;letter-spacing:.5px;white-space:nowrap;animation:mdvc365 4s linear infinite,mdvb365 1.2s ease-in-out infinite}@media(max-width:600px){.mdv-365h{margin-left:6px;padding:4px 8px;font-size:10px}}@media(prefers-reduced-motion:reduce){.mdv-365h{animation:mdvc365 8s linear infinite}}</style>') if cur=='index.html' else '')+
     '<nav id="nav" aria-label="Main"><ul>'+items+drawer%('9051234504',WA)+'</ul></nav>'+qa%('9051234504',WA,raw(WAI,16))+
     '<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button></div></header>')
# Official social profiles. Leave a value empty until the real URL is confirmed by the firm; empty ones are not shown.
SOCIAL=[('Facebook','https://www.facebook.com/profile.php?id=61597587336312'),('Instagram','https://www.instagram.com/madiva00/'),('LinkedIn','https://www.linkedin.com/company/145581775/'),('YouTube',''),('X',''),('Google Business','')]
_F='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false" fill="currentColor"><path d="%s"/></svg>'
_S='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
ICON={
'Facebook':_F%'M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z',
'Instagram':_S%'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>',
'LinkedIn':_F%'M6.9 8.9H3.7V20h3.2V8.9zM5.3 4a1.9 1.9 0 1 0 0 3.8 1.9 1.9 0 0 0 0-3.8zM20.3 13.5c0-3-1.6-4.8-4.2-4.8-1.3 0-2.3.7-2.7 1.4V8.9h-3.1V20h3.2v-5.9c0-1.6.8-2.6 2-2.6s1.8.9 1.8 2.6V20h3.2z',
'YouTube':_F%'M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.200 0-7.800.4A2.500 2.500 0 0 0 2.400 7.200C2 8.800 2 12 2 12s0 3.200.4 4.800a2.500 2.500 0 0 0 1.800 1.800C5.800 19 12 19 12 19s6.200 0 7.800-.4a2.500 2.500 0 0 0 1.800-1.800C22 15.200 22 12 22 12s0-3.200-.4-4.800zM10 15V9l5.200 3z',
'X':_F%'M17.800 3h3.100l-6.800 7.700L22 21h-6.200l-4.900-6.300L5.300 21H2.200l7.300-8.300L2 3h6.400l4.400 5.800zm-1.100 16.200h1.700L7.400 4.700H5.600z',
'Google Business':_F%'M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.500a2.500 2.500 0 1 1 0-5 2.500 2.500 0 0 1 0 5z',
'WhatsApp':_F%'M12 2a10 10 0 0 0-8.600 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm5.200 14.100c-.2.600-1.200 1.200-1.700 1.200-.4.100-1 .1-1.600-.1-2.700-.9-4.500-3.600-4.600-3.800-.1-.2-1.100-1.500-1.100-2.800s.7-2 .9-2.300c.2-.3.500-.3.700-.3h.5c.2 0 .4 0 .6.500l.8 1.900c.1.200.1.300 0 .5l-.4.600c-.1.100-.3.300-.1.600.7 1.100 1.500 1.800 2.600 2.300.3.100.4.100.6-.1l.7-.9c.2-.2.300-.2.500-.1l1.800.9c.2.100.4.200.4.300.1.100.1.600-.1 1.100z',
'Email':_S%'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}
def _ic(n,u,ext=True):
    return '<a class="ft-ic" href="%s" aria-label="%s"%s>%s</a>'%(u,n,' target="_blank" rel="noopener noreferrer"' if ext else '',ICON[n])
def soc():
    # The footer already has WhatsApp/Call/Email/Map icons; this row shows ONLY social profiles that have a real https URL set above.
    out=''.join(_ic(n,u) for n,u in SOCIAL if u.startswith('https://'))
    return out
def footer():
    EX='<svg class="ex" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
    lis=lambda xs:''.join('<li>%s</li>'%x for x in xs)
    A=lambda h,l:'<a href="%s">%s</a>'%(h,l)
    X=lambda h,l:'<a href="%s" target="_blank" rel="noopener noreferrer">%s %s</a>'%(h,l,EX)
    sv=lis([A(f,l) for f,l,k,s in SERVICE_LIST[:8]]+[A('services.html','All services')])
    hp=lis([A('contact.html','Client Engagement'),A('contact.html#enquiry','Professional Enquiries'),A('master-compliance-calendar.html','Statutory Compliance Calendar'),A('news.html#cc-updates','Daily Compliance Intelligence'),A('news.html','Regulatory Intelligence &amp; Updates'),A('insights.html','Taxation and Corporate Law Insights'),A('state-tax-guide.html','State-wise Taxation Reference'),A('tools.html','Professional Tools &amp; Technical Resources')])
    rs=lis([X('https://www.gst.gov.in/','GST Portal'),X('https://www.incometax.gov.in/','Income Tax e-Filing'),X('https://www.mca.gov.in/','Ministry of Corporate Affairs'),X('https://www.tdscpc.gov.in/','TRACES (TDS)'),X('https://udyamregistration.gov.in/','Udyam Registration'),X('https://www.nsws.gov.in/','National Single Window System'),X('https://www.dgft.gov.in/','DGFT'),X('https://www.icegate.gov.in/','ICEGATE'),X('https://gem.gov.in/','Government e-Marketplace (GeM)')])
    ab=lis([A('about.html','Corporate Overview'),A('profile.html','Firm Profile'),A('ranchi-regional-office.html','Ranchi Regional Office'),A('industries.html','Industry Expertise'),A('resource-centre.html','Resource Centre'),A('resources.html','Knowledge Resources'),A('legal.html','Legal &amp; Regulatory Disclosures'),A('terms.html','Terms of Use'),A('privacy.html','Privacy &amp; Data Protection'),A('disclaimer.html','Disclaimer'),A('information-security.html','Information Security'),A('admin/login.html','Staff &amp; Admin Login'),A('legal-library.html','Legal Library'),A('statutory-payments.html','Statutory Payments'),A('legal.html#accessibility','Accessibility Statement'),A('legal.html#brand','Brand &amp; Intellectual Property'),A('credits.html','Image and Content Credits'),A('apps.html','Install the MADIVA App')])
    ic=lambda href,lab,svg,ext='': '<a class="ft-ic" href="%s" aria-label="%s"%s>%s</a>'%(href,lab,' target="_blank" rel="noopener"' if ext else '',raw(svg,20))
    ct=('<li><a href="tel:+91%s">Customer care: %s</a></li><li><a href="mailto:%s">%s</a></li><li class="ft2-addr">%s</li>'%(C['phone'],C['phone_disp'],C['email'],C['email'],e(C['addr'])))
    return ('<footer class="ft2" aria-label="Site footer"><div class="wrap"><div class="ft2-brand"><div class="ft2-id"><img class="ft2-logo" src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS&trade; logo" width="56" height="56"><div><p class="ft2-nm">MADIVA ARTHNITI ADVISORS&trade; LLP</p><p class="ft2-tg">Intelligence in Finance. Excellence in Business.</p></div></div>'
     '<div class="ft2-ct"><h4>Engage With Us</h4><ul>'+ct+'</ul><div class="ft2-soc">%s%s%s%s%s</div></div></div>'
     '<div class="ft2-cols"><nav aria-label="Professional advisory and solutions"><h4>Professional Advisory &amp; Solutions</h4><ul>'+sv+'</ul></nav>'
     '<nav aria-label="Knowledge and advisory centre"><h4>Knowledge &amp; Advisory Centre</h4><ul>'+hp+'</ul></nav>'
     '<nav aria-label="Official regulatory and government portals"><h4>Official Regulatory &amp; Government Portals</h4><ul>'+rs+'</ul></nav>'
     '<nav aria-label="Corporate information and governance"><h4>Corporate Information &amp; Governance</h4><ul>'+ab+'</ul></nav></div>'
     '<div class="ft2-txt"><p>&copy; <span id="yr">2026</span> %s. All rights reserved.</p>'
     '<p>Legal entity: %s, a Limited Liability Partnership. LLPIN: %s. Registered office: %s.</p>'
     '<p>%s</p>'
     '<p>MADIVA ARTHNITI ADVISORS&trade; is the brand name of the firm. The &trade; symbol shows that the firm claims the mark; it does not mean the mark is registered. This website is not an official government website and is not endorsed by any government authority. Related government sites open in a new tab and are owned by the respective authorities.</p></div></div></footer>'
     '<a class="wa-float" href="%s" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">%s</a>'
     '<div class="dock"><a href="tel:+91%s">%s<span>Call</span></a><a href="%s" target="_blank" rel="noopener">%s<span>WhatsApp</span></a><a href="mailto:%s">%s<span>Email</span></a></div>'
     '<script src="assets/config.js"></script><script src="assets/site.js"></script><script src="assets/protect.js?v=20261215" defer></script><script src="assets/notify.js?v=20261235" defer></script><script src="assets/alerts.js?v=20261234" defer></script><script src="assets/header.js?v=20261222" defer></script><script src="assets/showcase.js?v=20261226" defer></script><script src="assets/i18n.js?v=20261223" defer></script><script src="assets/pwa.js?v=20261224" defer></script></body></html>')%(ic(WA,'WhatsApp',WAI,1),ic('tel:+91'+C['phone'],'Call',PHI),ic('mailto:'+C['email'],'Email',MLI),ic(MAP,'Map',PIN,1),soc(),C['name'],C['name'],C['llpin'],e(C['addr']),e(DISCLAIMER),WA,raw(WAI,28),C['phone'],raw(PHI),WA,raw(WAI),C['email'],raw(MLI))
_footer_orig=footer
def footer():
    return '<div class="cx-strip" style="background:#F6F2E8;border-top:1px solid #E3CB92;padding:14px 16px;text-align:center;font-size:14px;color:#0A1830">Client Experience: <a href="client-experience.html#contact" style="color:#7a5a12;font-weight:700;margin:0 8px">Contact Us</a><a href="client-experience.html#feedback" style="color:#7a5a12;font-weight:700;margin:0 8px">Share Feedback</a><a href="client-voices.html" style="color:#7a5a12;font-weight:700;margin:0 8px">Client Voices</a></div>'+_footer_orig()
def hero(h1,intro,crumb=None,key='about'):
    return ('<section class="phero" style="background:linear-gradient(135deg,#071122,#0E1F3D 60%%,#12284D);box-shadow:inset 0 -3px 0 #B8892B"><div class="wrap">%s<h1>%s</h1><p class="lead">%s</p></div></section>')%('<p class="crumb"><a href="index.html">Home</a> / %s</p>'%crumb if crumb else '',h1,intro)
def cta(title='Talk to us about your requirement',txt='Share your question on WhatsApp or call us. We reply during office hours.'):
    return ('<section class="cta" style="--bg:url(%s)"><div class="wrap cta-in"><div><h2>%s</h2><p>%s</p></div><div class="cta-b"><a class="btn gold" href="%s" target="_blank" rel="noopener">%s WhatsApp</a><a class="btn ghost" href="tel:+91%s">%s %s</a><a class="btn ghost" href="contact.html#enquiry">Send enquiry</a></div></div></section>')%(bgurl('cta',1400),title,txt,WA,raw(WAI,18),C['phone'],raw(PHI,18),C['phone_disp'])
MSME_CARDS={'msme-udyam-registration.html':('MSME REGISTRATION & COMPLIANCE','Udyam registration, statutory compliance, Section 43B(h) checks and delayed-payment advisory.'),
 'msme-government-schemes.html':('GOVERNMENT SCHEMES & BUSINESS ADVISORY','Guidance on PMEGP, CGTMSE, GeM, NSIC, TReDS, Udyam Assist and export schemes.'),
 'lei-registration.html':('LEI REGISTRATION & RENEWAL','Issue, renewal and records for the 20-character Legal Entity Identifier that banks and regulators ask for.'),
 'msme-zed-certification.html':('ZED CERTIFICATION & QUALITY EXCELLENCE','Professional guidance on Zero Defect Zero Effect certification and MSME quality improvement.')}
MSME_HERO={
 'msme-udyam-registration.html':('MSME Registration & Compliance','Udyam Registration &bull; Statutory Compliance &bull; Section 43B(h) &bull; Delayed Payment','MSME Professional Services',
   [('Who is eligible','Udyam Registration','user','Eligibility, documents and registration'),('Section 43B(h): payment to micro and small suppliers','Section 43B(h) Checks','ret','Payment-period review for MSME suppliers'),
    ('Delayed payment and MSME Samadhaan','Delayed-Payment Advisory','scale','Samadhaan claims and payables review'),('Registration, consultancy and ongoing compliance','Statutory Compliance','doc','Ongoing updates and records')],
   [('Udyam Registration portal','https://udyamregistration.gov.in/'),('MSME Samadhaan','https://samadhaan.msme.gov.in/')]),
 'msme-government-schemes.html':('Government Schemes & Business Advisory','PMEGP &bull; CGTMSE &bull; GeM &bull; NSIC &bull; TReDS &bull; Export Schemes','MSME Professional Services',
   [('Schemes we advise on','Scheme Advisory','book','PMEGP, CGTMSE, GeM, NSIC and more'),('Who is eligible','Eligibility Assessment','user','Which schemes fit your business'),
    ('Documents usually needed','Application Support','doc','Documents and applications'),('Registration, consultancy and ongoing compliance','Records and Follow-up','track','Records the scheme will ask for')],
   [('Ministry of MSME','https://msme.gov.in/'),('GeM','https://gem.gov.in/'),('NSIC','https://www.nsic.co.in/')]),
 'msme-zed-certification.html':('ZED Certification & Quality Excellence','Zero Defect Zero Effect &bull; Quality &bull; Energy &bull; Environment','MSME Professional Services',
   [('What it is','ZED Scheme Overview','book','What the certification rates'),('Who is eligible','Eligibility','user','Manufacturing MSME requirements'),
    ('Certification cost and support, as stated on the scheme page','Cost and Support','ret','As stated on the scheme page'),('Step-by-step procedure','Assessment and Application','doc','Preparation and application steps')],
   [('ZED portal','https://zed.msme.gov.in/'),('ZED scheme guidelines (DC-MSME)','https://dcmsme.gov.in/CLCS_TUS_Scheme/ZED_Scheme/Scheme_Guidelines.aspx')]),
 'lei-registration.html':('LEI Registration & Renewal','Issue &bull; Renewal &bull; Records &bull; Legal Entity Identifier','Corporate Professional Services',
   [('What it is','LEI Overview','book','The 20-character identifier'),('Registration and renewal: how it works','Issue and Renewal','track','How registration and renewal work'),
    ('Documents usually asked for, by entity type','Documents Required','doc','By type of entity'),('When is an LEI required?','When LEI Is Required','scale','Cases where banks and regulators ask')],
   [('RBI FAQ on LEI','https://rbi.org.in/Scripts/FAQView.aspx?Id=140'),('RBI Master Direction on Unique Identifiers in Financial Markets','https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13343')]),
}
def msme_hero(fn,body):
    import gst_center as _G
    h1,tags,pill,tl,src=MSME_HERO[fn]
    tiles=''
    for i,(h2,t,ic,sub) in enumerate(tl):
        old='<h2>%s</h2>'%h2
        assert body.count(old)>=1,(fn,h2)
        body=body.replace(old,'<h2 id="mh-%d">%s</h2>'%(i,h2),1)
        tiles+='<a href="#mh-%d"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>'%(i,_G.IC[ic],e(t),e(sub))
    links=' &middot; '.join('<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'%(u,e(n)) for n,u in src)
    card=('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>%s</p><span class="cg-pill">%s</span></div><div class="cg-tiles">%s</div>'
          '<div class="cg-ft"><b>Official Government Resources</b><br>Verified links to the official portals used for this service.<br>Official source: %s</div></div>')%(e(h1),tags,e(pill),tiles,links)
    m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>.*?</h1>(<p class="lead">.*?</p>)</div></section>',body,re.S)
    assert m,fn
    crumb=m.group(2)
    new='<section class="phero"%s><div class="wrap cg-hero2"><div>%s<h1>%s</h1>%s</div><div>%s</div></div></section>'%(m.group(1),crumb,e(h1),m.group(3),card)
    return body[:m.start()]+new+body[m.end():]
STD_SUB={'What it is':('Overview','book','What the service covers'),'Who is eligible':('Eligibility','user','Who can apply and when'),'Benefits':('Benefits','ret','What you gain'),
 'Registration, consultancy and ongoing compliance':('How We Help','track','Support and ongoing compliance'),'Documents usually needed':('Documents Needed','doc','Checklist before you start'),
 'Step-by-step procedure':('Procedure','scale','Process from start to finish'),
 'What we handle':('What We Handle','book','Scope of the service'),'Business challenges we address':('Challenges We Address','scale','Common problems we resolve'),'Our service approach':('Our Approach','track','How we work'),'Documents usually needed ':('','','')}
def auto_hero(fn,body):
    import gst_center as _G
    m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>(.*?)</h1>(<p class="lead">.*?</p>)</div></section>',body,re.S)
    if not m or 'cg-card' in body: return body
    h1=m.group(3)
    hs=re.findall(r'<h2>([^<]+)</h2>',body)
    pick=[h for h in hs if h in STD_SUB][:4]
    if len(pick)<4: return body
    tiles='';labels=[]
    for i,h2 in enumerate(pick):
        lab,ic,sub=STD_SUB[h2];labels.append(lab)
        body=body.replace('<h2>%s</h2>'%h2,'<h2 id="mh-%d">%s</h2>'%(i,h2),1)
        tiles+='<a href="#mh-%d"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>'%(i,_G.IC[ic],lab,sub)
    j=body.find('<h2>Official sources</h2>')
    src=re.findall(r'<a href="(https?://[^"]+)"[^>]*>([^<]*)',body[j:j+2500])[:3] if j>-1 else []
    ft='<div class="cg-ft"><b>Official Government Resources</b><br>Verified links to the official portals used for this service.' if src else '<div class="cg-ft"><b>Talk to MADIVA</b><br>Office hours Monday to Saturday, 9:00 AM to 6:00 PM. Call 9051234504 or write to info@madiva.in.'
    if src: ft+='<br>Official source: '+' &middot; '.join('<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'%(u,n) for u,n in src)
    ft+='</div>'
    card=('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>%s</p><span class="cg-pill">Professional Services</span></div><div class="cg-tiles">%s</div>%s</div>')%(h1,' &bull; '.join(labels),tiles,ft)
    m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>(.*?)</h1>(<p class="lead">.*?</p>)</div></section>',body,re.S)
    new='<section class="phero"%s><div class="wrap cg-hero2"><div>%s<h1>%s</h1>%s</div><div>%s</div></div></section>'%(m.group(1),m.group(2),h1,m.group(4),card)
    return body[:m.start()]+new+body[m.end():]
def rc_hero(h):
    import gst_center as _G
    T=[('taxation','Taxation & Revenue','scale','GST, Income Tax, TDS portals'),('corporate','Corporate Affairs','book','MCA and regulatory gateways'),('social-security','Labour & Social Security','user','EPFO, ESIC and labour resources'),('banking','Banking & Finance','track','Banks and financial institutions')]
    tiles=''.join('<a href="#dept-%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>'%(k,_G.IC[ic],t.replace('&','&amp;'),sub) for k,t,ic,sub in T)
    ft='<div class="cg-ft"><b>Official Government Resources</b><br>Links open the official websites in a new tab.<br>Official source: <a href="https://services.gst.gov.in/services/login" target="_blank" rel="noopener noreferrer">GST Portal</a> &middot; <a href="https://www.incometax.gov.in/iec/foportal/" target="_blank" rel="noopener noreferrer">Income Tax e-Filing</a> &middot; <a href="https://www.mca.gov.in/content/mca/global/en/home.html" target="_blank" rel="noopener noreferrer">MCA</a></div>'
    card='<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>Resource &amp; Government Portal Centre</h3><p>Taxation &bull; Corporate Affairs &bull; Labour &bull; Banking</p><span class="cg-pill">Official Resources</span></div><div class="cg-tiles">%s</div>%s</div>'%(tiles,ft)
    m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>(.*?)</h1>(<p class="lead">.*?</p>)</div></section>',h,re.S)
    assert m
    return h[:m.start()]+'<section class="phero"%s><div class="wrap cg-hero2"><div>%s<h1>%s</h1>%s</div><div>%s</div></div></section>'%(m.group(1),m.group(2),m.group(3),m.group(4),card)+h[m.end():]
def pcard(href,key,title,txt,tag=None):
    if href in MSME_CARDS:
        _t,_d=MSME_CARDS[href]
        return '<a class="pc pc-ms" href="%s" aria-label="%s: Explore Services"><div class="pc-i">%s</div><div class="pc-b"><h3>%s</h3><p>%s</p><span class="more">Explore Services %s</span></div></a>'%(href,_t.replace('&','&amp;'),img(key,640,400,title),_t.replace('&','&amp;'),_d,raw(ARR,16))
    return '<a class="pc" href="%s"><div class="pc-i">%s</div><div class="pc-b">%s<h3>%s</h3><p>%s</p><span class="more">Learn more %s</span></div></a>'%(href,img(key,640,420,title),'<span class="tagc">%s</span>'%tag if tag else '',title,txt,raw(ARR,16))
page=lambda fn,t,d,cur,body,extra='': write(fn,head(fn,t,d,extra)+header(cur)+body+footer())

# ---------------- HOME ----------------
t='MADIVA ARTHNITI ADVISORS LLP | Tax, GST and Compliance Advisory, Kolkata'
d='Tax, GST, TDS, accounting, audit support and ROC/MCA compliance advisory from Kolkata. MADIVA ARTHNITI ADVISORS LLP.'
svc_cards=''.join(pcard(f,k,l,s) for f,l,k,s in SERVICE_LIST[:8])
ind_cards=''.join('<a class="ic-card" href="industries.html#%s" style="--bg:url(%s)"><span>%s</span></a>'%(s,U%(PH[k],520),n) for s,n,k in INDUSTRY_LIST)
ins_cards=''.join('<a class="pc" href="insight-%s.html"><div class="pc-i">%s</div><div class="pc-b"><span class="tagc">%s</span><h3>%s</h3><p>%s</p><span class="more">Read more %s</span></div></a>'%(a[0],img(a[3],640,420,a[2]),a[1],a[2],a[5],raw(ARR,16)) for a in ARTICLES[:3])
stats=''.join('<div><b>%s</b><span>%s</span><small>%s</small></div>'%s for s in STATS)
why=''.join('<li>%s</li>'%x for x in APART)
steps=''.join('<div class="stp"><b>%02d</b><h4>%s</h4><p>%s</p></div>'%(i+1,a,b) for i,(a,b) in enumerate([('Understand','We listen to your business, your records and your deadlines.'),('Validate','We reconcile and resolve mismatches before anything is filed.'),('Prepare','Working papers and drafts with control checks.'),('Review','Partner review before it reaches you or the authorities.'),('File and track','Filing with proof, and a calendar for what comes next.')]))
HOME_WHY=(
 '<style>#why-home{padding:44px 0!important;background:#FFFDF8}#why-home .wy{display:grid;grid-template-columns:300px 1fr;gap:56px;align-items:center;max-width:960px;margin:0 auto}#why-home .wy-c{margin:0;background:#0E1F3D;border:1px solid #C6A15B;border-radius:16px;overflow:hidden;box-shadow:0 14px 32px rgba(14,31,61,.18),0 2px 6px rgba(14,31,61,.08)}#why-home .wy-c img{display:block;width:300px;max-width:100vw;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:center top}#why-home .wy-c figcaption{padding:11px 14px 12px;text-align:center;border-top:2px solid #C6A15B;color:#F6F2E8;font-size:12px;line-height:1.45;letter-spacing:.03em}#why-home .wy-c figcaption b{display:block;color:#E3CB92;font-family:Georgia,serif;font-size:15px;font-weight:600;letter-spacing:.02em}.wy-c figcaption b a{color:inherit;text-decoration:none}.wy-c figcaption b a:hover{text-decoration:underline}.person h3 a{color:inherit;text-decoration:none}.person h3 a:hover{text-decoration:underline}#why-home h2{margin:4px 0 14px;font-size:clamp(24px,3vw,32px);line-height:1.2;color:#0E1F3D}#why-home .ticks{margin:0 0 18px}#why-home .ticks li{margin:0;padding:5px 0 5px 28px;font-size:15px;line-height:1.45}#why-home .ticks li:before{top:10px}#why-home p.eyebrow{margin:0}@media(max-width:820px){#why-home{padding:28px 0!important}#why-home .wy{grid-template-columns:1fr;gap:20px;justify-items:center}#why-home .wy-c{width:280px}#why-home .wy-c img{width:280px}#why-home .wy-t{justify-self:stretch}}</style>'
 '<section class="sec" id="why-home"><div class="wrap wy"><figure class="wy-c"><img src="assets/sumit-portrait.jpg" alt="Mr. Sumit Kumar Jha, Founder, MADIVA" width="640" height="800" loading="lazy" decoding="async"><figcaption><b><a href="founder-sumit-kumar-jha.html">Mr. Sumit Kumar Jha</a></b>Founder</figcaption><figcaption style="margin-top:10px"><b>Mrs. Khushbu Jha</b>Co-Founder</figcaption></figure><div class="wy-t"><p class="eyebrow dk">Why choose MADIVA</p><h2>One firm. Every compliance. Partner-led.</h2><ul class="ticks">%s</ul><p><a class="btn gold" href="about.html#why">More about us</a></p></div></div></section>')%why

HOME_GROUP='<section class="obg" aria-labelledby="obg-h"><style>.obg{background:linear-gradient(180deg,#FFFDF8,#F6F2E8);padding:44px 0;border-top:1px solid #E3CB92;border-bottom:1px solid #E3CB92}.obg .wrap{text-align:center}.obg .k{margin:0 0 10px;font:600 12px/1 system-ui,sans-serif;letter-spacing:.28em;color:#B8892B;text-transform:uppercase}.obg h2{margin:0;font-family:Georgia,"Times New Roman",serif;font-weight:700;color:#0A1830;font-size:clamp(22px,3vw,30px);letter-spacing:.06em}.obg .sub{margin:12px 0 0;color:#4A5568;font-size:clamp(15px,2vw,18px);letter-spacing:.04em}.obg .rule{display:block;width:96px;height:3px;margin:16px auto 24px;background:linear-gradient(90deg,transparent,#B8892B,#DDB760,#B8892B,transparent);border:0}.obg-g{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;max-width:1000px;margin:0 auto}.obg-c{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:72px;padding:14px 10px;background:linear-gradient(145deg,#0A1830,#0E1F3D);border:1px solid #B8892B;border-radius:10px;box-shadow:0 8px 22px rgba(10,24,48,.14);transition:transform .25s,box-shadow .25s}.obg-c:before{content:"";position:absolute;left:18px;right:18px;top:0;height:3px;background:linear-gradient(90deg,#B8892B,#E3CB92,#B8892B);border-radius:0 0 3px 3px}.obg-c:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(10,24,48,.24)}.obg-c b{font-family:Georgia,"Times New Roman",serif;font-size:clamp(12px,1.1vw,14px);letter-spacing:.1em;color:#E3CB92;font-weight:700;text-transform:uppercase;line-height:1.25}.obg-c i{display:block;width:24px;height:2px;margin-top:8px;background:#B8892B}.obg-n{margin:30px auto 0;max-width:760px;font-size:12.5px;line-height:1.6;color:#6B7280}.obg-hd{max-width:1000px;margin:0 auto 26px;padding:22px 20px 20px;background:linear-gradient(145deg,#0A1830,#0E1F3D);border:1px solid #B8892B;border-radius:14px;box-shadow:0 10px 26px rgba(10,24,48,.2);position:relative}.obg-hd:after{content:"";display:block;width:90px;height:2px;margin:14px auto 0;background:linear-gradient(90deg,transparent,#B8892B,#E3CB92,#B8892B,transparent)}.obg .obg-hd h2{color:#DDB760;letter-spacing:.08em;font-size:clamp(20px,3.4vw,30px)}.obg .obg-hd .sub{color:#F6F2E8;margin:10px 0 0;font-size:clamp(13px,1.8vw,16px);letter-spacing:.06em}@media(max-width:480px){.obg-hd{padding:18px 14px 16px;margin-bottom:20px}.obg .obg-hd h2{letter-spacing:.04em}}@media(max-width:1000px){.obg-g{grid-template-columns:repeat(3,1fr)}}@media(max-width:820px){.obg-g{grid-template-columns:repeat(2,1fr);gap:14px}.obg{padding:36px 0}}@media(max-width:340px){.obg-g{grid-template-columns:1fr}}</style><div class="wrap"><div class="obg-hd"><h2 id="obg-h">OUR CORPORATE NETWORK</h2><p class="sub">A Network of Business Excellence</p></div><ul class="obg-g" style="list-style:none;padding:0;margin:0 auto"><li class="obg-c"><b>AQUAPRAM</b><i></i></li><li class="obg-c"><b>BM</b><i></i></li><li class="obg-c"><b>JMR</b><i></i></li><li class="obg-c"><b>MAA</b><i></i></li><li class="obg-c"><b>NUTONE APPARELS</b><i></i></li><li class="obg-c"><b>RAGI</b><i></i></li><li class="obg-c"><b>SHREE GANESH</b><i></i></li><li class="obg-c"><b>STARDM</b><i></i></li><li class="obg-c"><b>TIRUPATI</b><i></i></li><li class="obg-c"><b>TWENTY FOUR</b><i></i></li></ul><p class="obg-n">The names above are business associations of the firm and its partners. They are separate entities and are not described as subsidiaries or formal group companies of MADIVA ARTHNITI ADVISORS LLP.</p></div></section>'
MOVED_HOME=''
HOME_ACCESS='<section class="mdv-home-access"><div class="wrap"><div class="mdv-cards"><article class="mdv-card mdv-ha"><h3>MADIVA APP</h3><p>Install, access and share the official MADIVA application.</p><p class="mdv-act"><a class="mdv-btn g" href="apps.html">Install / Share MADIVA App</a></p></article><article class="mdv-card mdv-ha"><h3>MADIVA ACCOUNT</h3><p>Create your secure MADIVA account and access authorised professional services.</p><p class="mdv-act"><a class="mdv-btn g" href="account.html">Login</a><a class="mdv-btn" href="account.html#reg">Create New Account</a></p></article></div></div></section>'
NET_HTML='<div class="onw" id="office-network"><style>.onw{margin-top:56px;padding-top:40px;border-top:1px solid rgba(221,183,96,.35)}.onw h3{font-family:Georgia,serif;color:#fff;font-size:1.6rem;margin:0 0 6px}.onw .onw-s{color:#c7d0e2;margin:0 0 6px;max-width:640px}.onw-g{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:26px}.onw-c{position:relative;display:flex;flex-direction:column;gap:6px;text-decoration:none;color:#fff;border:1px solid rgba(221,183,96,.55);border-radius:var(--r);padding:24px 22px 20px;background:rgba(255,255,255,.03);transition:transform .25s ease,border-color .25s ease,box-shadow .25s ease,background .25s ease}.onw-c:hover,.onw-c:focus-visible{transform:translateY(-4px);border-color:#ddb760;background:rgba(221,183,96,.07);box-shadow:0 14px 30px rgba(0,0,0,.28),0 0 0 1px rgba(221,183,96,.35)}.onw-c:focus-visible{outline:2px solid #ddb760;outline-offset:3px}.onw-c:active{transform:translateY(-1px) scale(.99)}.onw-top{display:flex;align-items:center;justify-content:space-between}.onw-n{font-family:Georgia,serif;font-size:1.8rem;color:var(--gold2)}.onw-pin{width:34px;height:34px;color:#ddb760;border:1px solid rgba(221,183,96,.5);border-radius:50%;padding:7px;transition:background .25s,color .25s}.onw-c:hover .onw-pin{background:#ddb760;color:#0E1F3D}.onw-c h4{margin:4px 0 0;font-size:1.05rem;letter-spacing:.06em}.onw-ot{display:block;font-size:.72rem;font-weight:700;letter-spacing:.2em;color:#ddb760;margin:0 0 4px}.onw-p{color:#fff;font-size:.98rem;font-weight:600;margin:6px 0 0}.onw-loc{color:#e7d6a8;font-size:.92rem;margin:0}.onw-d{color:#c7d0e2;font-size:.9rem;margin:0;line-height:1.5}.onw-tag{display:inline-block;align-self:flex-start;font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:#ddb760;border:1px solid rgba(221,183,96,.5);border-radius:99px;padding:2px 9px;margin-top:2px}.onw-b{margin-top:auto;padding-top:14px;display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:.78rem;font-weight:700;letter-spacing:.12em;color:#ddb760;border-top:1px solid rgba(221,183,96,.25)}.onw-b svg{transition:transform .25s}.onw-c:hover .onw-b svg{transform:translateX(5px)}@media(max-width:900px){.onw-g{grid-template-columns:1fr}.onw{margin-top:40px;padding-top:30px}}@media(min-width:600px) and (max-width:900px){.onw-g{grid-template-columns:repeat(2,1fr)}}@media(prefers-reduced-motion:reduce){.onw-c,.onw-pin,.onw-b svg{transition:none}.onw-c:hover,.onw-c:focus-visible{transform:none}}</style><p class="eyebrow">Our office network</p><h3>Three offices. One standard.</h3><p class="onw-s">Choose an office to see its details and how to reach us.</p><div class="onw-g"><a class="onw-c" href="kolkata-office.html" aria-label="View Kolkata Office: Kolkata, West Bengal"><span class="onw-top"><span class="onw-n">01</span><svg class="onw-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><h4>KOLKATA OFFICE</h4><span class="onw-ot">CENTRAL OFFICE</span><p class="onw-loc">Kolkata, West Bengal, India</p><p class="onw-p">Mr. Sumit Kumar Jha</p><p class="onw-d">+91 90512 34504</p><span class="onw-b"><span>VIEW KOLKATA OFFICE</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a><a class="onw-c" href="ranchi-regional-office.html" aria-label="View Ranchi Office: Ranchi, Jharkhand"><span class="onw-top"><span class="onw-n">02</span><svg class="onw-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><h4>RANCHI OFFICE</h4><span class="onw-ot">REGIONAL OFFICE</span><p class="onw-loc">Ranchi, Jharkhand, India</p><p class="onw-p">Mr. Kaushal Chaudhary</p><p class="onw-d">+91 90389 91500</p><span class="onw-tag">Coming soon 2027</span><span class="onw-b"><span>VIEW RANCHI OFFICE</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a><a class="onw-c" href="bengaluru-office.html" aria-label="View Bengaluru Office: Bengaluru, Karnataka"><span class="onw-top"><span class="onw-n">03</span><svg class="onw-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><h4>BENGALURU OFFICE</h4><span class="onw-ot">REGIONAL OFFICE</span><p class="onw-loc">Bengaluru, Karnataka, India</p><p class="onw-p">Mrs. Priyanka Jha</p><p class="onw-d">+91 76058 45880</p><span class="onw-b"><span>VIEW BENGALURU OFFICE</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a></div></div>'
HOME_HOW='<section class="sec dark"><div class="wrap"><p class="eyebrow">How we work</p><h2>A method, not a rush</h2><div class="stps">%s</div>'%steps+NET_HTML+'</div></section>'
import knowledge_center as KC
HOME_INS=KC.home_section(img,ARR,raw,U,PH)
_NAVI={
'about':'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
'services':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M8 15h3"/>',
'news':'<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7zM10 20a2 2 0 0 0 4 0"/>',
'res':'<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2zM4 21V5M8 7h6"/>',
'app':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
'contact':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'}
GSEARCH=('<div class="gs-wrap"><form class="gs-card" role="search" action="https://www.google.com/search" method="get" target="_blank" rel="noopener noreferrer" aria-label="Search Google">'
 '<img class="gs-logo" src="https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png" alt="Google" width="92" height="31" referrerpolicy="no-referrer" onerror="this.outerHTML=\'<span class=gs-fb>Google</span>\'">'
 '<div class="gs-row"><svg class="gs-mag" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#9AA0A6" d="M15.5 14h-.8l-.3-.3A6.5 6.5 0 1 0 14 15.5l.3.3v.8l5 5 1.5-1.5-5-5zm-6 0a4.5 4.5 0 1 1 0-9 4.5 4.5 0 0 1 0 9z"/></svg>'
 '<input class="gs-in" type="search" name="q" id="gs-q" placeholder="Search Google" autocomplete="off" required aria-label="Search Google"></div>'
 '<button class="gs-btn" type="submit">Google Search</button></form>'
 '<p class="gs-n">Results open on Google in a new tab. Google does not allow its search pages to be shown inside other websites. MADIVA does not see or store what you search.</p></div>'
 '<style>.gs-wrap{margin:22px auto 0;max-width:640px}.gs-card{display:flex;flex-direction:column;align-items:center;gap:12px;background:#fff;border:1px solid #dadce0;border-radius:16px;padding:18px 20px;box-shadow:0 1px 6px rgba(32,33,36,.18)}.gs-logo{height:31px;width:auto}.gs-fb{font:700 26px Arial,sans-serif;color:#4285F4}.gs-row{display:flex;align-items:center;gap:10px;width:100%;box-sizing:border-box;border:1px solid #dfe1e5;border-radius:24px;padding:0 16px;background:#fff;height:44px}.gs-row:hover,.gs-row:focus-within{box-shadow:0 1px 6px rgba(32,33,36,.28);border-color:rgba(223,225,229,0)}.gs-mag{width:20px;height:20px;flex:none}.gs-in{flex:1;min-width:0;border:0;outline:0;background:transparent;font:16px Arial,sans-serif;color:#202124}.gs-in::placeholder{color:#70757a}.gs-btn{background:#f8f9fa;border:1px solid #f8f9fa;border-radius:4px;color:#3c4043;font:14px Arial,sans-serif;padding:0 16px;height:36px;cursor:pointer}.gs-btn:hover{border-color:#dadce0;box-shadow:0 1px 1px rgba(0,0,0,.1);color:#202124}.gs-btn:focus-visible{outline:2px solid #4285F4}.gs-n{margin:10px 0 0;font-size:12px;line-height:1.5;color:#E3CB92;text-align:center}</style>')
HOME_NAV=(__import__('ticker').build()+'<section class="hnav" id="hero-nav" aria-label="Explore MADIVA"><div class="wrap"><nav class="hn-card" aria-label="Explore MADIVA"><div class="hn-hd"><small>MADIVA</small><h2>Explore MADIVA</h2><span class="hn-rule"></span></div><div class="hn-grid">'
 +''.join('<a class="hn-i" href="%s"><span class="hn-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg></span><b>%s</b><em>%s</em></a>'%(h,_NAVI[k],l,d) for h,k,l,d in [
 ('about.html','about','About Us','Our practice and people'),('services.html','services','Our Services','Tax, GST, ROC and more'),('master-compliance-calendar.html','cal','Compliance Calendar','Verified due dates'),('news.html','news','Tax Updates &amp; Notifications','Latest regulatory updates'),('resource-centre.html','res','Resource Centre','Official portals and guides'),('apps.html','app','MADIVA App','Install and access'),('contact.html','contact','Contact Us','Talk to our team')])
 +'</div>'+GSEARCH+__import__('toolkit').nav_html()+__import__('taxcalc').build().replace('<div class="tc-bar">','<div class="tc-bar" hidden>')+'</nav></div></section><style>.hnav{background:#F6F2E8;padding:34px 0;scroll-behavior:smooth}.hn-card{background:linear-gradient(160deg,#0E1F3D,#0A1830);border:1px solid #B8892B;border-radius:16px;box-shadow:0 0 0 5px #F6F2E8,0 0 0 6px #DDB760,0 18px 44px rgba(10,24,48,.28);padding:28px 26px 30px;position:relative}.hn-hd{text-align:center;margin-bottom:22px}.hn-hd small{display:block;color:#C6A15B;font-size:12px;letter-spacing:.22em;text-transform:uppercase;font-weight:700}.hn-hd h2{margin:6px 0 10px;font-family:Georgia,"Times New Roman",serif;color:#FFFDF8;font-size:clamp(22px,3.4vw,32px)}.hn-rule{display:block;width:70px;height:2px;margin:0 auto;background:linear-gradient(90deg,#B8892B,#E3CB92,#B8892B)}.hn-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:14px}.hn-i{flex:0 0 calc(25% - 11px);box-sizing:border-box;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:20px 12px;border:1px solid rgba(221,183,96,.45);border-radius:12px;background:rgba(255,253,248,.04);text-decoration:none;color:#FFFDF8;transition:transform .25s,border-color .25s,background .25s,box-shadow .25s}.hn-i:hover,.hn-i:focus-visible{transform:translateY(-4px);border-color:#E3CB92;background:rgba(227,203,146,.12);box-shadow:0 10px 24px rgba(0,0,0,.3);outline:0}.hn-ic{width:50px;height:50px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(145deg,#E3CB92,#B8892B);color:#0A1830}.hn-ic svg{width:26px;height:26px}.hn-i b{font-size:16px;color:#FFFDF8;line-height:1.3}.hn-i em{font-style:normal;font-size:12.5px;color:#E3CB92;opacity:.9}@media(max-width:900px){.hn-i{flex-basis:calc(33.33% - 10px)}}@media(max-width:600px){.hnav{padding:22px 0}.hn-card{padding:20px 14px 22px}.hn-grid{gap:10px}.hn-i{flex-basis:calc(50% - 5px);padding:16px 8px}.hn-i em{display:none}.hn-i b{font-size:14px}.hn-ic{width:44px;height:44px}}@media(prefers-reduced-motion:reduce){.hn-i{transition:none}.hn-i:hover{transform:none}}</style>')
body=('<main id="main"><h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">MADIVA ARTHNITI ADVISORS&trade; LLP: Intelligence in Finance. Excellence in Business.</h1>'
 '<style>.mdv-tag{background:linear-gradient(135deg,#0A1830,#0E1F3D);text-align:center;padding:36px 16px}.mdv-tag.phero{box-sizing:border-box;width:100%%;margin:0;padding:clamp(0px,.3vw,4px) clamp(16px,4vw,48px);border:0;position:relative;background:linear-gradient(135deg,#0A1830,#0E1F3D)}.mdv-tag.phero:before,.mdv-tag.phero:after{content:none;display:none}.al-wrap{border-bottom:0!important}.mdv-tag.phero .k{font-size:13px;letter-spacing:.32em;word-spacing:.35em;margin-bottom:16px}.mdv-tag.phero .wrap{max-width:900px;margin:0 auto;padding:0}.mdv-tag.phero .wrap>div{display:flex;flex-direction:column;align-items:center;text-align:center}.mdv-tag.phero .t{text-wrap:balance}.hr-sub{margin:20px auto 0;max-width:820px;color:#E3CB92;font-size:clamp(14px,1.7vw,16.5px);line-height:1.8;letter-spacing:.06em;word-spacing:.22em;text-wrap:balance}.hr-btns{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:14px;margin:26px 0 0}.hr-btns .btn{letter-spacing:.06em;word-spacing:.15em;margin:0;min-width:160px;justify-content:center;text-align:center;box-sizing:border-box}.hr-ghost{background:transparent;color:#E3CB92;border:1px solid #E3CB92}.hr-ghost:hover{background:rgba(227,203,146,.12)}@media(max-width:480px){.mdv-tag.phero .k{font-size:11px;letter-spacing:.2em;word-spacing:.2em}.hr-sub{letter-spacing:.03em;word-spacing:.12em;font-size:14px}.hr-btns{flex-direction:column;gap:12px}.hr-btns .btn{width:100%%;max-width:280px}}.mdv-tag .t{margin:0;font-family:"Playfair Display","Cormorant Garamond",Georgia,"Times New Roman",serif;font-weight:600;font-size:clamp(28px,5.2vw,54px);line-height:.97;letter-spacing:.012em;color:#FFFDF8;text-shadow:0 2px 18px rgba(0,0,0,.35)}.mdv-tag .t em{display:block;margin-top:.02em;font-style:normal;font-weight:600;letter-spacing:.03em;color:#DDB760;background:linear-gradient(100deg,#B8892B 0%%,#E9D08F 28%%,#F6E7B8 50%%,#D9B55F 72%%,#B8892B 100%%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;text-shadow:none}.mdv-tag .k{margin:0 0 12px;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:#C6A15B;font-weight:700}</style>'
 +__import__('premium_home').hero_section().replace('%','%%')+
 '<section class="mdv-tag phero" aria-label="MADIVA tagline"><div class="wrap"><div style="text-align:center"><p class="t">Intelligence in Finance.<em>Excellence in Business.</em></p></div></div></section>'
 '%s</main>')%(HOME_NAV+HOME_WHY+HOME_GROUP+HOME_INS+__import__('premium_home').services_section()+__import__('premium_home').html_section(ARTICLES)+HOME_HOW+cta('Book a consultation','Tell us what you need. We will tell you what is involved, in writing.'))
import re as _re
HOME_GOV=''.join(_pc(*x) for x in [
 ('GST Portal Login','Sign in to the GST portal (login required)','https://services.gst.gov.in/services/login','GS'),
 ('Income Tax e-Filing','Taxpayer services on the e-filing portal','https://www.incometax.gov.in/iec/foportal/','IT'),
 ('TRACES','TDS and TCS statements, certificates and defaults','https://traces.tdscpc.gov.in/','TR'),
 ('MCA','Company and LLP filings and records','https://www.mca.gov.in/content/mca/global/en/home.html','MC'),
 ('EPFO Employer Portal','Unified portal for employers (login required)','https://unifiedportal-emp.epfindia.gov.in/epfo/','PF'),
 ('ESIC','Employees\' State Insurance: employer and insured person services','https://www.esic.gov.in/','ES'),
 ('GeM','Government e-Marketplace for public procurement','https://gem.gov.in/','GM')])
body=body.replace('</main>','<section class="rc-cta" aria-labelledby="rcc-h"><div class="rc-w"><div><h2 id="rcc-h">Official portals and professional resources</h2><p>Government departments, statutory platforms and professional tools are now organised in one searchable Resource Centre.</p></div><a href="resource-centre.html">Open Resource Centre</a></div></section></main>',1)
body=re.sub(r'<section class="hero" style="--bg:url\([^)]*\)"','<section class="hero" style="--bg:none;background:linear-gradient(135deg,#071122,#0E1F3D 60%,#12284D);box-shadow:inset 0 -3px 0 #B8892B"',body,count=1)
import showcase as _sx
import ccpanel as _ccpn
def _ccp_html():
    return ('<link rel="stylesheet" href="assets/ccpop.css?v=20261226"><button type="button" class="sxp-open ccp-open" id="ccp-open" aria-haspopup="dialog" aria-expanded="false" aria-controls="ccp"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>Compliance Centre</button><div class="sxp ccp" id="ccp" role="dialog" aria-modal="true" aria-label="MADIVA Compliance Centre" hidden><div class="sxp-in ccp-in"><button type="button" class="sxp-x" aria-label="Close Compliance Centre">&times;</button>'+_ccpn.panel()+'</div></div><script src="assets/ccpop.js?v=20261226" defer></script>')
body=body.replace('</main>','<button type="button" class="sxp-open" id="sxp-open" aria-haspopup="dialog" aria-expanded="false" aria-controls="sxp"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>Professional Expertise</button><div class="sxp" id="sxp" role="dialog" aria-modal="true" aria-label="MADIVA Professional Expertise" hidden><div class="sxp-in"><button type="button" class="sxp-x" aria-label="Close Professional Expertise">&times;</button>'+_sx.panel()+'</div></div><script src="assets/expertise-popup.js?v=20261226" defer></script>'+_ccp_html()+'</main>',1)
import promo as _promo
import promo_ranchi as _promo_r
body=body.replace('</main>',_promo.html()+_promo_r.html()+'</main>',1)
write('index.html',head('index.html',t,d)+header('index.html')+body+footer())

# ---------------- ABOUT ----------------
def hcards(items): return ''.join('<div class="hcard"><h3>%s</h3><p>%s</p></div>'%v for v in items)
PHOTOS={'Sumit Kumar Jha':'assets/sumit-kumar-jha.jpg'}
team=''.join('<div class="person">%s<h3>%s</h3>%s<p class="exp">%s</p><p>%s</p></div>'%(('<img class="av-img" src="%s" alt="%s" width="96" height="96" loading="lazy">'%(PHOTOS[p['name']],{'Sumit Kumar Jha':'Mr. ','Khushbu Jha':'Mrs. '}.get(p['name'],'')+p['name']) if p['name'] in PHOTOS else '<div class="av">%s</div>'%''.join(w[0] for w in p['name'].split()[:2])),{'Sumit Kumar Jha':'Mr. ','Khushbu Jha':'Mrs. '}.get(p['name'],'')+p['name'],('<p class="role">%s</p>'%p['role'] if p['role'] and not p['role'].startswith('[') else ''),p['exp'],p['bio']) for p in TEAM)
prom=''.join('<div class="pr"><b>%02d</b><h4>%s</h4><p>%s</p></div>'%(n+1,a,t) for n,(a,t) in enumerate(PROMISES))
ul=lambda items:''.join('<span>%s</span>'%x for x in items)
body=hero('About Us','One firm. Every compliance. Partner-led.','About Us','about')+('<main id="main"><section class="sec" id="who"><div class="wrap two"><div><h2>Who we are</h2>'
 '<p>%s is a Kolkata-based professional consultancy offering integrated services in direct and indirect taxation, accounting and financial reporting, audit support, and corporate and LLP compliance. We act as a single point of responsibility for our clients\' recurring statutory obligations, and for the moments that matter: new registrations, departmental notices, changes in constitution and bank finance.</p>'
 '<p>%s is a partner-led practice. Its LLP identity, GST registration and partners are set out in the firm details alongside.</p><p>%s</p></div>'
 '<div>%s<div class="facts"><h3>Firm details</h3><dl><dt>Name</dt><dd>%s</dd><dt>Constitution</dt><dd>Limited Liability Partnership</dd><dt>LLPIN</dt><dd>%s</dd><dt>Registered office</dt><dd>%s</dd></dl></div></div></div></section>'
 '<section class="sec" id="name"><div class="wrap"><p class="eyebrow dk">The meaning behind our name</p><h2>ARTHNITI &ndash; &#2309;&#2352;&#2381;&#2341;&#2344;&#2368;&#2340;&#2367;</h2>'
 '<p>The word Arthniti comes from two Sanskrit words, Artha and Niti. Together they express the philosophy of principled financial management and purposeful economic advancement.</p>'
 '<div class="two vm"><div class="vmc"><p class="eyebrow dk">Artha (&#2309;&#2352;&#2381;&#2341;)</p><p>Wealth, financial resources, economic prosperity and material well-being. It signifies the responsible creation, preservation and effective management of financial resources, so that individuals and businesses can achieve stability and long-term prosperity.</p></div>'
 '<div class="vmc"><p class="eyebrow dk">Niti (&#2344;&#2368;&#2340;&#2367;)</p><p>Principles, policy, ethics, wisdom and sound judgement. It signifies the application of knowledge, integrity and thoughtful planning to guide decisions and maintain a structured approach to financial and organisational affairs.</p></div></div>'
 '<p>Arthniti reflects the belief that financial prosperity should be supported by sound principles, informed decisions, disciplined planning, responsible management and regulatory integrity. It is a balanced approach to creating wealth, preserving resources, strengthening financial foundations and achieving sustainable business growth.</p>'
 '<h3 class="mt">Advisors: our role</h3><p>Advisors reflects our professional responsibility to guide, advise and support individuals, entrepreneurs, businesses and organisations. Our role extends beyond routine accounting and statutory compliance. We aim to bring clarity to complex financial and regulatory matters, develop practical solutions, support informed decisions and help clients meet their financial, legal and business responsibilities. We believe effective advice rests on professional knowledge, transparency, accountability, integrity and a thorough understanding of each client\'s requirements.</p>'
 '<h3 class="mt">Our underlying philosophy</h3><ul class="ticks"><li>Wealth should be managed with knowledge and responsibility.</li><li>Financial decisions should be guided by sound principles.</li><li>Compliance should be approached with accuracy and integrity.</li><li>Business growth should be supported by proper planning and financial discipline.</li><li>Professional advice should create clarity, confidence and long-term value.</li></ul>'
 '<h3 class="mt">Our purpose</h3><p>To empower individuals and businesses through reliable financial advisory, taxation, accounting, regulatory compliance and strategic business support, enabling them to make informed decisions and pursue sustainable prosperity.</p>'
 '<p><b>Principled Finance. Precise Compliance.</b><br>Where Financial Wisdom Meets Principled Guidance.</p></div></section>'
 '<section class="sec alt"><div class="wrap two vm"><div class="vmc"><p class="eyebrow dk">Our vision</p><p>To be recognised as one of the most trusted tax, finance and compliance consultancies for growing businesses in eastern India.</p></div><div class="vmc"><p class="eyebrow dk">Our mission</p><p>To simplify taxation, accounting and regulatory compliance through sound judgement, systematic processes and dependable, personal support.</p></div></div></section>'
 '<section class="sec" id="approach"><div class="wrap"><h2>Our approach</h2><div class="hgrid">%s</div><div class="flow">Understand &rarr; Scope &rarr; Onboard &rarr; Validate &rarr; Review &rarr; File &rarr; Track</div>'
 '<p class="muted">Quality and confidentiality: law checked for the period; reconciled before filing; partner maker-checker review; every working documented; data used only for your work; nothing shared without consent. Technology: TallyPrime, Excel with control checks, government portals and digital signatures.</p></div></section>'
 '<section class="sec alt" id="values"><div class="wrap"><h2>Our values</h2><div class="hgrid">%s</div></div></section>'
 '<section class="sec" id="team"><div class="wrap"><h2>Leadership and team</h2><div class="team">%s</div></div></section>'
 '%s%s</main>')%(
 C['name'],C['name'],ARTHNITI,img('story',720,520,'Office'),C['name'],C['llpin'],e(C['addr']),hcards(MODELS),hcards(VALUES),team,__import__('whychoose').section(PROMISES,SERVE,INDUSTRIES,STATES),cta())
body=body.replace('<h3>Mr. Sumit Kumar Jha</h3>','<h3><a href="founder-sumit-kumar-jha.html">Mr. Sumit Kumar Jha</a></h3>',1)
page('about.html','About Us | MADIVA ARTHNITI ADVISORS LLP, Kolkata','About MADIVA ARTHNITI ADVISORS LLP: who we are, our approach, values, leadership and why clients choose us. Partner-led tax, GST, accounts and compliance in Kolkata.','about.html',body)


# Phase3: Founder profile page (verified facts only; no CA claim; no experience-years claim)
_FU='https://madiva.in/founder-sumit-kumar-jha.html'
_fp=('{"@context":"https://schema.org","@type":"Person","@id":"%s#person","name":"Sumit Kumar Jha","jobTitle":"Founder and Designated Partner","url":"%s","image":"https://madiva.in/assets/sumit-kumar-jha.jpg","worksFor":{"@type":"ProfessionalService","name":"MADIVA ARTHNITI ADVISORS LLP","url":"https://madiva.in/"},"address":{"@type":"PostalAddress","addressLocality":"Kolkata","addressRegion":"West Bengal","addressCountry":"IN"},"knowsAbout":["GST","Income Tax","TDS","ROC and MCA compliance","Accounting"]}'%(_FU,_FU))
body=hero('Sumit Kumar Jha','Founder and Designated Partner, MADIVA ARTHNITI ADVISORS LLP','Founder','about')+('<main id="main"><script type="application/ld+json">%s</script><section class="sec" id="profile"><div class="wrap"><img class="av-img" src="assets/sumit-kumar-jha.jpg" alt="Mr. Sumit Kumar Jha" width="96" height="96"><h2>Mr. Sumit Kumar Jha</h2><p>Sumit Kumar Jha is a tax professional based in Kolkata with about fifteen years of experience in taxation, GST, accounts and compliance. He holds a B.Com degree. He is a tax professional and is not a Chartered Accountant or a member of ICAI; work reserved for practising Chartered Accountants or Company Secretaries is carried out by independent practising professionals.</p><h3>Role at MADIVA</h3><p>He leads the firm\'s taxation, GST, accounting, audit-support and corporate compliance practice and is the principal point of contact for most engagements. His background spans audit practice, corporate finance and independent advisory work.</p><h3>Areas of work</h3><ul><li><a href="gst-consultancy.html">GST consultancy</a>, <a href="gst-return-filing.html">return filing</a>, <a href="gst-annual-return-gstr-9-9c.html">GSTR-9 and 9C</a> and <a href="gst-reconciliation-services.html">reconciliation</a></li><li><a href="income-tax-return-filing.html">Income Tax return filing</a> and <a href="tds.html">TDS and TCS compliance</a></li><li><a href="roc-mca-compliance.html">ROC and MCA compliance</a> and <a href="company-incorporation.html">company incorporation</a></li><li><a href="accounting-bookkeeping.html">Accounting and bookkeeping</a> and <a href="audit-support.html">audit support</a></li></ul><h3>Contact</h3><p>MADIVA Kolkata Central Office: <a href="kolkata-office.html">office details</a>. Phone +91 90512 34504, email info@madiva.in. See also <a href="about.html">About MADIVA</a>.</p></div></section>%s</main>')%(_fp,cta())
page('founder-sumit-kumar-jha.html','Sumit Kumar Jha, Founder of MADIVA | Tax, GST and Compliance, Kolkata','Sumit Kumar Jha, Founder and Designated Partner of MADIVA, Kolkata: tax professional with about fifteen years in taxation, GST and compliance. Not a CA.','founder-sumit-kumar-jha.html',body)

# ---------------- SERVICES INDEX ----------------
import content3 as _c3
CC=_c3
def _rules_json():
    out=[]
    for r in CC.R:
        d=dict(r); pn,pu=CC.PORTALS3[r['p']]; d['pn']=pn; d['pu']=pu; d.pop('p'); out.append(d)
    return out
_data={'last':CC.LAST_CHECK,'rules':_rules_json(),'cats':CC.CATS,'taxpayers':CC.TAXPAYERS,'notif':CC.NOTIF,'updates':CC.U}
open(OUT+'/assets/compliance-data.js','w',encoding='utf-8').write('window.MC_DATA='+json.dumps(_data,ensure_ascii=False)+';')
_mp=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','compliance-monitor.json')
_mj=json.load(open(_mp,encoding='utf-8')) if os.path.exists(_mp) else None
open(OUT+'/assets/compliance-monitor.js','w',encoding='utf-8').write('window.MC_MON='+json.dumps(_mj,ensure_ascii=False)+';')
CCDISC='Compliance information is provided for general informational purposes. Applicability and due dates depend on the taxpayer\'s facts, registration status, relevant financial year, statutory provisions and subsequent government notifications. Users should verify requirements with the applicable official authority or their professional adviser.'
_pend=''.join('<li><b>%s.</b> %s</li>'%(e(x['t']),e(x['s'])) for x in CC.CHANGES_PENDING)
_hist=''.join('<li><b>%s</b>: %s</li>'%(d,e(t)) for d,t in CC.UPDATE_HISTORY)
cc=('<section class="sec cc" id="cc-updates"><div class="wrap"><div class="sh"><div><p class="eyebrow dk">Regulatory Centre</p><h2>Daily Tax and Corporate Compliance Updates</h2></div></div>'
 '<p class="lead-d">Verified tax notifications, statutory amendments and corporate regulatory developments, each with its official source link. Items come from official sources that we have actually read. Where a source did not show a date, the entry says so. Nothing is published here unless it was read on the source. Notices and advisories are informational; they are not the same as a notified due-date extension.</p>'
 '<div id="cc-updates-list"></div>'
 '<div class="cc-sec"><h3>Changes awaiting official verification</h3><div class="cc-box"><ul>%s</ul><p class="cc-note">These are reported by secondary sources only. Do not rely on them until confirmed on the official site.</p></div></div>'
 '<div class="cc-sec"><h3>How this section is updated</h3><div class="cc-box"><p>This site is static, so it does not check government portals by itself. The compliance database is reviewed by a person and published with the date of review shown. Every day at 06:00 IST an automatic job reads the official source pages, logs failures, and flags pages that changed as notifications under review. It never changes a published due date. Any new notification is entered only after it is read on the official source.</p><ul>%s</ul></div></div>'
 '<p class="cc-note">Due dates are shown on the <a href="master-compliance-calendar.html">Master Statutory Compliance Calendar</a>.</p></div></section>')%(_pend,_hist)
MCC=('<section class="sec cc" id="compliance-centre"><div class="wrap"><div class="sh"><div><p class="eyebrow dk">Compliance Centre</p><h2>Statutory compliance calendar and due dates</h2></div></div>'
 '<p class="lead-d">GST, income tax, TDS and TCS, MCA and ROC, LLP, EPF and ESIC, West Bengal professional tax and other compliances. Dates are worked out in Indian Standard Time. Every entry shows how far it has been verified: <b>Official</b> (read on the official source), <b>Statutory date</b> (standard date in the Act or Rules, to be re-verified before filing) or <b>Verification Pending</b>.</p>'
 '<div id="cc-app"><noscript><p class="cc-empty">The interactive calendar needs JavaScript. See the Government Portal Directory on the Resources page for official due-date information.</p></noscript></div>'
     '<div class="cc-sec"><h3>What the calendar covers</h3><p class="cc-note">The calendar groups statutory obligations by area. Each area links to the MADIVA service page that explains the work involved. Dates are always read from the calendar above and from the official portal for the period concerned.</p><ul>'
     '<li><b>GST:</b> return filing, annual return and reconciliation. See <a href="gst-return-filing.html">GST return filing services in Kolkata</a> and <a href="gst-registration.html">GST registration services</a>.</li>'
     '<li><b>Income tax:</b> return filing, advance tax and notices. See <a href="income-tax-return-filing.html">Income tax return (ITR) filing in Kolkata</a>.</li>'
     '<li><b>TDS and TCS:</b> deduction, deposit, quarterly returns and reconciliation. See <a href="tds.html">TDS compliance and TRACES reconciliation</a> and <a href="tds-tcs-suite.html">TDS and TCS tools</a>.</li>'
     '<li><b>ROC and MCA:</b> annual filings and event-based forms for companies. See <a href="corporate-governance-compliance.html">Corporate governance and ROC compliance</a> and <a href="roc-mca-compliance.html">ROC and MCA compliance</a>.</li>'
     '<li><b>LLP and company incorporation:</b> registration and annual compliance. See <a href="llp-company-incorporation.html">LLP registration and compliance in Kolkata</a>.</li>'
     '<li><b>Accounting, bookkeeping and audit:</b> books, financial statements and audit support. See <a href="accounting-bookkeeping.html">Accounting and bookkeeping services</a> and <a href="audit-support.html">Audit support in Kolkata</a>.</li>'
     '</ul></div>'
 '<div class="cc-sec"><h3>Applicability guide</h3><p class="cc-note">Choose a taxpayer type to filter the calendar. Applicability depends on your facts, so treat this as a starting point.</p><div id="cc-guide"></div></div>'
 '<p class="cc-disc">%s</p></div></section>')%e(CCDISC)
_v='?v=20261214'
mbody=hero('Master Statutory Compliance Calendar','An integrated reference centre for Indian taxation, corporate law, regulatory filings, payroll obligations and state-level statutory compliance.','Compliance Calendar','master-compliance-calendar')+'<main id="main">'+MCC+cta()+'</main>'
mbody+='<script src="assets/compliance-data.js'+_v+'"></script><script src="assets/compliance.js'+_v+'"></script>'
page('master-compliance-calendar.html','Master Statutory Compliance Calendar | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Statutory compliance calendar and due dates for GST, income tax, TDS, MCA, LLP, EPF and ESIC and professional tax in India, with verification status for every entry.','master-compliance-calendar.html',mbody,'<link rel="stylesheet" href="assets/compliance.css">')
SVC_JS='<script>(function(){var g=document.getElementById("svc-grid"),q=document.getElementById("svc-q"),az=document.getElementById("svc-az"),n=document.getElementById("svc-none");if(!g||!q)return;var cs=[].slice.call(g.children);var L={};cs.forEach(function(c){var t=(c.querySelector("h3")||c).textContent.trim();c.setAttribute("data-t",(c.textContent||"").toLowerCase());var l=t.charAt(0).toUpperCase();if(!L[l]){L[l]=1;c.id="az-"+l}});Object.keys(L).sort().forEach(function(l){var a=document.createElement("a");a.href="#az-"+l;a.textContent=l;az.appendChild(a)});q.addEventListener("input",function(){var v=q.value.trim().toLowerCase(),s=0;cs.forEach(function(c){var m=!v||c.getAttribute("data-t").indexOf(v)>-1;c.hidden=!m;if(m)s++});n.hidden=s>0})})();</script>'
body=hero('Our Services','Tax, accounting and compliance services for businesses and individuals.','Services','services')+'<main id="main">'+'<section class="sec" id="svc-featured"><div class="wrap"><div class="sh"><div><p class="eyebrow dk">What we do</p><h2>Services built around your compliance calendar</h2></div></div><div class="pgrid">'+svc_cards+'</div></div></section>'+'<section class="sec" id="our-services"><div class="wrap"><div class="sh"><div><p class="eyebrow dk">What we do</p><h2>Our services</h2></div></div><div class="svc-tools"><label for="svc-q" class="muted">Search services</label><input id="svc-q" type="search" placeholder="Type a service name, e.g. GST, PAN, LLP" autocomplete="off"><div id="svc-az" aria-label="A to Z index"></div><p id="svc-none" class="muted" hidden>No service matches your search.</p></div><div class="pgrid" id="svc-grid">%s</div></div></section>'%''.join(pcard(f,k,l,s,t) for f,l,k,s,t in sorted([(f,l,k,s,None) for f,l,k,s in SERVICE_AZ]+[('industries.html#'+_s,_n,PH[_k] if False else _k,'Accounting, tax and compliance support for %s businesses.'%_n.lower().replace(' and ',' and '),'Industry') for _s,_n,_k in INDUSTRY_LIST],key=lambda x:x[1].lower()))+SVC_JS+MOVED_HOME+cta()+'</main>'
body=body.replace('</main>','<section class="sec" id="recon-guides"><style>#recon-guides{padding:56px 0 64px}#recon-guides .sp-eb{margin:0 0 10px;font:700 12px/1 system-ui,-apple-system,Segoe UI,Arial,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#8A6A26}#recon-guides h2{margin:0 0 14px}#recon-guides .sp-dv{display:block;width:64px;height:3px;border-radius:3px;background:#B8892B;margin-bottom:28px}#recon-guides .sp-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}#recon-guides .sp-c{display:flex;flex-direction:column;gap:10px;padding:22px 20px 24px;background:#FFFDF8;border:1px solid #E8E1CF;border-radius:14px;box-shadow:0 2px 10px rgba(16,31,60,.06);text-decoration:none;color:inherit;transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease}#recon-guides .sp-c:hover,#recon-guides .sp-c:focus-visible{transform:translateY(-3px);border-color:#B8892B;box-shadow:0 12px 26px rgba(16,31,60,.12)}#recon-guides .sp-c:focus-visible{outline:2px solid #B8892B;outline-offset:2px}#recon-guides .sp-i{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:999px;border:1px solid #C6A15B;background:#F6F2E8;color:#B8892B;margin-bottom:4px;transition:background .2s,color .2s}#recon-guides .sp-c:hover .sp-i{background:#101F3C;color:#DDB760}#recon-guides .sp-c h3{margin:0;font-size:1.08rem;line-height:1.3;color:#101F3C}#recon-guides .sp-c p{margin:0;font-size:.94rem;line-height:1.6;color:#4a5468}@media(max-width:1000px){#recon-guides .sp-g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){#recon-guides{padding:40px 0 48px}#recon-guides .sp-g{grid-template-columns:1fr}}@media(prefers-reduced-motion:reduce){#recon-guides .sp-c,#recon-guides .sp-i{transition:none}#recon-guides .sp-c:hover{transform:none}}</style><div class="wrap"><div class="sh"><div><p class="sp-eb">Reconciliation and tax guides</p><h2>Specialised services</h2><span class="sp-dv" aria-hidden="true"></span></div></div><div class="sp-g"><a class="sp-c" href="gst-consultancy.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/></svg></span><h3>Notices and Appeals</h3><p>GST and Income Tax notices, replies, assessments and appeals.</p></a><a class="sp-c" href="gst-consultancy.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/><path d="M12 8v4l2.5 1.5"/></svg></span><h3>GST Refund</h3><p>Refund applications, deficiency memo replies and follow-up with the department.</p></a><a class="sp-c" href="roc-mca-compliance.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V8l8-4 8 4v12"/><path d="M9 20v-6h6v6M8 10h.01M12 10h.01M16 10h.01"/></svg></span><h3>MCA and ROC Form Filing</h3><p>Annual returns, financial statements, director and LLP forms and all other MCA filings.</p></a><a class="sp-c" href="tds-reconciliation-services.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h14v16H5z"/><path d="M9 9h6M9 13h6M9 17h3"/></svg></span><h3>TDS Return Filing and Reconciliation</h3><p>All TDS returns: Forms 24Q, 26Q and 27Q, challan matching, Form 16 and 16A.</p></a><a class="sp-c" href="gst-registration.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 13l2 2 3-4"/></svg></span><h3>GST Registration</h3><p>Eligibility check, documents, application filing and follow-up.</p></a><a class="sp-c" href="gst-return-filing.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h14v16H5z"/><path d="M9 9h6M9 13h6M9 17h3"/></svg></span><h3>GST Return Filing</h3><p>GSTR-1 and GSTR-3B preparation with ITC reconciliation.</p></a><a class="sp-c" href="income-tax-return-filing.html"><span class="sp-i" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V8l8-4 8 4v12"/><path d="M9 20v-6h6v6"/></svg></span><h3>Income Tax Return Filing</h3><p>ITR computation and filing with AIS and Form 26AS matching.</p></a></div></div></section></main>',1)
page('services.html','Our Services | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Income tax, GST, TDS and TCS, ROC and MCA, LLP, accounting, audit support, PF, ESI and West Bengal professional tax services for businesses and individuals in Kolkata.','services.html',body)

# ---------------- NEWS CENTRE ----------------
NWDISC='News and regulatory updates are collected automatically twice a day from official government and regulator sources and from published news reports. Items marked Official source were read from an official website. News reports and items marked Pending Verification are not official notifications and must be confirmed on the official site before you rely on them. The applicability, implication and action text is generated by rules from the category and is not legal or professional advice. Where a source did not give a date, number or effective date, this page says so instead of guessing.'
body=hero('News and Regulatory Updates','Daily updates on GST, income tax, MCA and ROC, labour law and business, each with its official source link and verification status.','News','insights')+'<main id="main">'+cc+'<section class="sec nw"><div class="wrap"><div id="nw-app"><noscript><p class="nw-empty">The news centre needs JavaScript. Please use the official portals listed on the Resources page.</p></noscript></div><p class="nw-disc">%s</p></div></section></main>'%e(NWDISC)+cta()
body+='<script src="assets/compliance-data.js?v=20261215"></script><script src="assets/compliance.js?v=20261215"></script><script src="assets/news.js"></script>'
page('news.html','News and Regulatory Updates | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Daily GST, income tax, TDS, MCA and ROC, LLP, EPFO and ESIC, MSME, DGFT, RBI and SEBI updates with official source links and verification status, from MADIVA ARTHNITI ADVISORS™, Kolkata.','news.html',body,'<link rel="stylesheet" href="assets/news.css"><link rel="stylesheet" href="assets/compliance.css">')
import shutil
for _f,_d in (('news-db.json','news-data.json'),('news-status.json','news-status.json'),('ticker-feed.json','ticker-feed.json'),('ticker-status.json','ticker-status.json')):
    _src=os.path.join(HERE,'..','data',_f)
    if os.path.exists(_src): shutil.copyfile(_src,os.path.join(OUT,'assets',_d))
    elif not os.path.exists(os.path.join(OUT,'assets',_d)): open(os.path.join(OUT,'assets',_d),'w').write('[]' if _d.endswith('data.json') else '{}')

# ---------------- SERVICE PAGES ----------------
SVC_IMG={f:k for f,l,k,s in SERVICE_LIST}; SVC_IMG['llp-company-incorporation.html']='inc'
ALLSVC=dict(PAGES); ALLSVC.update(NEWPAGES); ALLSVC.update(REGPAGES)
def reg_body(fn,p,side):
    L=lambda xs:''.join('<li>%s</li>'%x for x in xs)
    ex=''.join('<h2>%s</h2><p>%s</p>'%(h,t) for h,t in p.get('extra',[]))
    kd=''.join('<div class="hcard"><h3>%s</h3><ul class="ticks">%s</ul></div>'%(a,L(b)) for a,b in p['kind'])
    srcs=''.join('<li><a href="%s" target="_blank" rel="noopener noreferrer">%s</a></li>'%(u,l) for l,u in p['srcs'])
    fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in p['faq'])
    return hero(p['h1'],p['intro'],'<a href="services.html">Services</a> / '+p['nav'],SVC_IMG.get(fn,'services'))+('<main id="main"><section class="sec"><div class="wrap layout"><div>'
      '<h2>What it is</h2>%s<h2>Who is eligible</h2><ul class="ticks">%s</ul><h2>Benefits</h2><ul class="ticks">%s</ul>%s'
      '<h2>Registration, consultancy and ongoing compliance</h2><div class="hgrid">%s</div>'
      '<h2>Documents usually needed</h2><ul class="ticks">%s</ul><h2>Step-by-step procedure</h2><ol class="steps">%s</ol>'
      '<h2>Fees</h2><div class="hgrid"><div class="hcard"><h3>Government fee</h3><p>%s</p></div><div class="hcard"><h3>Our professional fee</h3><p>%s</p></div></div>'
      '<h2>Laws and rules</h2><ul class="ticks">%s</ul><h2>Official sources</h2><ul class="ticks">%s</ul>'
      '<p class="muted">%s %s</p><h2>Common questions</h2>%s</div>'
      '<aside><div class="side"><h4>Our services</h4><ul>%s</ul></div><div class="side gold-b"><h4>Need help?</h4><p>Message us your question.</p><a class="btn gold sm" href="%s" target="_blank" rel="noopener">WhatsApp</a> <a class="btn ghost-d sm" href="tel:+91%s">Call</a> <a class="btn navy sm" href="contact.html#enquiry">Enquiry form</a></div></aside></div></section>%s</main>')%(
      ''.join('<p>%s</p>'%x for x in p['defn']),L(p['elig']),L(p['benefits']),ex,kd,L(p['docs']),''.join('<li>%s</li>'%x for x in p['steps']),p['govfee'],PROF_FEE,L(p['laws']),srcs,ASOF,COMMON_NOTE,fq,side,WA,C['phone'],cta())
for fn,p in ALLSVC.items():
    if fn in SCFG.OLD_FILES:
        _dst,_nm=SCFG.REDIRECT_TO.get(fn,(SCFG.FILE,SCFG.NAME))
        open(os.path.join(OUT,fn),'w',encoding='utf-8').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><link rel="canonical" href="%s/%s"><meta http-equiv="refresh" content="0; url=%s"><script>location.replace(%s)</script></head><body><p>This page has moved to <a href="%s">%s</a>.</p></body></html>'%(e(_nm),SITE_URL,_dst.split('#')[0],_dst,json.dumps(_dst),_dst,e(_nm)))
        continue
    if 'handles' not in p:
        side=''.join('<li><a href="%s"%s>%s</a></li>'%(f,' class="on"' if f==fn else '',l) for f,l,k,s in SERVICE_AZ)
        faqld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]})
        svcld=json.dumps({"@context":"https://schema.org","@type":"Service","name":p['h1'],"description":p['desc'],"serviceType":p['nav'],"provider":{"@type":"ProfessionalService","name":"MADIVA ARTHNITI ADVISORS","url":SITE_URL+"/"},"areaServed":"India"})
        kwm='<meta name="keywords" content="%s">'%e(p['kw'])
        _rb=reg_body(fn,p,side)
        if fn in MSME_HERO: _rb=msme_hero(fn,_rb)
        else: _rb=auto_hero(fn,_rb)
        if fn in ('xbrl-filing.html',):
            _rb=re.sub(r'<section class="phero" style="--bg:url\([^"]*\)">','<section class="phero" style="background:linear-gradient(135deg,#071122,#0E1F3D 60%,#12284D)">',_rb,count=1)
        if fn=='payroll-professional-tax.html':
            import social_center; _rb=social_center.inject(_rb,e)
        write(fn,head(fn,p['title'],p['desc'],kwm+'<script type="application/ld+json">%s</script><script type="application/ld+json">%s</script>'%(svcld,faqld))+header(fn)+_rb+footer())
        continue
    hs=hcards(p['handles']); ds=''.join('<li>%s</li>'%x for x in p['docs'])
    fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in p['faq'])
    side=''.join('<li><a href="%s"%s>%s</a></li>'%(f,' class="on"' if f==fn else '',l) for f,l,k,s in SERVICE_AZ)
    faqld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]})
    k=SVC_IMG.get(fn,'services')
    chall=[('Deadlines that do not move','Statutory dates are fixed, while client records often arrive late.'),('Mismatched records','Books, returns and portal data rarely agree without reconciliation.'),('Changing rules','Forms, thresholds and procedures change often.')]
    body=hero(p['h1'],p['intro'],'<a href="services.html">Services</a> / '+p['nav'],k)+('<main id="main"><section class="sec"><div class="wrap layout"><div><h2>What we handle</h2><div class="hgrid">%s</div><h2>Business challenges we address</h2><div class="hgrid">%s</div><h2>Our service approach</h2><ol class="steps"><li><b>Understand</b> your facts, records and deadlines.</li><li><b>Validate</b> data and resolve mismatches before filing.</li><li><b>Prepare and review</b> with a partner maker-checker process.</li><li><b>File and track</b> with proof, and plan what comes next.</li></ol>'
      '<h2>Documents usually needed</h2><ul class="ticks">%s</ul><p class="muted">Compliance note: law, forms and due dates change. We apply the provisions relevant to the period concerned and confirm current requirements before every filing. We do not guarantee tax savings, approvals or outcomes.</p><h2>Common questions</h2>%s</div>'
      '<aside><div class="side"><h4>Our services</h4><ul>%s</ul></div><div class="side gold-b"><h4>Need help?</h4><p>Message us your question.</p><a class="btn gold sm" href="%s" target="_blank" rel="noopener">WhatsApp</a> <a class="btn ghost-d sm" href="tel:+91%s">Call</a> <a class="btn navy sm" href="contact.html#enquiry">Enquiry form</a></div></aside></div></section>%s</main>')%(hs,hcards(chall),ds,fq,side,WA,C['phone'],cta())
    if fn==SCFG.TDS_FILE:
        import tds_center
        write(fn,head(fn,SCFG.TDS_TITLE,SCFG.TDS_DESC,'')+header(fn)+'<main id="main">'+tds_center.build(e)+'</main>'+cta()+footer())
        continue
    if fn=='income-tax.html':
        import it_center
        write(fn,head(fn,SCFG.IT_TITLE,'Verified official Income Tax resources: e-Filing portal, CBDT, Income-tax Act 2025 and 1961, rules, notifications and circulars, TRACES, e-Pay Tax, PAN and TAN, AIS and the compliance calendar.','')+header(fn)+'<main id="main">'+it_center.build(e)+'</main>'+cta()+footer())
        continue
    if fn=='gst-consultancy.html':
        import gst_center
        body='<main id="main">'+gst_center.build(e)+'</main>'
        write(fn,head(fn,'GST Regulatory Intelligence and Official Resources | MADIVA ARTHNITI ADVISORS LLP','Verified official GST resources: GST common portal, e-invoice, e-way bill, GSTN advisories, notifications and circulars, GST law and helpdesk, with a statutory compliance overview.','')+header(fn)+body+cta()+footer())
        continue
    body=auto_hero(fn,body)
    write(fn,head(fn,p['title'],p['desc'],'<script type="application/ld+json">%s</script>'%faqld)+header(fn)+body+footer())

# unified Corporate Governance module (replaces three former service pages; old URLs redirect)
import corporate_center
write(SCFG.FILE,head(SCFG.FILE,SCFG.TITLE,SCFG.DESC,'')+header(SCFG.FILE)+'<main id="main">'+corporate_center.build(e)+'</main>'+cta()+footer())
import wb_center
write(SCFG.WB_FILE,head(SCFG.WB_FILE,SCFG.WB_TITLE,SCFG.WB_DESC,'')+header(SCFG.WB_FILE)+'<main id="main">'+wb_center.build(e)+'</main>'+cta()+footer())
# central service config for client portal and other scripts (display labels only; stored keys unchanged)
open(OUT+'/assets/service-config.js','w',encoding='utf-8').write('window.MADIVA_SVC='+json.dumps({'name':SCFG.NAME,'file':SCFG.FILE,'serviceLabels':SCFG.PORTAL_SERVICE_LABELS,'categoryLabels':SCFG.PORTAL_CATEGORY_LABELS,'oldNames':SCFG.OLD_NAMES},ensure_ascii=False)+';')
# ---------------- INDUSTRIES ----------------
secs=''
for s,n,k in INDUSTRY_LIST:
    ttl,intro,needs,support=IND[s]
    secs+=('<section class="sec ind-s" id="%s"><div class="wrap two"><div class="ind-i">%s</div><div><p class="eyebrow dk">Industry</p><h2>%s</h2><p>%s</p><h4>Typical finance and compliance needs</h4><ul class="ticks">%s</ul><h4>How we can support</h4><ul class="ticks">%s</ul><p><a class="btn gold sm" href="contact.html#enquiry">Discuss your business</a></p></div></div></section>')%(s,img(k,720,520,n),ttl,intro,''.join('<li>%s</li>'%x for x in needs),''.join('<li>%s</li>'%x for x in support))
body=hero('Industries','How we support different kinds of business, without claiming more than we do.','Industries','industries')+'<main id="main"><section class="sec"><div class="wrap"><div class="igrid">%s</div><p class="muted">The notes below are general descriptions of compliance needs. They do not name or imply any client.</p></div></section>%s%s</main>'%(''.join('<a class="ic-card" href="#%s" style="--bg:url(%s)"><span>%s</span></a>'%(s,U%(PH[k],520),n) for s,n,k in INDUSTRY_LIST),secs,cta())
page('industries.html','Industries | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Tax, accounting and compliance support for manufacturing, trading, healthcare, construction, real estate, garments, logistics, retail, professional services and startups.','industries.html',body)

# ---------------- INSIGHTS ----------------
cards=''.join('<a class="pc" data-cat="%s" data-t="%s" href="insight-%s.html"><div class="pc-i">%s</div><div class="pc-b"><span class="tagc">%s</span><h3>%s</h3><p>%s</p><p class="dt">Reviewed %s</p><span class="more">Read more %s</span></div></a>'%(e(a[1]),e((a[2]+' '+a[5]).lower()),a[0],img(a[3],640,420,a[2]),a[1],a[2],a[5],a[4],raw(ARR,16)) for a in ARTICLES)
chips='<button class="chip on" data-cat="">All</button>'+''.join('<button class="chip" data-cat="%s">%s</button>'%(c,c) for c in INSIGHT_CATS)
body=hero('Insights and Knowledge Centre','Evergreen guides on tax, accounting and compliance, reviewed on the date shown.','Insights','insights')+('<main id="main"><section class="sec"><div class="wrap"><div class="filt"><input id="q" type="search" placeholder="Search insights" aria-label="Search insights"><div class="chips2">%s</div></div><div class="pgrid three" id="arts">%s</div><p id="none" class="muted" hidden>No articles match your search.</p>'
 '<p class="muted">These guides are general information, not professional advice. We do not publish unverified news. Dated notification-based updates are added only after checking the official source.</p></div></section>%s</main>')%(chips,cards,cta())
page('insights.html','Insights and Knowledge Centre | MADIVA ARTHNITI ADVISORS LLP','Guides on GST, income tax, MCA and ROC, regulatory compliance, accounting and audit, and business finance, from MADIVA ARTHNITI ADVISORS LLP, Kolkata.','insights.html',body)
import consult_page as _cp
page('schedule-consultation.html','Schedule a Consultation | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Request a consultation on GST, income tax, TDS, ROC and MCA, accounting or audit support with MADIVA ARTHNITI ADVISORS LLP, Kolkata. We confirm the appointment by phone or email.','schedule-consultation.html',_cp.body(hero('Schedule a Consultation','Choose a service and a convenient time. We confirm the appointment by phone or email.','Schedule a Consultation','about'),cta()))
import careers_page as _cr
page('careers.html','Careers | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Career enquiries at MADIVA ARTHNITI ADVISORS LLP, Kolkata: accounts, taxation, audit support, ROC and compliance. Send your CV to info@madiva.in.','careers.html',_cr.body(hero('Careers','Work with a professional advisory team in accounts, tax and compliance.','Careers','about'),cta()))
# ---- Knowledge Centre: listing + static article pages (published articles only)
page('knowledge.html','Knowledge Centre: GST, Tax, TDS and MCA Updates | MADIVA ARTHNITI ADVISORS LLP','Official updates and explanatory articles on GST, income tax, TDS and TCS, and MCA, ROC and corporate compliance, from MADIVA ARTHNITI ADVISORS LLP, Kolkata.','knowledge.html',KC.listing_body(hero('Knowledge Centre','Updates and explanatory articles on GST, income tax, TDS and TCS, and MCA and ROC compliance.','Knowledge Centre','insights'),cta(),U,PH))
_kc_rows=KC.fetch_articles()
os.makedirs(OUT+'/knowledge',exist_ok=True)
for _a in _kc_rows:
    _fn='knowledge/%s.html'%_a['slug']
    _m,_ld=KC.article_page(_a,SITE_URL,U,PH)
    _h=head(_fn,(_a.get('seo_title') or _a['title'])+' | MADIVA ARTHNITI ADVISORS LLP',(_a.get('seo_description') or _a['description']),_ld).replace('<head>','<head><base href="/">',1)
    write(_fn,_h+header('knowledge.html')+_m+footer())
print('knowledge: %d article page(s) built'%len(_kc_rows))
import article_extras as _AX
for a in ARTICLES:
    sid,cat,ttl,k,dt,summ,paras=a
    rel=''.join('<li><a href="insight-%s.html">%s</a></li>'%(x[0],x[2]) for x in ARTICLES if x[0]!=sid)[:2000]
    ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":ttl,"datePublished":dt,"dateModified":_AX.UPDATED,"mainEntityOfPage":SITE_URL+"/insight-%s.html"%sid,"author":{"@type":"Person","name":_AX.AUTHOR_NAME,"jobTitle":"Founder","worksFor":{"@type":"Organization","name":C['name']}},"publisher":{"@type":"Organization","name":C['name']}})
    body=hero(ttl,summ,'<a href="insights.html">Insights</a> / '+cat,k)+('<main id="main"><section class="sec"><div class="wrap layout"><article class="art"><p class="dt"><span class="tagc">%s</span> Published %s &middot; Updated %s &middot; By %s</p>%s%s<p class="muted">General information only; not professional advice. Law and procedures change; verify current provisions or ask us before acting.</p><p><a class="btn gold" href="contact.html#enquiry">Ask us about this</a></p></article>'
      '<aside><div class="side"><h4>More insights</h4><ul>%s</ul></div></aside></div></section>%s</main>')%(cat,_AX.fmt(dt),_AX.fmt(_AX.UPDATED),e(_AX.AUTHOR_LABEL),''.join('<p>%s</p>'%x for x in paras),_AX.block(sid,e),rel,cta())
    write('insight-%s.html'%sid,head('insight-%s.html'%sid,ttl+' | MADIVA ARTHNITI ADVISORS LLP',summ,'<script type="application/ld+json">%s</script>'%ld)+header('insight-%s.html'%sid)+body+footer())

# ---------------- RESOURCES ----------------
cal=''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>'%r for r in CALENDAR)
por=''.join('<a class="hcard lnk" href="%s" target="_blank" rel="noopener"><h3>%s</h3><p>%s</p></a>'%(u,n,s) for n,u,s in PORTALS)
fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in FAQS)
def resl(cat): return ''.join('<li><a href="insight-%s.html">%s</a></li>'%(a[0],a[2]) for a in ARTICLES if a[1]==cat)
RES_HERO=('<section class="hero" style="--bg:url(%s)"><div class="wrap hero-in"><div class="hero-t"><p class="eyebrow">MADIVA ARTHNITI ADVISORS&trade; LLP</p><h1>Intelligence in Finance.<br><em>Excellence in Business.</em></h1>'
 '<p class="lead">Integrated Taxation, Accounting, Financial Reporting, Corporate Governance and Regulatory Compliance Solutions.</p>'
 '<div class="hero-b"><a class="btn gold" href="%s" target="_blank" rel="noopener">%s WhatsApp Enquiry</a><a class="btn ghost" href="services.html">Explore Our Expertise</a></div></div>'
 '<div class="hero-card"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP" width="120" height="120"><p class="hc-n">%s</p><ul><li>Tax and Regulatory Advisory</li><li>Financial Reporting and Analytics</li><li>Corporate Governance and Regulatory Compliance</li><li>Business Structuring and Growth</li></ul></div></div></section>')%(bgurl('hero',1800),WA,raw(WAI,18),C['name'])
body=RES_HERO+('<main id="main"><section class="sec" id="calendar"><div class="wrap"><h2>Compliance calendar</h2><p>A general guide to recurring obligations. Due dates vary by taxpayer and are extended or changed by the authorities. Always confirm on the official portal.</p><div class="tw"><table><thead><tr><th>Frequency</th><th>Obligation</th><th>General position</th></tr></thead><tbody>%s</tbody></table></div></div></section>'
 '<section class="sec alt" id="gst"><div class="wrap two"><div><h2>GST resources</h2><ul class="ticks">%s</ul><p><a class="btn navy sm" href="https://www.gst.gov.in/" target="_blank" rel="noopener">GST Portal</a></p></div><div><h2>Income tax resources</h2><ul class="ticks" id="income-tax">%s</ul><p><a class="btn navy sm" href="https://www.incometax.gov.in/" target="_blank" rel="noopener">Income Tax e-Filing</a></p></div></div></section>'
 '<section class="sec" id="mca"><div class="wrap"><h2>MCA resources</h2><ul class="ticks">%s</ul><p><a class="btn navy sm" href="https://www.mca.gov.in/" target="_blank" rel="noopener">MCA Portal</a></p></div></section>'
 '<section class="sec" id="ai-tools"><div class="wrap"><h2>AI assistants</h2><p>General-purpose AI assistants you can open in a new tab. You sign in with your own account on each service. This website does not connect to them and never sees your account, password or conversations. Do not enter confidential client information, PAN, Aadhaar, bank details or passwords into any AI tool, and verify every tax or legal answer against the official source or a qualified professional. Service names belong to their respective owners; no affiliation or endorsement is implied.</p><div class="qa-grid">%s</div></div></section>'
 '<section class="sec alt" id="faq"><div class="wrap"><h2>Frequently asked questions</h2>%s</div></section>%s</main>')%(cal,resl('GST Updates'),resl('Income Tax Updates'),resl('MCA and ROC Updates'),''.join(_pc(*x) for x in [('ChatGPT','Opens the official ChatGPT website (OpenAI)','https://chatgpt.com/','GP'),('Claude AI','Opens the official Claude website (Anthropic)','https://claude.ai/','Cl')]),fq,cta())
RES_WB='<a class="qa-card" href="west-bengal-taxation.html"><span class="qa-ic"><span class="qa-ab" aria-hidden="true">WB</span></span><span class="qa-t"><b>West Bengal Taxation &amp; State Revenue Compliance</b><small>Professional tax, State GST, GRIPS and official State tax resources in one place</small></span><span class="qa-go" aria-hidden="true">Open &rarr;</span></a>'+''.join(_pc(*x) for x in [
 ('Registration and Stamp Revenue','Directorate of Registration and Stamp Revenue, West Bengal','https://igr.wb.gov.in/','RS'),
 ('Registrar of Firms and Societies','West Bengal firms and societies services','https://registrarfsntc.wb.gov.in/firms/','RF'),
 ('West Bengal e-Services','Government of West Bengal online services directory','https://wb.gov.in/e-services.aspx','WB'),
 ('WBSEDCL','West Bengal State Electricity Distribution Company','https://www.wbsedcl.in/','WE'),
 ('CESC','CESC Limited, Kolkata electricity services','https://www.cesc.co.in/','CE'),
 ('Udyam Registration','MSME Udyam registration portal','https://udyamregistration.gov.in/','UD')])
RES_ST=''.join(_pc(*x) for x in [
 ('EPFO and ESIC: Official Government Resources','Provident fund and employee insurance portals with quick links','payroll-professional-tax.html#social-security','PF'),
 ('CBIC','Central Board of Indirect Taxes and Customs','https://www.cbic.gov.in/','CB'),
 ('Income Tax Department','Tax laws, rules, circulars and notifications','https://www.incometaxindia.gov.in/','TL'),
 ('DGFT','Directorate General of Foreign Trade','https://www.dgft.gov.in/','DG'),
 ('ICEGATE','Customs e-commerce gateway','https://www.icegate.gov.in/','IG'),
 ('ICAI UDIN Portal','Unique Document Identification Number portal of ICAI','https://udin.icai.org/','UI'),
 ('Income Tax e-Filing Portal','Taxpayer services on the e-filing portal','https://www.incometax.gov.in/iec/foportal/','EF'),
 ('GST Portal','Registration, returns, payments and notices','https://www.gst.gov.in/','GS'),
 ('TRACES','TDS and TCS services','https://traces.tdscpc.gov.in/','TR'),
 ('MCA','Company and LLP filings and records','https://www.mca.gov.in/content/mca/global/en/home.html','MC'),
 ('GeM','Government e-Marketplace','https://gem.gov.in/','GM')])
RES_BK=''.join(_pc(*x) for x in [
 ('HDFC Bank','Official website and net banking','https://www.hdfcbank.com/','HD'),
 ('State Bank of India','Official website of SBI','https://sbi.co.in/','SB'),
 ('Punjab National Bank','Official website of PNB','https://www.pnbindia.in/','PN')])
RES_GSTS=''.join(_pc(*x) for x in [
 ('GST News and Advisories','Latest GSTN advisories and releases','https://services.gst.gov.in/services/advisory/advisoryandreleases','NA'),
 ('GST Portal Sitemap','All GST Portal services in one list','https://services.gst.gov.in/services/sitemap','SM'),
 ('GST Registration','New registration application','https://reg.gst.gov.in/registration','RG'),
 ('Track Application Status','Track an ARN application','https://services.gst.gov.in/services/arnstatus','AS'),
 ('Create Challan','GST payment challan','https://payment.gst.gov.in/payment/','CH'),
 ('Track Payment Status','Check payment status','https://payment.gst.gov.in/payment/trackpayment','PS'),
 ('GST Law','Acts, rules, notifications and circulars','https://services.gst.gov.in/services/gstlaw/gstlawlist','GL'),
 ('GST Offline Tools','Returns offline tool downloads','https://www.gst.gov.in/download/returns','OT')])
import social_center as _SC
GOVSEC='<section class="sec alt" id="official-portals"><div class="wrap"><h2>Official portals: West Bengal and statutory</h2><p>Links to official government websites, opened in a new tab. You sign in with your own account on each site. This website never asks for, stores or sees your password, OTP or DSC PIN. MADIVA is not affiliated with these bodies; names belong to their respective owners.</p><h3>West Bengal and local services</h3><div class="qa-grid">'+RES_WB+'</div><h3>Statutory and central portals</h3><div class="qa-grid">'+RES_ST+'</div><h3>GST Portal services</h3><div class="qa-grid">'+RES_GSTS+'</div><h3>Banks</h3><div class="qa-grid">'+RES_BK+'</div><p class="qa-note">Bank links open the banks\' own official websites. Never share your net banking password, OTP or card details with anyone, including this website.</p></div></section>'
body=re.sub(r'<section class="sec[^"]*" id="(?:gst|mca|ai-tools)">.*?</section>','',body,flags=re.S)  # portal/resource cards now live in the Resource Centre
faqld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]})
write('resources.html',head('resources.html','Resources | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Compliance calendar, GST, income tax and MCA resources, government portals and FAQs from MADIVA ARTHNITI ADVISORS LLP.','<script type="application/ld+json">%s</script>'%faqld)+header('resources.html')+body+footer())

# ---------------- STATE TAX GUIDE ----------------
def _pt(x): return {'Levied':'<span class="tagc">Levied</span>'}.get(x,x)
rows=''.join('<tr><td data-label="State">%s</td><td data-label="GST code">%s</td><td data-label="Type">%s</td><td data-label="Professional tax">%s</td><td data-label="Notes">%s</td></tr>'%(n,c,t,_pt(pt),nt) for n,c,t,pt,nt in STATE_TABLE)
pts=''.join('<details><summary>%s</summary><p>%s</p></details>'%(a,b) for a,b in STATE_POINTS)
body=hero('State-wise Tax Guide','GST codes and state-level tax and compliance points for every state and union territory.','<a href="resources.html">Resources</a> / State-wise Tax Guide','resources')+('<main id="main"><section class="sec"><div class="wrap"><h2>GST state codes and professional tax</h2><p>All 28 states and 8 union territories. The GST code is the first two digits of a GSTIN. Professional tax status below comes from published secondary sources and is shown only as a guide. Slabs, rates and due dates change, so confirm with the state notification before relying on it.</p><div class="tw"><table><thead><tr><th>State / UT</th><th>GST code</th><th>Type</th><th>Professional tax</th><th>Notes</th></tr></thead><tbody>%s</tbody></table></div><p class="muted">Other GST codes: 97 Other Territory and 99 Centre Jurisdiction. Code 28 is the older Andhra Pradesh code.</p></div></section>'
 '<section class="sec alt"><div class="wrap"><h2>State-level points to check</h2>%s<p class="muted">General information only; not professional advice. Rates and procedures are set by each state and change by notification. Ask us to confirm the position for your state.</p></div></section>%s</main>')%(rows,pts,cta())
page('state-tax-guide.html','State-wise Tax Guide | MADIVA ARTHNITI ADVISORS LLP','GST state codes and state-level tax points, including professional tax, for all Indian states and union territories.','state-tax-guide.html',body)

# ---------------- TOOLS ----------------
GUIDES=[('GST','GST Portal','https://www.gst.gov.in/','Registration, GSTR-1 and GSTR-3B, ledgers, notices and refunds. Keep invoices, e-way bills and the 2B statement together for reconciliation.'),
('Income Tax','Income Tax e-Filing','https://www.incometax.gov.in/','Returns, AIS and Form 26AS, e-proceedings, notices and tax audit forms. Check AIS against books before filing.'),
('TDS and TCS','TRACES','https://www.tdscpc.gov.in/','Register with the TAN to download Form 16 and 16A, justification reports, and file corrections to TDS or TCS statements.'),
('Companies and LLPs','MCA Portal','https://www.mca.gov.in/','Annual filings, director KYC, charge filings and name approvals for companies and LLPs.')]
gd=''.join('<a class="hcard lnk" href="%s" target="_blank" rel="noopener"><h3>%s <small>%s</small></h3><p>%s</p></a>'%(u,n,k,t) for k,n,u,t in GUIDES)
body=hero('Tools and Quick Guides','A free GST calculator and quick guides to the GST, income tax and TRACES portals.','Tools','resources')+('<main id="main"><section class="sec"><div class="wrap two"><div><h2>GST calculator</h2><p>Work out GST on an amount, or the base value from a GST-inclusive price. For intra-state supplies the tax splits equally between CGST and SGST (or UTGST); for inter-state supplies it is all IGST.</p>'
 '<div class="form calc"><label>Amount (Rs)<input id="g-amt" inputmode="decimal" placeholder="e.g. 10000"></label><label>GST rate (%%)<input id="g-rate" inputmode="decimal" value="18"></label>'
 '<div class="chips" id="g-presets"><span data-r="5">5%%</span><span data-r="18">18%%</span><span data-r="40">40%%</span></div>'
 '<label>Amount is<select id="g-mode"><option value="ex">Exclusive of GST</option><option value="in">Inclusive of GST</option></select></label>'
 '<label>Supply<select id="g-sup"><option value="intra">Within the state (CGST + SGST)</option><option value="inter">Between states (IGST)</option></select></label></div></div>'
 '<div><h2>Result</h2><div class="tw"><table id="g-out"><tbody><tr><td>Taxable value</td><td id="o-base">-</td></tr><tr id="r-c"><td>CGST</td><td id="o-c">-</td></tr><tr id="r-s"><td>SGST / UTGST</td><td id="o-s">-</td></tr><tr id="r-i" hidden><td>IGST</td><td id="o-i">-</td></tr><tr><td><b>Total GST</b></td><td id="o-t"><b>-</b></td></tr><tr><td><b>Invoice total</b></td><td id="o-inv"><b>-</b></td></tr></tbody></table></div>'
 '<p class="muted">The rate for a supply depends on its HSN or SAC code and the notification in force. Check the current rate before invoicing. This calculator is a guide, not advice.</p></div></div></section>'
 '<section class="sec alt"><div class="wrap"><h2>Portal quick guides</h2><div class="hgrid">%s</div><p class="muted">Official government portals open in a new tab. We never ask for your portal password or OTP.</p></div></section>%s</main>')%(gd,cta())
body+='<script>(function(){var $=function(i){return document.getElementById(i)},f=function(n){return isFinite(n)?n.toLocaleString("en-IN",{minimumFractionDigits:2,maximumFractionDigits:2}):"-"};function run(){var a=parseFloat($("g-amt").value),r=parseFloat($("g-rate").value),inc=$("g-mode").value==="in",intra=$("g-sup").value==="intra";if(!(a>=0)||!(r>=0)){["base","c","s","i","t","inv"].forEach(function(k){$("o-"+k).textContent="-"});return}var b=inc?a*100/(100+r):a,t=b*r/100;$("o-base").textContent=f(b);$("o-t").textContent=f(t);$("o-inv").textContent=f(b+t);$("r-c").hidden=$("r-s").hidden=!intra;$("r-i").hidden=intra;$("o-c").textContent=$("o-s").textContent=f(t/2);$("o-i").textContent=f(t)}["g-amt","g-rate","g-mode","g-sup"].forEach(function(i){$(i).addEventListener("input",run);$(i).addEventListener("change",run)});document.querySelectorAll("#g-presets span").forEach(function(s){s.addEventListener("click",function(){$("g-rate").value=s.dataset.r;run()})});})();</script>'
page('tools.html','Tools and Quick Guides | MADIVA ARTHNITI ADVISORS LLP','Free GST calculator and quick guides to the GST, income tax, TRACES and MCA portals.','tools.html',body.replace('%%','%'))
__import__('toolkit').build_pages(page,hero,cta,OUT)
__import__('gstcentre_pages').build_pages(page,hero,cta,OUT)
__import__('acctpages').build_pages(page,hero,cta,OUT)
__import__('tdspages').build_pages(page,hero,cta,OUT)
__import__('taxpages').build_pages(page,hero,cta,OUT)
__import__('deppages').build_pages(page,hero,cta,OUT)
__import__('security').write_headers(OUT)

# ---------------- LEGAL ----------------
body=hero('Legal and Disclaimer','Disclaimer, privacy, accessibility and brand notices','Legal','about')+('<main id="main"><section class="sec"><div class="wrap narrow legal"><h2 id="disclaimer">Disclaimer</h2><p>%s</p><p>%s</p><h2 id="privacy">Privacy</h2><p>Details you send through the enquiry form, WhatsApp, email or phone are used to respond to your enquiry and to provide the service you ask for. Please do not send passwords, one-time codes, card or bank account numbers through this website or WhatsApp. Share identity or tax documents only after engagement and through the channel we confirm with you.</p><h2 id="accessibility">Accessibility</h2><p>We aim to keep this website readable on phones, tablets and computers, usable with a keyboard and clear in colour contrast. If you face difficulty using any page, write to <a href="mailto:%s">%s</a> or call %s and we will help.</p><h2 id="registration">Registration Details</h2><div class="tw"><table><tbody><tr><td>Legal entity</td><td>%s</td></tr><tr><td>Constitution</td><td>Limited Liability Partnership</td></tr><tr><td>LLPIN</td><td>%s</td></tr><tr><td>GSTIN</td><td>%s</td></tr><tr><td>Registered office</td><td>%s</td></tr></tbody></table></div><h2 id="brand">Brand and Trade Mark Information</h2><div class="tw"><table><tbody><tr><td>Brand name</td><td>MADIVA ARTHNITI ADVISORS&trade;</td></tr><tr><td>Short name</td><td>MADIVA</td></tr><tr><td>Legal entity</td><td>MADIVA ARTHNITI ADVISORS LLP</td></tr><tr><td>Trade mark owner</td><td>MADIVA ARTHNITI ADVISORS LLP</td></tr><tr><td>Trade mark class</td><td>Class 35</td></tr><tr><td>Registration status</td><td>Not registered. An application for registration is being pursued; the application number will be published here once issued.</td></tr></tbody></table></div><p>MADIVA ARTHNITI ADVISORS&trade; is the brand name used by the firm. The legal entity is %s. The &trade; symbol shows that the firm claims trade mark rights in the brand. It does not state that the mark is registered. The logo and brand name may not be copied, altered or used without written permission of the firm.</p><p>This website is not an official government website. References to government portals, notifications and forms are for information, with links to the official sources.</p></div></section></main>')%(e(DISCLAIMER),e(CCDISC),C['email'],C['email'],C['phone_disp'],C['name'],C['llpin'],C['gstin'],', '.join([C['addr1'],C['city']+' '+C['pin'],C['state']]),C['name'])
page('legal.html','Legal and Disclaimer | MADIVA ARTHNITI ADVISORS LLP','Disclaimer, privacy, accessibility and brand and trade mark notice of MADIVA ARTHNITI ADVISORS™.','legal.html',body)

# ---------------- PHASE A: STATUTORY PAYMENTS, TERMS, SECURITY, PRIVACY, DISCLAIMER, LEGAL LIBRARY, CERTIFICATIONS ----------------
def _ext(u,l): return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'%(u,l)
def _lpage(fn,title,intro,crumb,inner,desc):
    b=hero(title,intro,crumb,'about')+'<main id="main"><section class="sec"><div class="wrap narrow legal">'+inner+'</div></section>'+cta()+'</main>'
    page(fn,title+' | MADIVA ARTHNITI ADVISORS LLP',desc,fn,b)
_who='%s'%C['name']
SP=[('GST','GST Portal: Payment of tax (challan, PMT-06)','https://www.gst.gov.in/','Generate the challan from the Services menu, then pay through net banking, card, UPI or over the counter at an authorised bank. Match the payment to the correct head (IGST, CGST, SGST/UTGST, cess) and tax, interest, penalty or fee.'),
('Income tax','Income Tax e-Pay Tax','https://www.incometax.gov.in/','Pay advance tax, self-assessment tax, regular assessment tax and other dues using the e-Pay Tax service. Check the assessment year, the major and minor head and the type of payment before you submit.'),
('TDS and TCS','TRACES and e-Pay Tax','https://www.tdscpc.gov.in/','Deduction and collection of tax at source is deposited through a challan with the correct TAN, section and assessment year. Statements, correction statements and certificates are handled on TRACES.'),
('Companies and LLPs','MCA e-filing: fee payment','https://www.mca.gov.in/','Fees for company and LLP forms are paid when the form is filed. Additional fees apply to late filing. Keep the SRN and the payment receipt with the file.'),
('Provident fund','EPFO Employer Portal','https://unifiedportal-emp.epfindia.gov.in/','Monthly contribution is paid against the electronic challan-cum-return (ECR) through the employer portal.'),
('ESI','ESIC Employer Portal','https://www.esic.gov.in/','Monthly contribution is generated and paid through the ESIC employer portal.'),
('Professional tax (West Bengal)','West Bengal Professional Tax','https://professiontax.wb.gov.in/','Enrolment, return and payment for professional tax in West Bengal. Check the current return and payment dates on the portal.'),
('Customs and import duty','ICEGATE','https://www.icegate.gov.in/','Duty payment for imports and exports is made through ICEGATE or the authorised bank route.')]
inner=('<p>This page lists the official portals where statutory dues are paid, with a short note on what to check before paying. It does not state tax rates, interest rates or due dates, because these change by notification. Always confirm the current position on the official portal or with us.</p>'
 '<div class="hgrid">'+''.join('<a class="hcard lnk" href="%s" target="_blank" rel="noopener noreferrer"><h3>%s <small>%s</small></h3><p>%s</p></a>'%(u,n,k,t) for k,n,u,t in SP)+'</div>'
 '<h2>Before you pay</h2><p>Confirm the tax period, the registration number (GSTIN, PAN, TAN, CIN or LLPIN), the correct head of payment and the amount including any interest or fee. A payment made under a wrong head or period can be difficult to correct. Keep the challan and the bank confirmation with your records.</p>'
 '<h2>Due dates</h2><p>Due dates depend on the law, the form, the taxpayer category and extensions by notification. See our <a href="master-compliance-calendar.html">Compliance Calendar</a> for guidance and verify the date against the official notification before relying on it.</p>'
 '<h2>Our practice</h2><p>We never ask for your portal password or OTP. Payments are made by you or by an authorised representative through the official portal. Do not send card or bank account numbers through this website or WhatsApp.</p>'
 '<p class="muted">%s</p>')%e(CCDISC)
_lpage('statutory-payments.html','Statutory Payments','Official portals for paying GST, income tax, TDS, MCA, PF, ESI and other dues','Statutory Payments',inner,'Official portals and checks for paying GST, income tax, TDS and TCS, MCA fees, provident fund, ESI and professional tax.')

inner=('<p>These terms apply to your use of this website. By using it you accept them. If you do not accept them, please do not use the website.</p>'
 '<h2>About this website</h2><p>This website is operated by %s. It gives general information about our services and about tax and corporate compliance in India.</p>'
 '<h2>No professional advice</h2><p>The content is for general information only and is not professional advice. Taxes, filings and corporate compliance depend on the facts of each case and change by law and notification. Please take advice on your own facts before acting. Reading this website or contacting us through it does not by itself create an engagement. An engagement begins only when we confirm the scope and terms in writing.</p>'
 '<h2>Work reserved for professionals</h2><p>%s</p>'
 '<h2>Accuracy</h2><p>We take care to keep the information current but do not warrant that it is complete or free of error. Dates, rates, limits and procedures may have changed after the page was written. Links to government and other third-party websites are provided for convenience. We do not control those websites and are not responsible for their content.</p>'
 '<h2>Your use</h2><p>You agree not to misuse the website, attempt to gain unauthorised access, copy or scrape it in bulk, or send unlawful or harmful material through the enquiry form.</p>'
 '<h2>Intellectual property</h2><p>The text, design, logo and brand name are the property of the firm unless stated otherwise. See <a href="legal.html#brand">Brand and Trade Mark</a>. You may share a link to a page. You may not copy the content for commercial use without our written permission.</p>'
 '<h2>Limitation of liability</h2><p>To the extent permitted by law, we are not liable for any loss arising from reliance on the general information on this website.</p>'
 '<h2>Governing law</h2><p>These terms are governed by the laws of India. Courts at Kolkata, West Bengal have jurisdiction, subject to applicable law.</p>'
 '<h2>Changes and contact</h2><p>We may update these terms from time to time. The version on this page is the current one. Questions may be sent to <a href="mailto:%s">%s</a>.</p>')%(_who,e(DISCLAIMER),C['email'],C['email'])
_lpage('terms.html','Terms of Use','Terms for using this website','Terms of Use',inner,'Terms of use of the website of MADIVA ARTHNITI ADVISORS LLP, covering the tools, content and information provided on the site.')

inner=('<p>This statement describes the practical steps we take to protect information. It is a statement of practice for a small professional firm, not a certification.</p>'
 '<h2>This website</h2><p>The website is a static site served over HTTPS. It has no client login, no database and no stored client data. The enquiry form sends only what you type to us. Please do not enter PAN, Aadhaar, passwords, one-time codes or bank details in it.</p>'
 '<h2>Our practices</h2><ul><li>We never ask for your portal password or OTP.</li><li>Client documents are collected only after engagement, through a channel we confirm with you.</li><li>Documents are used only for the work you have asked us to do.</li><li>Access to client files is limited to the persons working on the matter.</li><li>Devices and email accounts used for client work are protected by passwords and, where available, two-step verification.</li></ul>'
 '<h2>If you receive a suspicious message</h2><p>Fraudsters sometimes copy the names of tax professionals. If you receive a message in our name that asks for a password, an OTP or a payment to an unknown account, do not respond. Confirm with us on the phone number or email shown on the <a href="contact.html">Contact</a> page.</p>'
 '<h2>Reporting a concern</h2><p>If you notice an error or believe information has been exposed, write to <a href="mailto:%s">%s</a> and we will look into it promptly.</p>'
 '<p class="muted">We do not currently hold ISO 27001 or any other information security certification and make no such claim.</p>')%(C['email'],C['email'])
_lpage('information-security.html','Information Security','How we protect your information','Information Security',inner,'Information security practices of MADIVA ARTHNITI ADVISORS LLP and how client information and data are protected.')

inner=('<p>%s is the controller of the personal information collected through this website.</p>'
 '<h2>What we collect</h2><p>Only what you give us: your name, mobile number, email address and message when you use the enquiry form, WhatsApp, email or phone. The website does not run advertising trackers. It does not ask you to create an account.</p>'
 '<h2>How we use it</h2><p>We use it to reply to your enquiry and, if you engage us, to provide the service. We do not sell your information.</p>'
 '<h2>Sharing</h2><p>We share information only where needed to do the work you ask for (for example, filing with a government portal), where the law requires, or with service providers who help us run the website or the enquiry form, such as a form-delivery or messaging service you choose to use.</p>'
 '<h2>Keeping and deleting</h2><p>We keep information for as long as needed for the purpose and for the period that law or professional practice requires. You may ask us to correct or delete your enquiry details, subject to those requirements.</p>'
 '<h2>Your rights</h2><p>You may ask what we hold about you, ask for corrections, withdraw consent where we rely on it, or raise a complaint. Write to <a href="mailto:%s">%s</a>. This notice is intended to be read with the Digital Personal Data Protection Act, 2023 and its rules as they come into force. Which provisions apply depends on the date of commencement notified by the Government.</p>'
 '<h2>Please do not send</h2><p>Passwords, one-time codes, card numbers or bank account numbers.</p>'
 '<p class="muted">See also <a href="information-security.html">Information Security</a> and <a href="terms.html">Terms of Use</a>.</p>')%(_who,C['email'],C['email'])
_lpage('privacy.html','Privacy Policy','How we handle personal information','Privacy',inner,'Privacy policy of MADIVA ARTHNITI ADVISORS LLP: how personal information is collected, used and protected on this website.')

# ---- MADIVA office network: branch pages (Kolkata, Bengaluru). Only verified details are shown. ----
def _office_page(fn,name,city,state,title,desc,intro,rows,schema=None,note=''):
    tbl=''.join('<tr><td>%s</td><td>%s</td></tr>'%r for r in rows)
    inner=('<h2>Office details</h2><div class="tw"><table><tbody>%s</tbody></table></div>%s'
      '<p style="margin-top:22px"><a class="btn" href="contact.html">Contact MADIVA</a> &nbsp; <a class="btn" href="index.html#office-network">All offices</a> &nbsp; <a href="index.html">Back to the main website</a></p>')%(tbl,('<p>%s</p>'%note if note else ''))
    ld=('<script type="application/ld+json">%s</script>'%json.dumps(schema)) if schema else ''
    b=hero(name,intro,'<a href="index.html#office-network">Office Network</a> / '+name,'about')+'<main id="main"><section class="sec"><div class="wrap narrow legal">'+inner+'</div></section>'+cta()+'</main>'
    page(fn,title,desc,fn,b,ld)
_office_page('kolkata-office.html','Kolkata Office','Kolkata','West Bengal','MADIVA Kolkata Office | Tax & Regulatory Advisory',
 'MADIVA Kolkata Office, West Bengal: Central Office for taxation, GST, accounting, ROC and compliance advisory. Call +91 90512 34504 or email info@madiva.in.',
 'Central Office, Kolkata, West Bengal',
 [('Office','Kolkata - Central Office (CO)'),('Location','Kolkata - 700154, West Bengal'),('Phone','<a href="tel:+919051234504">+91 90512 34504</a>'),('Email','<a href="mailto:info@madiva.in">info@madiva.in</a>'),('Services','Accounts, Taxation, Audit, ROC and Compliance Advisory')],
 schema={"@context":"https://schema.org","@type":"ProfessionalService","@id":SITE_URL+"/kolkata-office.html#office","name":"MADIVA Kolkata Office","parentOrganization":{"@id":SITE_URL+"/#organization"},"url":SITE_URL+"/kolkata-office.html","telephone":"+919051234504","email":"info@madiva.in","address":{"@type":"PostalAddress","addressLocality":"Kolkata","postalCode":"700154","addressRegion":"West Bengal","addressCountry":"IN"}})
_office_page('bengaluru-office.html','Bengaluru Office','Bengaluru','Karnataka','MADIVA Bengaluru Office | Tax & Regulatory Advisory',
 'MADIVA Bengaluru Office, Karnataka: part of the MADIVA office network. Contact Mrs. Priyanka Jha on +91 76058 45880 or info@madiva.in.',
 'Bengaluru, Karnataka',
 [('Office','Bengaluru Office'),('Location','Bengaluru, Karnataka'),('Contact person','Mrs. Priyanka Jha'),('Phone','<a href="tel:+917605845880">+91 76058 45880</a>'),('Email','<a href="mailto:info@madiva.in">info@madiva.in</a>')],
 note='The street address of the Bengaluru office will be published here once confirmed.')

inner=('<p>%s</p><p>%s</p><h2>Professional capacity</h2><p>Services reserved by law for practising Chartered Accountants, Company Secretaries or other regulated professionals are carried out by independent practising professionals engaged for that purpose. The firm does not hold out otherwise.</p>'
 '<h2>Government portals</h2><p>This website is not an official government website. We are not affiliated with any government department. References to portals, notifications and forms are for information, with links to the official sources.</p>'
 '<h2>Third-party links</h2><p>Links to outside websites are for convenience. We do not control or endorse their content.</p>'
 '<p class="muted">See also <a href="terms.html">Terms of Use</a> and <a href="privacy.html">Privacy Policy</a>.</p>')%(e(DISCLAIMER),e(CCDISC))
_lpage('disclaimer.html','Disclaimer','Please read before relying on this website','Disclaimer',inner,'Disclaimer for the MADIVA ARTHNITI ADVISORS LLP website: the information is general and should not replace professional advice.')

LIB=[('Income-tax Act and Rules','Income Tax Department','https://www.incometax.gov.in/iec/foportal/','Acts, rules, notifications and circulars published by the Department.'),
('Central Board of Direct Taxes','CBDT','https://incometaxindia.gov.in/','Circulars, notifications and press releases on direct taxes.'),
('GST Acts, Rules and notifications','GST Council and CBIC','https://www.cbic.gov.in/','CGST and IGST Acts, rules, notifications, circulars and orders.'),
('GST portal: Law','GSTN','https://www.gst.gov.in/','Acts, rules, notifications, forms and return filing instructions.'),
('Companies Act, 2013 and Rules','Ministry of Corporate Affairs','https://www.mca.gov.in/','Acts, rules, notifications, circulars and forms for companies.'),
('Limited Liability Partnership Act, 2008 and Rules','Ministry of Corporate Affairs','https://www.mca.gov.in/','LLP Act, rules, notifications and forms.'),
('Legislative texts of Central Acts','India Code, Legislative Department','https://www.indiacode.nic.in/','Consolidated text of Central Acts with amendments.'),
('Gazette of India','Department of Publications','https://egazette.gov.in/','Authentic notifications published in the Gazette.'),
('SEBI regulations and circulars','SEBI','https://www.sebi.gov.in/','Regulations, circulars and orders for securities markets.'),
('RBI notifications','Reserve Bank of India','https://www.rbi.org.in/','FEMA notifications, master directions and circulars.'),
('Customs and DGFT','CBIC and DGFT','https://www.dgft.gov.in/','Foreign trade policy, notifications and public notices.'),
('EPFO and ESIC','EPFO and ESIC','https://www.epfindia.gov.in/','Acts, schemes, circulars and employer instructions.'),
('West Bengal professional tax and state laws','Government of West Bengal','https://professiontax.wb.gov.in/','State notifications and procedures.')]
rows=''.join('<tr><td data-label="Subject">%s</td><td data-label="Issuing authority">%s</td><td data-label="What you will find">%s</td><td data-label="Official source">%s</td></tr>'%(a,b,d,_ext(u,'Open')) for a,b,u,d in LIB)
inner=('<p>This is a directory of official sources for the laws, rules, notifications and circulars we work with. We link only to the issuing authority or to the Government\'s own publication sites. We do not copy the text, so you always see the current, authentic version.</p>'
 '<div class="tw"><table><thead><tr><th>Subject</th><th>Issuing authority</th><th>What you will find</th><th>Official source</th></tr></thead><tbody>'+rows+'</tbody></table></div>'
 '<h2>How to use it</h2><p>Check the date of the notification, its effective date and whether it has been amended or superseded. Where a law has been re-enacted or replaced, read the transitional provisions as well. Verify the position on the official source before relying on any summary, including ours.</p>'
 '<p class="muted">Each item is a link to the official site. We have not recorded publication or effective dates here because they differ for every document and change with amendments.</p>')
_lpage('legal-library.html','Legal Library','Official sources for tax, company and commercial laws','Legal Library',inner,'Directory of official sources for income tax, GST, company, LLP, customs and labour laws and notifications.')

inner=('<p>This page is for registrations, memberships and certifications held by the firm, supported by a certificate or an entry on an official register. Only items we can document are shown here.</p>'
 '<div class="card"><h2>Current status</h2><p>No certification is displayed at present. We do not claim ISO or other certification. Our registrations and legal identity are shown on the <a href="profile.html">Company Profile</a>.</p></div>'
 '<h2>How entries are added</h2><p>An entry is added only after we hold the certificate or the registration letter, and it shows the issuing body, the scope, the number or a link to the register entry, and the validity dates.</p>'
 '<p class="muted">If you would like to verify any claim made on this website, write to <a href="mailto:%s">%s</a>.</p>')%(C['email'],C['email'])
_lpage('certifications.html','Certifications and Registrations','Verified credentials of the firm','Certifications',inner,'Certifications and registrations of MADIVA ARTHNITI ADVISORS LLP, a tax, GST and compliance advisory firm in Kolkata.')


# ---------------- RESOURCE CENTRE ----------------
_rc=('<main id="main"><section class="rc"><div class="rc-w" id="rc-root"><div class="rc-bar" role="search"><input id="rc-q" type="search" placeholder="Search by portal, department, service or authority" aria-label="Search resources" autocomplete="off">'
 '<select id="rc-dept" aria-label="Filter by department"></select>'
 '<select id="rc-auth" aria-label="Filter by type"><option value="">All types</option><option value="central">Central Government</option><option value="state">State Government</option><option value="professional">Professional Body</option><option value="private">Private Platform</option></select>'
 '<select id="rc-view" aria-label="Show"><option value="">All resources</option><option value="recent">Recently added</option><option value="freq">Frequently opened by you</option></select></div>'
 '<p class="sub" id="rc-count" role="status" aria-live="polite" style="margin:0 0 14px;color:#6b7280;font-size:13px"></p>'
 '<div class="rc-lay"><nav class="rc-nav" aria-label="Resource departments"></nav><div class="rc-out"></div></div>'
     '<section class="rc-static" aria-labelledby="rcs-h" style="margin:28px 0 8px"><h2 id="rcs-h" style="font-size:20px;margin:0 0 10px">Key official portals</h2><p style="margin:0 0 10px">The directory above lists government departments, statutory platforms and professional resources. The main portals used for tax and compliance work are listed here for quick access.</p><ul style="margin:0 0 12px;padding-left:20px;line-height:1.7">'
     '<li><a href="https://www.incometax.gov.in/" target="_blank" rel="noopener noreferrer">Income Tax Department e-filing portal</a>: returns, tax payments, notices and the annual tax statement.</li>'
     '<li><a href="https://www.gst.gov.in/" target="_blank" rel="noopener noreferrer">GST Portal</a>: registration, return filing, ledgers and notices.</li>'
     '<li><a href="https://www.mca.gov.in/" target="_blank" rel="noopener noreferrer">Ministry of Corporate Affairs (MCA)</a>: company and LLP filings and public records.</li>'
     '<li><a href="https://www.tdscpc.gov.in/" target="_blank" rel="noopener noreferrer">TRACES (TDS Centralised Processing Cell)</a>: TDS statements, corrections and certificates.</li>'
     '<li><a href="https://www.epfindia.gov.in/" target="_blank" rel="noopener noreferrer">Employees Provident Fund Organisation (EPFO)</a> and <a href="https://www.esic.gov.in/" target="_blank" rel="noopener noreferrer">Employees State Insurance Corporation (ESIC)</a>: payroll-linked statutory compliance.</li></ul>'
     '<p style="margin:0">Need help with a filing? See our <a href="services.html">tax, GST, TDS, ROC and accounting services</a> or the <a href="master-compliance-calendar.html">Statutory Compliance Calendar</a>.</p></section>'
 '<p class="rc-note">Links open the official websites or platforms in a new tab. Items marked <b>Official Government Portal</b> are government websites; items marked <b>Private Platform</b> are commercial services and are not government portals. A resource shows a Verified date only after an administrator has checked its destination. MADIVA ARTHNITI ADVISORS&trade; LLP is not part of, or endorsed by, any government body or listed organisation; names and logos belong to their owners. No password, OTP or account detail is requested or stored by this website.</p></div></section></main>'
 '<script src="assets/resource-data.js?v=20261234"></script><script src="assets/resource-embed.js?v=20261228"></script><script src="assets/resource-centre.js?v=20261228" defer></script>')
page('resource-centre.html','Resource Centre | MADIVA ARTHNITI ADVISORS LLP, Kolkata','MADIVA Resource and Government Portal Centre: official government departments, statutory compliance platforms, professional tools and financial institutions in one searchable directory.','resource-centre.html',rc_hero(hero('MADIVA RESOURCE & GOVERNMENT PORTAL CENTRE','Your centralised gateway to official government departments, statutory compliance platforms, professional tools, financial institutions and essential business resources.','Resource Centre','about'))+_rc)

# ---------------- COMPANY SEARCH (open data) ----------------
import company_search as _cs
_csld='<script type="application/ld+json">%s</script>'%json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"MADIVA Company Search","url":SITE_URL+"/company-search.html","applicationCategory":"BusinessApplication","operatingSystem":"Any","description":"Search Indian companies by name or CIN using Government open data.","provider":{"@type":"Organization","name":"MADIVA ARTHNITI ADVISORS LLP"}})
page('company-search.html','Company Search by Name or CIN | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Search Indian companies by name or CIN on MADIVA using Government open data (MCA company master, data.gov.in). Free, no login. West Bengal first.','resource-centre.html',hero('Company Search','Find a company by name or CIN using Government open data, without leaving MADIVA. No login needed.','Company Search','resource')+_cs.build(),_csld)

# ---------------- CONTACT ----------------
box=lambda i,id_,lbl,val,href,ext='': '<a id="%s" href="%s"%s>%s<span><small>%s</small>%s</span></a>'%(id_,href,ext,raw(i),lbl,val)
sbox=lambda i,id_,lbl,val,href,ext='': '<a id="%s" href="%s"%s>%s<span><small>%s</small>%s</span></a>'%(id_,href,ext,i,lbl,val)
body=hero('Contact Us','Call, message or send an enquiry. We reply during office hours.','Contact Us','contact')+('<main id="main"><section class="sec"><div class="wrap two"><div><div class="cbox">%s%s%s%s%s%s%s%s</div>%s</div>'
 '<form id="enq" class="form" novalidate><span id="enquiry" class="anchor"></span><h2>Send an enquiry</h2><p class="muted">Do not enter PAN, Aadhaar, passwords or bank details here. Your enquiry reaches us by email through a free form service, or opens in WhatsApp for you to send.</p>'
 '<label>Name<input name="name" required maxlength="80" autocomplete="name"></label><label>Mobile<input name="phone" required inputmode="tel" maxlength="15" autocomplete="tel" placeholder="10-digit mobile"></label>'
 '<label>Email (optional)<input name="email" type="email" maxlength="100" autocomplete="email"></label>'
 '<label>Service<select name="service"><option>General enquiry</option>%s</select></label><label>Message<textarea name="message" required rows="4" maxlength="1000"></textarea></label>'
 '<input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn gold" type="submit">Send enquiry</button><p id="fmsg" role="status" class="fmsg"></p></form></div></section>'
 '<section class="sec alt" id="map"><div class="wrap"><h2>Find us</h2><div class="map"><iframe title="Map" src="%s" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p><a class="btn navy sm" href="%s" target="_blank" rel="noopener">Open in Google Maps</a></p><p class="muted">%s</p></div></section></main>')%(
 box(PHI,'phone','Phone',C['phone_disp'],'tel:+91'+C['phone']),box(PHI,'care','Customer Care','+91 90512 34504','tel:+919051234504'),box(WAI,'whatsapp','WhatsApp','Chat on WhatsApp',WA,' target="_blank" rel="noopener"'),box(MLI,'email','Email',C['email'],'mailto:'+C['email']),box(PIN,'address','Office address',e(C['addr']),MAP,' target="_blank" rel="noopener"'),sbox(ICON['Facebook'],'facebook','Facebook','MADIVA on Facebook','https://www.facebook.com/profile.php?id=61597587336312',' target="_blank" rel="noopener noreferrer"'),sbox(ICON['Instagram'],'instagram','Instagram','@madiva00','https://www.instagram.com/madiva00/',' target="_blank" rel="noopener noreferrer"'),sbox(ICON['LinkedIn'],'linkedin','LinkedIn','MADIVA on LinkedIn','https://www.linkedin.com/company/145581775/',' target="_blank" rel="noopener noreferrer"'),
 ('<p class="muted">Office hours: %s</p>'%C['hours'] if not C['hours'].startswith('[') else ''),''.join('<option>%s</option>'%l for f,l,k,s in SERVICE_AZ),MAPEMBED,MAP,e(C['addr']))
import directory
body=body.replace('<main id="main">','<main id="main">'+directory.build(C,WA,e),1)
body=body.replace('</main>',HOME_ACCESS+'</main>',1)
page('contact.html','Contact Us | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Contact MADIVA ARTHNITI ADVISORS LLP, Boral, Kolkata. Call, WhatsApp, email or send an enquiry.','contact.html',body)

# ---------------- CLIENT PORTAL PAGES (Supabase-backed; scripts in assets/admin.js + assets/portal.js) ----------------
PCSS=('<style>.pform{max-width:520px;margin:0 auto;background:#fff;border:1px solid #e5dcc3;border-top:4px solid #B8892B;border-radius:10px;padding:22px}.pform label{display:block;font-weight:600;font-size:14px;margin:14px 0 4px}.pform input,.pform select,.pform textarea{width:100%;padding:11px;border:1px solid #b9b2a0;border-radius:6px;font-size:16px;font-family:inherit}'
 '.pform .chk{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:13px}.pform .chk input{width:auto;margin-top:3px}.ferr{display:none;color:#a11d1d;font-size:13px;margin-top:4px}.fhelp{font-size:12.5px;color:#5c667a;margin-top:4px}.pw{position:relative}.pw input{padding-right:70px}.pwt{position:absolute;right:6px;top:50%;transform:translateY(-50%);margin:0;background:none;border:0;color:#7a5a12;font-weight:700;font-size:13px;cursor:pointer;padding:8px}.pform input[aria-invalid=true]{border-color:#a11d1d}.pmsg{margin-top:14px;padding:10px 12px;border-radius:6px;font-size:14px;display:none}.pmsg.err{display:block;background:#fde8e8;color:#7a1c1c}.pmsg.ok{display:block;background:#e6f4ea;color:#17562b}'
 '.pb{display:inline-block;padding:2px 8px;border-radius:99px;font-size:12px;font-weight:600;background:#eef0f4;color:#334}.pb-verified,.pl-verified{background:#e6f4ea;color:#17562b}.pb-unchecked,.pl-unchecked{background:#f1efe6;color:#5b5438}.pb-redirected,.pl-redirected{background:#fff4d6;color:#6b4e00}.pb-unavailable,.pl-unavailable{background:#fde8e8;color:#7a1c1c}.pb-login_required,.pl-login_required{background:#e8eefb;color:#1d3a7a}'
 '.pbtn,.lbtn{display:inline-block;margin:4px 6px 4px 0;padding:9px 14px;border-radius:6px;background:#0E1F3D;color:#fff;text-decoration:none;font-size:14px;border:0;cursor:pointer;font-family:inherit}.pbtn.dis,.lbtn.dis{background:#c9c9c9;color:#555;cursor:not-allowed}.lbtn.gold{background:#B8892B}.exi{width:12px;height:12px;vertical-align:-1px;margin-left:4px}'
 '.ptw{overflow-x:auto}.pt{width:100%;border-collapse:collapse;font-size:14px}.pt th,.pt td{padding:8px;border-bottom:1px solid #eee;text-align:left;vertical-align:top}.ptiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:12px 0}.ptiles>div{background:#fff;border:1px solid #e5dcc3;border-radius:8px;padding:14px}'
 '.dwrap{display:grid;grid-template-columns:220px 1fr;gap:18px;align-items:start}#dnav{display:flex;flex-direction:column;gap:6px}#dnav button{text-align:left;padding:10px 12px;border:1px solid #e5dcc3;background:#fff;border-radius:6px;cursor:pointer;font-size:14px;font-family:inherit}#dnav button.on{background:#0E1F3D;color:#fff}@media(max-width:760px){.dwrap{grid-template-columns:1fr}#dnav{flex-direction:row;flex-wrap:wrap}}'
 '.lcard{background:#fff;border:1px solid #e5dcc3;border-radius:8px;padding:14px;margin:10px 0}.lcard h3{margin:0 0 4px;font-size:16px}.ltag{display:inline-block;font-size:11px;padding:1px 7px;border-radius:99px;background:#eef0f4;margin-right:6px}.lins{background:#faf7ec;border-left:3px solid #B8892B;padding:8px 10px;margin:8px 0;font-size:13px}.lurl{font-size:12px;color:#555;word-break:break-all}.ppre{white-space:pre-wrap;font-family:inherit}.ptab{border-collapse:collapse;width:100%;max-width:640px;background:#fff;border:1px solid #e5dcc3}.ptab th{text-align:left;width:38%;background:#faf7ec;font-weight:600;font-size:13px;padding:8px 10px;border-bottom:1px solid #eee6cf}.ptab td{padding:8px 10px;border-bottom:1px solid #eee6cf;font-size:14px;word-break:break-word}.pnote{background:#faf7ec;border-left:3px solid #B8892B;padding:10px 12px;margin:10px 0;max-width:640px}.pmodal{position:fixed;inset:0;background:rgba(14,29,54,.6);display:flex;align-items:center;justify-content:center;z-index:9999;padding:16px}.pmbox{background:#fff;border-top:4px solid #B8892B;border-radius:8px;max-width:520px;width:100%;padding:22px;box-shadow:0 10px 40px rgba(0,0,0,.3)}.pmbox h2{margin:0 0 10px;color:#0E1D36;font-size:20px}.pver{display:inline-block;background:#e7f5ec;border:1px solid #2f8f4e;color:#17562b;border-radius:8px;padding:10px 16px;margin:6px 0 12px}.ptick{display:inline-block;width:22px;height:22px;line-height:22px;text-align:center;border-radius:50%;background:#2f8f4e;color:#fff;font-weight:700;margin-right:6px}.pbadge{display:inline-block;background:#fff3d6;color:#7a5200;border:1px solid #e6c97a;border-radius:99px;padding:1px 9px;font-size:12px}.pck{font-size:13px}.lh{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:10px 0}.lh input,.lh select{padding:9px;border:1px solid #b9b2a0;border-radius:6px;font-size:15px}</style>')
NOIDX='<meta name="robots" content="noindex,nofollow">'
def portal_page(fn,title,desc,h1,intro,inner,pagekey,noindex=True):
    b=hero(h1,intro,h1,'about')+'<main id="main"><section class="sec"><div class="wrap"><div id="pg" data-page="%s">%s</div></div></section></main><script src="assets/config.js"></script><script src="assets/admin.js?v=20261214"></script><script src="assets/captcha.js?v=1"></script><script src="assets/service-config.js?v=1"></script><script src="assets/portal.js?v=20261221"></script>'%(pagekey,inner)
    page(fn,title,desc,fn,b,(NOIDX if noindex else '')+PCSS)
PRIV='<p class="muted" style="font-size:13px">By registering you accept our <a href="privacy.html">Privacy &amp; Data Protection notice</a>. Authorised MADIVA personnel may access your information for legitimate professional and administrative purposes. Do not share passwords, OTPs or DSC PINs with us.</p>'
portal_page('client-signup.html','Client Registration | MADIVA ARTHNITI ADVISORS','Register for the MADIVA client portal. Email verification is required. No passwords, OTPs or DSC PINs are collected by this form.','Client Registration','Create a client account. We verify your email first; your business profile is reviewed by MADIVA before it is linked to a client record.',
 '<form id="sf" class="pform" novalidate><label for="sn">Full name</label><input id="sn" autocomplete="name" maxlength="80" required><div id="en" class="ferr" role="alert"></div><label for="se">Email address</label><input id="se" type="email" autocomplete="email" maxlength="100" required><div id="ee" class="ferr" role="alert"></div><label for="sm">Mobile number (optional, 10-digit Indian number)</label><input id="sm" inputmode="tel" autocomplete="tel" maxlength="15"><div class="fhelp" id="smh">Optional contact information.</div><div id="em" class="ferr" role="alert"></div>'
 '<label for="sp">Password (at least 10 characters)</label><div class="pw"><input id="sp" type="password" autocomplete="new-password" minlength="10" required><button type="button" id="tp1" class="pwt" aria-pressed="false" aria-label="Show or hide password">Show</button></div><div id="ep" class="ferr" role="alert"></div>'
 '<label for="sp2">Confirm password</label><div class="pw"><input id="sp2" type="password" autocomplete="new-password" minlength="10" required><button type="button" id="tp2" class="pwt" aria-pressed="false" aria-label="Show or hide confirm password">Show</button></div><div id="ep2" class="ferr" role="alert"></div>'
 '<label class="chk"><input id="sc" type="checkbox"> <span>I have read the privacy notice and consent to MADIVA storing these details to manage my client account.</span></label><div id="ec" class="ferr" role="alert"></div><button id="sb" class="btn gold" type="submit">Create Account</button><div id="sg" class="pmsg" role="status" aria-live="polite"></div></form>'
 '<div id="sd" class="pform" style="display:none"><h2 style="margin-top:0">Check your email</h2><p id="sdm"></p><p>Email verification is required before you can sign in.</p><button id="rs" class="btn" type="button" disabled>Resend verification email</button><div id="sr" class="pmsg" role="status" aria-live="polite"></div><p style="margin-top:14px"><a class="btn gold" href="client-login.html">Go to Client Login</a></p></div>'+PRIV+'<p style="text-align:center">Already registered? <a href="client-login.html">Client login</a></p>','signup')
portal_page('client-login.html','Client Login | MADIVA ARTHNITI ADVISORS','Sign in to the MADIVA client portal.','Client Login','Sign in with the email you verified at registration.',
 '<form id="lf" class="pform" novalidate><label for="le">Email</label><input id="le" type="email" autocomplete="username" required><label for="lp">Password</label><input id="lp" type="password" autocomplete="current-password" required><div id="lcap"></div><button id="lb" class="btn gold" type="submit">Sign in</button> <a id="lr" href="#" style="margin-left:12px">Forgot password?</a><div id="lg" class="pmsg" role="status"></div></form><p style="text-align:center">New client? <a href="client-signup.html">Register here</a>. Staff? <a href="admin/login.html" rel="nofollow">Staff &amp; Admin Login</a></p>','login')
CDASH_CSS=('.ccat{background:#fff;border:1px solid #e5dcc3;border-radius:8px;margin:12px 0;padding:0 14px}.ccat summary{cursor:pointer;padding:12px 0;font-size:16px;color:#0E1F3D}.ccat[open] summary{border-bottom:1px solid #eee;margin-bottom:8px}:root{--navy:#0E1F3D;--gold:#B8892B;--ivory:#FBF7EC;--ink:#1b2438}*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--ivory);color:var(--ink);min-height:100vh;display:block}'
 'header{background:var(--navy);padding:14px 16px;display:flex;align-items:center;gap:12px}header img{width:44px;height:44px;border-radius:50%}header b{color:#fff;font-size:15px;letter-spacing:.04em}header span{color:var(--gold);font-size:12px;display:block}'
 'h1{font-size:21px;margin:0 0 8px;color:var(--navy)}h2,h3{color:var(--navy)}p{line-height:1.5;font-size:14px}a{color:#7a5a12}label{display:block;font-size:13px;font-weight:600;margin:14px 0 4px}'
 'input,select,textarea{width:100%;max-width:520px;padding:11px;border:1px solid #b9b2a0;border-radius:6px;font-size:16px;font-family:inherit}'
 'button,.btn{display:inline-block;margin-top:14px;background:var(--navy);color:#fff;border:0;border-radius:6px;padding:12px 18px;font-size:15px;cursor:pointer;text-decoration:none;font-family:inherit}button:disabled{opacity:.5;cursor:not-allowed}'
 '.muted,.note{font-size:12.5px;color:#555}table{width:100%;border-collapse:collapse;font-size:14px;margin-top:10px;background:#fff}td,th{padding:8px;border-bottom:1px solid #eee;text-align:left;vertical-align:top}th{background:#f6efd9}'
 '.shell{display:flex;min-height:calc(100vh - 74px)}.side{width:230px;background:#fff;border-right:1px solid #e5dcc3;padding:12px 0;flex:none}'
 '.side h5{margin:14px 16px 4px;font-size:11px;letter-spacing:.08em;color:#7a5a12;text-transform:uppercase}.side a{display:block;padding:8px 16px;font-size:14px;color:#1b2438;text-decoration:none;border-left:3px solid transparent}'
 '.side a:hover{background:#f6efd9}.side a.on{border-left-color:#B8892B;background:#f6efd9;font-weight:600}.content{flex:1;padding:20px;min-width:0}.top{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}.top button{margin:0}'
 '.menubtn{display:none;margin:0;padding:8px 12px}#dnav.side{display:block}@media(max-width:760px){.menubtn{display:inline-block}#dnav.side{display:none;position:absolute;z-index:5;box-shadow:0 4px 14px #0003}#dnav.side.open{display:block}.content{padding:14px}}'
 '.ptiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:12px 0}.ptiles>div,.ptiles .pt{background:#fff;border:1px solid #e5dcc3;border-top:3px solid #B8892B;border-radius:6px;padding:12px;width:auto}.ptiles b{font-size:22px;color:#0E1F3D;display:block}.ptiles span{font-size:12px;color:#555}'
 '.cform input,.cform select,.cform textarea{max-width:520px}footer.cf{text-align:center;font-size:12px;color:#666;padding:14px}')
_cd=('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><link rel="icon" href="https://madiva.in/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="https://madiva.in/assets/favicon.png"><link rel="icon" type="image/png" sizes="48x48" href="https://madiva.in/assets/favicon-48.png"><title>Client Dashboard | MADIVA ARTHNITI ADVISORS</title>'
 +PCSS+'<style>'+CDASH_CSS+'</style></head><body><header><img src="assets/logo.png" alt=""><div><b>MADIVA ARTHNITI ADVISORS LLP</b><span>Client Portal</span></div></header>'
 '<div class="shell"><nav class="side" id="dnav" aria-label="Client menu"></nav><div class="content"><div class="top"><button class="menubtn" id="mb" type="button">Menu</button><span id="dwho" class="note"></span><button id="dlo" type="button">Sign out</button></div>'
 '<div id="pg" data-page="dash"><div id="dout">Loading...</div></div></div></div><footer class="cf">MADIVA ARTHNITI ADVISORS LLP. Confidential client area. Never share passwords, OTPs or DSC PINs.</footer>'
 '<script src="assets/config.js"></script><script src="assets/admin.js?v=20261214"></script><script src="assets/captcha.js?v=1"></script><script src="assets/service-config.js?v=1"></script><script src="assets/portal.js?v=20261221"></script></body></html>')
open(OUT+'/client-dashboard.html','w').write(_cd)
CPCSS=('<style>.cp-wrap{background:#FFFDF8}.cp-g{display:grid;grid-template-columns:1fr 1fr;gap:28px;max-width:960px;margin:0 auto}.cp-c{position:relative;display:flex;flex-direction:column;background:#fff;border:1px solid #e5dcc3;border-top:4px solid #C6A15B;border-radius:14px;padding:34px 30px 30px;box-shadow:0 10px 30px rgba(16,31,60,.08)}.cp-c.nv{background:linear-gradient(160deg,#101F3C,#17345B);border-color:#101F3C;border-top-color:#C6A15B;color:#e7ebf3}.cp-ic{width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:#F8F7F3;color:#8A6A26;border:1px solid #e5dcc3;margin-bottom:18px}.cp-c.nv .cp-ic{background:rgba(255,255,255,.08);border-color:rgba(217,188,132,.5);color:#D9BC84}.cp-c h2{font-size:1.45rem;margin:0 0 6px}.cp-c.nv h2{color:#fff}.cp-k{font-size:.74rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:#8A6A26;margin:0 0 6px}.cp-c.nv .cp-k{color:#D9BC84}.cp-c p{color:#5c667a;margin:0 0 16px}.cp-c.nv p{color:#c7d0e2}.cp-c ul{list-style:none;margin:0 0 26px;padding:0}.cp-c li{position:relative;padding:5px 0 5px 24px;font-size:.95rem}.cp-c li:before{content:"";position:absolute;left:0;top:12px;width:12px;height:7px;border-left:2px solid #C6A15B;border-bottom:2px solid #C6A15B;transform:rotate(-45deg)}.cp-c .btn{margin-top:auto;justify-content:center;text-align:center;padding:13px 22px;font-weight:700;border-radius:6px}.cp-c .btn.navy{background:#101F3C;color:#fff}.cp-c .btn.navy:hover{background:#17345B}.cp-note{max-width:960px;margin:26px auto 0;text-align:center;color:#5c667a;font-size:.88rem}.cp-note a{color:#8A6A26}@media(max-width:760px){.cp-g{grid-template-columns:1fr}.cp-c{padding:28px 22px 24px}}</style>')
_UP='<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="10" cy="8" r="4"/><path d="M2.5 20c.6-3.6 3.6-6 7.5-6 1.6 0 3 .4 4.200 1.100"/><path d="M18 14v6M15 17h6"/></svg>'
_KY='<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="10.500" width="16" height="10" rx="2"/><path d="M8 10.500V7.500a4 4 0 0 1 8 0v3"/><circle cx="12" cy="15.500" r="1.200"/></svg>'
_cp=hero('Client Portal','A secure space for MADIVA clients to manage their profile, services, compliance calendar and documents.','Client Portal','about')+('<main id="main"><section class="sec cp-wrap"><div class="wrap"><div class="cp-g">'
 '<article class="cp-c"><div class="cp-ic">%s</div><p class="cp-k">New client</p><h2>Create Your Account</h2><p>Register with your email. We verify it first, and MADIVA reviews your business profile before linking it to a client record.</p><ul><li>Email verification required</li><li>Profile reviewed by MADIVA</li><li>Mobile number is optional</li></ul><a class="btn gold" href="client-signup.html">Create Your Account</a></article>'
 '<article class="cp-c nv"><div class="cp-ic">%s</div><p class="cp-k">Registered client</p><h2>Existing Client Login</h2><p>Sign in with the email you verified at registration to view your profile, services, compliance calendar and requests.</p><ul><li>Your records are visible only to you and authorised MADIVA personnel</li><li>Password reset available from the login page</li><li>We never ask for portal passwords, OTPs or DSC PINs</li></ul><a class="btn gold" href="client-login.html">Existing Client Login</a></article>'
 '</div><p class="cp-note">Need help getting started? <a href="contact.html#enquiry">Contact us</a>. Looking for official government portals? <a href="official-portals.html">Open official portals and forms</a>.</p></div></section></main>')%(_UP,_KY)
page('client-portal.html','Client Portal | MADIVA ARTHNITI ADVISORS LLP, Kolkata','MADIVA client portal: create a new client account or sign in to your existing account.','client-portal.html',_cp,'<meta name="robots" content="noindex,follow">'+CPCSS)
portal_page('official-portals.html','Official Portals & Forms | MADIVA ARTHNITI ADVISORS','Links to official government portals, login pages and forms for GST, Income Tax, TDS, MCA/ROC, EPF, ESIC and Professional Tax. Every link opens in a new tab.','Official Portals &amp; Forms','Open the official government site for each service. Links open in a new tab. MADIVA never asks for your portal passwords, OTPs, DSC PINs or CAPTCHA.',
 '<div class="lh"><label>Category <select id="lsc"></select></label><label>Search <input id="lq" type="search" placeholder="Form or portal name"></label><span id="lc" class="muted"></span></div><div id="lout">Loading...</div><p class="muted" style="font-size:13px">Status labels show what MADIVA has actually checked. "Not yet checked by MADIVA" means the link is saved but has not been verified. This site is not a government website; the portals belong to their respective authorities.</p>','links',False)

# ---------------- TALLYPRIME DIRECT OPEN ----------------
import zipfile as _zf
_TL=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tally_launcher')
os.makedirs(OUT+'/downloads',exist_ok=True)
def _rd(n): return open(os.path.join(_TL,n),encoding='utf-8').read()
_hdr="@echo off\n"+'powershell -NoProfile -ExecutionPolicy Bypass -Command "iex ((Get-Content -Raw -LiteralPath \'%~f0\') -split (\'#PS\'+\'-START#\'))[1]"'+"\npause\nexit /b\n"+'#PS'+'-START#'+"\n"
_inst=_rd('Install-MadivaTallyLauncher.ps1').replace("Copy-Item (Join-Path $PSScriptRoot 'MadivaTallyLauncher.ps1') $dir -Force","$l=@'\n"+_rd('MadivaTallyLauncher.ps1')+"\n'@\nSet-Content -Path (Join-Path $dir 'MadivaTallyLauncher.ps1') -Value $l -Encoding UTF8")
for _n,_t in (('MADIVA-TallyPrime-Setup.cmd',_inst),('MADIVA-TallyPrime-Remove.cmd',_rd('Uninstall-MadivaTallyLauncher.ps1'))):
    open(OUT+'/downloads/'+_n,'w',newline='').write((_hdr+_t).replace('\r\n','\n').replace('\n','\r\n'))
shutil.copy(os.path.join(_TL,'page.js'),OUT+'/assets/tally-open.js')
_TLCSS=('<style>.tl{max-width:820px;margin:0 auto}.tl-btn{display:inline-block;font-size:20px;font-weight:700;padding:18px 34px;border:0;border-radius:10px;background:#C6A15B;color:#101F3C;cursor:pointer}.tl-btn:hover{background:#b8934d}.tl-g{width:100%;border-collapse:collapse;margin:22px 0}.tl-g td{padding:10px 12px;border-bottom:1px solid #e5dcc3}.tl-g td:first-child{font-weight:600;width:34%}.ok{color:#1b7a3a;font-weight:600}.bad{color:#b3261e;font-weight:600}.na{color:#555}.tl-box{background:#FFFDF8;border:1px solid #e5dcc3;border-radius:12px;padding:18px 22px;margin-top:22px}#msg{margin-top:14px;min-height:22px;font-weight:600}</style>')
_tl=hero('Open TallyPrime','Start your own licensed TallyPrime from this website.','Open TallyPrime','about')+('<main id="main"><section class="sec"><div class="wrap tl">'
 '<p><button id="open" class="tl-btn" type="button">OPEN TALLYPRIME</button> <button id="check" class="btn navy" type="button">Check status</button></p><p id="msg" role="status" aria-live="polite"></p>'
 '<table class="tl-g"><tr><td>Connector</td><td id="st-c" class="na">Checking...</td></tr><tr><td>TallyPrime installed</td><td id="st-i" class="na">Checking...</td></tr><tr><td>Application running</td><td id="st-r" class="na">Checking...</td></tr><tr><td>Licence status</td><td id="st-l" class="na">Checking...</td></tr><tr><td>Default company</td><td id="st-d" class="na">Checking...</td></tr></table>'
 '<div class="tl-box"><h3>One-time setup on each Windows computer</h3><ol><li>Download <a href="downloads/MADIVA-TallyPrime-Setup.cmd" download>MADIVA-TallyPrime-Setup.cmd</a> to your computer.</li><li>Double-click the downloaded file (if Windows SmartScreen warns, choose More info, then Run anyway). It installs for your Windows user only and needs no administrator rights.</li><li>Return here and click <b>OPEN TALLYPRIME</b>. Your browser will ask permission to open the launcher; allow it.</li></ol>'
 '<p>Remove it any time with <a href="downloads/MADIVA-TallyPrime-Remove.cmd" download>MADIVA-TallyPrime-Remove.cmd</a>. TallyPrime itself is not changed.</p></div>'
 '<div class="tl-box"><h3>What this does and does not do</h3><ul><li>Starts the TallyPrime already installed on your computer. It never downloads or installs another copy.</li><li>Uses your existing licence as it is. It never reads, shows, copies or shares licence keys and does not bypass licensing.</li><li>Does not read or send any accounting data. TallyPrime opens its own configured default company.</li><li>The launcher listens only on your own computer (127.0.0.1), answers only requests from madiva.in, and stops by itself after 10 minutes.</li><li>A website cannot start software on a computer without this local installation and your permission, so it works only where the launcher is installed. Windows only.</li></ul></div>'
 '</div></section></main><script src="assets/tally-open.js" defer></script>')
page('tallyprime-launcher.html','Open TallyPrime | MADIVA ARTHNITI ADVISORS LLP','Start your locally installed, licensed TallyPrime from the MADIVA website using the MADIVA TallyPrime Launcher on Windows.','tallyprime-launcher.html',_tl,_TLCSS)

# ---------------- PROFILE / QR / CREDITS / 404 ----------------
body=hero('Company Profile','Digital business card','Company Profile','about')+('<main id="main"><section class="sec"><div class="wrap"><div class="card-p"><img src="assets/logo.png" alt="" width="120" height="120"><h2>%s</h2>'
 '<dl><dt>LLPIN</dt><dd>%s</dd><dt>Address</dt><dd>%s</dd><dt>Phone / WhatsApp</dt><dd>%s</dd><dt>Email</dt><dd>%s</dd></dl>'
 '<div class="cta-b"><a class="btn gold" href="tel:+91%s">Call</a><a class="btn gold" href="%s" target="_blank" rel="noopener">WhatsApp</a><a class="btn navy" href="%s" target="_blank" rel="noopener">Directions</a><a class="btn navy" href="madiva-contact.vcf" download>Save Contact</a><a class="btn ghost-d" href="company-profile.pdf" download>Download Profile (PDF)</a></div>'
 '<h3>Services</h3><div class="chips">%s</div></div></div></section></main>')%(C['name'],C['llpin'],e(C['addr']),C['phone_disp'],C['email'],C['phone'],WA,MAP,''.join('<span>%s</span>'%l for f,l,k,s in SERVICE_LIST))
page('profile.html','Company Profile | MADIVA ARTHNITI ADVISORS LLP','Company profile and digital business card of MADIVA ARTHNITI ADVISORS LLP: contact, address, LLPIN and services.','profile.html',body)
body=hero('Company Profile QR Code','Scan to open our company profile and save our contact.','QR Code','about')+('<main id="main"><section class="sec"><div class="wrap" style="text-align:center"><canvas id="qrc" width="480" height="480" style="max-width:100%;border:1px solid #ddd;border-radius:12px"></canvas><p class="muted" id="qrurl"></p><p><a class="btn gold" id="dl" href="qr.html" download="MADIVA_Profile_QR.png">Download QR (PNG)</a> <a class="btn navy" href="profile.html">Open profile page</a></p></div></section></main><script src="assets/qrcode.js"></script><script src="assets/qr-page.js"></script>')
page('qr.html','Company Profile QR Code | MADIVA ARTHNITI ADVISORS LLP','Scan to open the company profile of MADIVA ARTHNITI ADVISORS LLP.','qr.html',body)
ids=sorted(set(PH.values()))
import seo_pages as _seo
_seo.SITE=SITE_URL
for _fn,_p in _seo.PAGES.items():
    page(_fn,_p['title'],_p['desc'],_fn,_seo.build(_fn,_p,hero,cta,e))
body=hero('Photo credits','Photographs on this website are free-licence images.','Credits','about')+'<main id="main"><section class="sec"><div class="wrap"><p>Photographs are provided by contributors on <a href="https://unsplash.com/" target="_blank" rel="noopener">Unsplash</a> under the Unsplash License, which allows free use. We thank the photographers. The photographs are used for illustration only. They do not show our partners, staff or clients, and no endorsement is implied.</p><p class="muted">Image identifiers used: %d images, each hosted by Unsplash. No photograph or text from any other firm\'s website has been used.</p></div></section></main>'%len(ids)
page('credits.html','Photo credits | MADIVA ARTHNITI ADVISORS LLP','Photo credits for the MADIVA ARTHNITI ADVISORS LLP website: free-licence images from Unsplash, used for illustration only.','credits.html',body)
write('404.html',head('404.html','Page not found | MADIVA ARTHNITI ADVISORS LLP','Page not found')+header('')+hero('Page not found','The page you are looking for does not exist.',None,'about')+'<span id="kc-404" hidden></span><link rel="stylesheet" href="assets/knowledge.css?v=1">'+KC.cfg_script(U,PH)+'<main id="main"><section class="sec"><div class="wrap"><a class="btn gold" href="index.html">Go to Home</a></div></section></main><script src="assets/knowledge.js?v=1" defer></script>'+footer())
# robots.txt and sitemap.xml are generated at the very end of the build by seo_config.finalize()

# ---- premium hero card for site pages (post-process written files)
def _site_hero(fn,pill,title,sub,tiles,ft):
    import gst_center as _G
    p=os.path.join(OUT,fn);h=open(p,encoding='utf-8').read()
    if 'cg-card' in h: return
    tl=''
    for i,(kind,target,lab,desc,ic) in enumerate(tiles):
        if kind in('h2','h3'):
            old='<%s>%s</%s>'%(kind,target,kind)
            if old in h: h=h.replace(old,'<%s id="sh-%d">%s</%s>'%(kind,i,target,kind),1); href='#sh-%d'%i
            else:
                import re as _r
                m=_r.search(r'<%s id="([^"]+)">%s</%s>'%(kind,_r.escape(target),kind),h)
                assert m,(fn,target); href='#'+m.group(1)
        else: href=target
        tl+='<a href="%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>'%(href,_G.IC[ic],lab,desc)
    card='<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>%s</p><span class="cg-pill">%s</span></div><div class="cg-tiles">%s</div><div class="cg-ft">%s</div></div>'%(title,sub,pill,tl,ft)
    m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>(.*?)</h1>(<p class="lead">.*?</p>)</div></section>',h,re.S)
    assert m,fn
    h=h[:m.start()]+'<section class="phero"%s><div class="wrap cg-hero2"><div>%s<h1>%s</h1>%s</div><div>%s</div></div></section>'%(m.group(1),m.group(2),m.group(3),m.group(4),card)+h[m.end():]
    open(p,'w',encoding='utf-8').write(h)
_TALK='<b>Talk to MADIVA</b><br>Office hours Monday to Saturday, 9:00 AM to 6:00 PM. Call 9051234504 or write to info@madiva.in.'
_site_hero('about.html','Corporate Overview','About MADIVA ARTHNITI ADVISORS','Who We Are &bull; Our Approach &bull; Our Values &bull; Leadership',
 [('h2','Who we are','Who We Are','Our firm and our work','book'),('h2','Our approach','Our Approach','How we handle every matter','track'),('h2','Our values','Our Values','What we stand for','scale'),('h2','Leadership and team','Leadership & Team','The people behind MADIVA','user')],_TALK)
_site_hero('master-compliance-calendar.html','Compliance Centre','Statutory Compliance Calendar','Due Dates &bull; Applicability Guide &bull; GST &bull; Income Tax',
 [('a','#cc-app','Due Dates','Statutory dates by month','track'),('a','#cc-guide','Applicability Guide','Who must comply and when','book'),('a','gst-consultancy.html','GST Services','Returns, reconciliation, notices','scale'),('a','income-tax.html','Income Tax','Returns, TDS and assessments','doc')],
 '<b>Verify before filing</b><br>Confirm any extension or change on the official portal before filing.<br>Need help? Call 9051234504 or write to info@madiva.in.')
_site_hero('news.html','Regulatory Centre','Tax Updates & Notifications','Daily Updates &bull; Verification &bull; Official Sources',
 [('a','#cc-updates','Daily Updates','GST, income tax, MCA, labour','track'),('h3','Changes awaiting official verification','Awaiting Verification','Items not yet confirmed','scale'),('h3','How this section is updated','How It Is Updated','Sources and method','book'),('a','master-compliance-calendar.html','Compliance Calendar','Verified statutory due dates','doc')],
 '<b>Official sources only</b><br>Each update carries its official source link and verification status.')
_site_hero('services.html','Service Directory','Our Services','Income Tax &bull; GST &bull; TDS &bull; ROC &bull; Accounting',
 [('h2','Services built around your compliance calendar','Core Services','Tax, GST and compliance','scale'),('h2','Our services','All Services','Search and browse A to Z','book'),('h2','Specialised services','Specialised','Niche and advisory work','doc'),('a','contact.html','Enquire','Talk to our team','user')],_TALK)
_site_hero('contact.html','Client Support','Contact MADIVA ARTHNITI ADVISORS','Directory &bull; Enquiry &bull; Location',
 [('h2','Official Contact &amp; Client Support Directory','Contact Directory','Phone, email and WhatsApp','user'),('h2','Send an enquiry','Send an Enquiry','Write to us online','doc'),('h2','Find us','Find Us','Our Kolkata office','book'),('a','tel:9051234504','Call Us','9051234504','track')],_TALK)
v=['BEGIN:VCARD','VERSION:3.0','FN:%s'%C['name'],'ORG:%s'%C['name'],'TEL;TYPE=WORK,VOICE:+91%s'%C['phone'],'EMAIL;TYPE=WORK:%s'%C['email'],'ADR;TYPE=WORK:;;%s;%s;%s;%s;India'%(C['addr1'].replace(',',r'\,'),C['city'],C['state'],C['pin']),'END:VCARD']
open(OUT+'/madiva-contact.vcf','w').write('\r\n'.join(v)+'\r\n')
if SITE_URL:
    try:
        import qrcode
        q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=14,border=4); q.add_data(SITE_URL+'/profile.html'); q.make(fit=True)
        q.make_image(fill_color='#14284B',back_color='white').save(OUT+'/assets/profile-qr.png')
    except ImportError: print('qrcode module missing')
# ---------------- APPS ----------------
STAT_JS='<script>(function(){var L={not_started:"not started",in_development:"in development",in_testing:"in testing",submitted:"submitted",pending_approval:"pending approval",available:"available",published:"published"};function ok(u){return typeof u==="string"&&u.indexOf("https://")===0}\nfetch("https://mysdjdkgpwudrrrwdgag.supabase.co/rest/v1/rpc/app_platform_public",{method:"POST",headers:{"Content-Type":"application/json",apikey:"sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5"},body:"{}"}).then(function(r){return r.json()}).then(function(j){if(!Array.isArray(j))return;j.forEach(function(p){document.querySelectorAll("[data-plat=\\""+p.platform+"\\"]").forEach(function(e){var n=e.getAttribute("data-name"),a;\nif(p.status==="published"&&ok(p.store_url)&&(p.platform==="android"||p.platform==="ios")){a=document.createElement("a");a.className="mdv-btn g";a.href=p.store_url;a.rel="noopener";a.textContent="Get it on "+n;e.replaceWith(a)}\nelse if(p.status==="available"&&ok(p.download_url)){a=document.createElement("a");a.className="mdv-btn g";a.href=p.download_url;a.rel="noopener";a.textContent="Download "+n;e.replaceWith(a)}\nelse{e.textContent=n+" – "+(L[p.status]||"pending release")+(p.status==="submitted"||p.status==="pending_approval"?" (not yet live)":"")}})})}).catch(function(){})})();</script>'
APPS_JS='<script>(function(){var D="https://madiva.in/apps.html",C={android_url:null,ios_url:null,desktop_url:D,message:null},UA=navigator.userAgent;\nfunction link(){if(/Android/i.test(UA)&&C.android_url)return C.android_url;if(/iPhone|iPad|iPod/i.test(UA)&&C.ios_url)return C.ios_url;return D}\nfunction text(){var m=C.message||"Discover MADIVA ARTHNITI ADVISORS™ LLP – Your professional destination for Income Tax, GST, TDS, ROC, Accounting, Audit and Regulatory Compliance Services.\\n\\nInstall the MADIVA App and access professional services, statutory compliance updates, government resources and important notifications.\\n\\nDownload MADIVA: [Official App Link]\\nWebsite: https://madiva.in/";return m.replace("[Official App Link]",D)}\nfunction say(t){document.getElementById("sh-msg").textContent=t}\nfunction go(k){var t=text(),e=encodeURIComponent(t),u=encodeURIComponent(D);\nif(k==="wa")location.href="https://wa.me/?text="+e;\nelse if(k==="sms")location.href="sms:?&body="+e;\nelse if(k==="mail")location.href="mailto:?subject="+encodeURIComponent("MADIVA ARTHNITI ADVISORS App")+"&body="+e;\nelse if(k==="tg")window.open("https://t.me/share/url?url="+u+"&text="+e,"_blank","noopener");\nelse if(k==="li")window.open("https://www.linkedin.com/sharing/share-offsite/?url="+u,"_blank","noopener");\nelse if(k==="more"||k==="qr"){if(navigator.share){var o={title:"MADIVA App",text:t,url:D};if(k==="qr"&&navigator.canShare){fetch("assets/qr-madiva-app.png").then(function(r){return r.blob()}).then(function(b){var f=new File([b],"MADIVA-app-QR.png",{type:"image/png"});if(navigator.canShare({files:[f]}))return navigator.share({files:[f],text:t});return navigator.share(o)}).catch(function(){});return}navigator.share(o).catch(function(){})}else say("Sharing from this browser is not supported. Use Copy Installation Link.")}\nelse if(k==="copy"){var done=function(){say("Installation link copied: "+D)};if(navigator.clipboard)navigator.clipboard.writeText(D).then(done,function(){say(D)});else say(D)}}\ndocument.querySelectorAll("#sh [data-s],[data-s=qr]").forEach(function(b){b.onclick=function(){go(b.dataset.s)}});\nfetch("https://mysdjdkgpwudrrrwdgag.supabase.co/rest/v1/rpc/app_share_config",{method:"POST",headers:{"Content-Type":"application/json",apikey:"sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5"},body:"{}"}).then(function(r){return r.json()}).then(function(j){if(j&&j.desktop_url){C=j;var l=link();if(l!==D){var d=document.getElementById("dev");d.innerHTML=\'<a class="btn" href="\'+l+\'" rel="noopener">Download MADIVA for your device</a>\'}}}).catch(function(){})})();</script>'
ACCT_JS='<script>(function(){var FN="https://mysdjdkgpwudrrrwdgag.supabase.co/functions/v1/app-auth",SB="https://mysdjdkgpwudrrrwdgag.supabase.co",KEY="sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5",em="";\nvar E={duplicate:"That username, email or verified mobile number is already registered.",invalid_input:"Please check the details and try again.",invalid_credentials:"Incorrect Login ID or password.",not_verified:"Your account is not verified yet. Enter the OTP, or request a new one.",account_suspended:"This account is suspended. Please contact MADIVA.",account_deactivated:"This account is deactivated.",expired:"The OTP has expired. Please resend it.",wrong_otp:"Incorrect OTP.",too_many_attempts:"Too many wrong attempts. Please resend a new OTP.",too_soon:"Please wait a minute before requesting another OTP.",resend_limit:"OTP limit reached. Please try again after an hour.",delivery_failed:"Your account is created but the OTP could not be delivered by email or SMS. It stays unverified. Please try Resend OTP later or contact MADIVA.",network:"Network error. Please try again.",mobile_already_verified:"This mobile number is already verified on another account."};\nfunction $(i){return document.getElementById(i)}function msg(t,ok){var m=$("msg");m.textContent=t;m.style.color=ok?"#1a6b3a":"#a12727"}\nfunction show(n){document.querySelectorAll("form[data-p]").forEach(function(f){f.hidden=f.id!=="f-"+n});msg("")}\ndocument.querySelectorAll("[data-t]").forEach(function(b){b.onclick=function(){show(b.dataset.t)}});\nfunction call(o){return fetch(FN,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)}).then(function(r){return r.json()}).catch(function(){return{ok:false,error:"network"}})}\nvar CD=0,CT=null;function cool(){var b=$("resend");if(CT)clearInterval(CT);CD=60;b.disabled=true;CT=setInterval(function(){CD--;if(CD<=0){clearInterval(CT);b.disabled=false;b.textContent="Resend OTP"}else b.textContent="Resend OTP ("+CD+"s)"},1000)}\nfunction L(x){return x==="sent"?"sent":x==="not_configured"?"not available yet":x==="failed"?"failed":"pending"}\nfunction dlv(r){var d=$("dlv");if(!r||!r.email){d.textContent="Verification pending.";return}d.innerHTML="Email: <b>"+L(r.email)+"</b> &middot; SMS: <b>"+L(r.sms)+"</b> &middot; Status: <b>Verification pending</b>"}\nfunction fd(f){var o={};new FormData(f).forEach(function(v,k){o[k]=v});return o}\n$("f-login").onsubmit=function(e){e.preventDefault();var d=fd(e.target);call({action:"login",identifier:d.identifier,password:d.password}).then(function(r){if(r.ok){try{localStorage.setItem("mdv_session",JSON.stringify(r.session))}catch(x){}msg("Login successful.",1)}else{if(r.error==="not_verified"){em=r.email;show("otp");dlv(null)}msg(E[r.error]||"Login failed. Please try again.")}})};\n$("f-reg").onsubmit=function(e){e.preventDefault();var d=fd(e.target);if(d.password!==d.password2){msg("Passwords do not match.");return}\ncall({action:"register",full_name:d.full_name,username:d.username,email:d.email,mobile:"+91"+d.mobile,qualification:d.qualification,qualification_detail:d.qualification_detail,password:d.password,accept_terms:!!d.accept_terms,accept_privacy:!!d.accept_privacy}).then(function(r){if(r.ok){em=d.email.toLowerCase();show("otp");dlv(r);cool();msg(r.otp_sent?"Account created. Enter the OTP to verify.":(E[r.otp_error]||"Account created. OTP could not be sent."),r.otp_sent)}else msg(E[r.error]||"Registration failed.")})};\n$("f-otp").onsubmit=function(e){e.preventDefault();call({action:"verify",email:em,otp:fd(e.target).otp}).then(function(r){if(r.ok){show("login");msg("Account verified and activated"+(r.email_verified?" (email verified)":"")+(r.sms_verified?" (mobile verified)":"")+". Your Login ID is "+r.login_id+". You can log in now.",1)}else msg(E[r.error]||"Verification failed.")})};\n$("resend").onclick=function(){call({action:"resend",email:em}).then(function(r){if(r.ok){dlv(r);cool()}msg(r.ok?"A new OTP was requested. See delivery status above.":(E[r.error]||"Could not resend."),r.ok)})};\n$("f-forgot").onsubmit=function(e){e.preventDefault();call({action:"forgot",identifier:fd(e.target).identifier}).then(function(){msg("If this account exists, a secure password reset link has been sent to its registered email.",1)})};\n$("f-reset").onsubmit=function(e){e.preventDefault();var d=fd(e.target);if(d.password!==d.password2){msg("Passwords do not match.");return}var tk=(location.hash.match(/access_token=([^&]+)/)||[])[1];if(!tk){msg("This reset link is invalid or expired. Please request a new one.");return}fetch(SB+"/auth/v1/user",{method:"PUT",headers:{"Content-Type":"application/json",apikey:KEY,Authorization:"Bearer "+tk},body:JSON.stringify({password:d.password})}).then(function(r){if(r.ok){history.replaceState(null,"",location.pathname);show("login");msg("Password reset successful. You can now log in with your new password.",1)}else msg("The reset link has expired or the password is not acceptable. Please request a new link.")}).catch(function(){msg("Network error.")})};\nif(/type=recovery/.test(location.hash))show("reset");\nif(!/type=recovery/.test(location.hash))show("login");document.querySelectorAll(".tbtn").forEach(function(b){b.classList.toggle("on",false)})})();</script>'
_app_cards=('<div class="mdv-cards">'
 '<article class="mdv-card"><h3>Android</h3><p class="tag">Installable web app</p><ol><li>Open <b>madiva.in</b> in Chrome.</li><li>Tap <b>Install app</b> or the menu &rarr; <b>Add to Home screen</b>.</li><li>MADIVA opens like an app and updates itself automatically.</li></ol><p class="mdv-act"><button type="button" class="mdv-btn g" id="pwa-inst" hidden>Install now</button><span class="mdv-btn off" data-plat="android" data-name="Google Play" role="note">Google Play &ndash; pending release</span></p></article>'
 '<article class="mdv-card"><h3>iPhone &amp; iPad</h3><p class="tag">Safari</p><ol><li>Open <b>madiva.in</b> in Safari.</li><li>Tap the <b>Share</b> icon.</li><li>Choose <b>Add to Home Screen</b>, then <b>Add</b>.</li></ol><p class="mdv-act"><span class="mdv-btn off" data-plat="ios" data-name="App Store" role="note">App Store &ndash; pending release</span></p></article>'
 '<article class="mdv-card"><h3>Windows &amp; Mac</h3><p class="tag">Chrome or Edge</p><ol><li>Open <b>madiva.in</b> in Chrome or Edge.</li><li>Click the <b>Install</b> icon in the address bar.</li><li>MADIVA launches in its own window.</li></ol><p class="mdv-act"><span class="mdv-btn off" data-plat="windows" data-name="Windows installer" role="note">Windows installer &ndash; pending release</span><span class="mdv-btn off" data-plat="mac" data-name="Mac app" role="note">Mac app &ndash; pending release</span></p></article></div>')
_share=('<section class="mdv-sec"><h2 id="share">Share MADIVA App</h2><p>Share the official installation page with friends, clients and colleagues. No approval is needed and no personal information is shared.</p><div id="sh" class="mdv-act"><button class="mdv-btn g" data-s="wa">WhatsApp</button><button class="mdv-btn" data-s="sms">SMS</button><button class="mdv-btn" data-s="mail">Email</button><button class="mdv-btn" data-s="tg">Telegram</button><button class="mdv-btn" data-s="li">LinkedIn</button><button class="mdv-btn" data-s="more" id="sh-more">Other apps</button><button class="mdv-btn" data-s="copy">Copy Installation Link</button></div><div id="sh-msg" role="status" class="mdv-st"></div><div id="dev" class="muted"></div></section>'
 '<section class="mdv-sec mdv-qr"><div><h2>Scan to install</h2><p>Scan this official QR code to open the MADIVA install page. It shows the right option for Android, iPhone or computer.</p><p class="mdv-act"><a class="mdv-btn g" href="assets/qr-madiva-app.png" download="MADIVA-app-QR.png">Download QR code</a><button class="mdv-btn" data-s="qr">Share QR code</button></p></div><img src="assets/qr-madiva-app.png" alt="Official MADIVA app QR code" width="220" height="220" id="qr"></section>')
body=hero('MADIVA App','Install, access and share the official MADIVA application','App','about')+'<main id="main"><section class="mdv-sec"><div class="wrap"><div class="mdv-intro"><img src="assets/logo.png" alt="MADIVA logo" width="72" height="72"><div><h2>Install MADIVA App</h2><p>Official application of MADIVA ARTHNITI ADVISORS&trade; LLP. Works on Android, iPhone, Windows and Mac. Store buttons become active only after the release is verified and published; until then the true status is shown.</p></div></div>'+_app_cards+_share+'</div></section></main>'+APPS_JS+STAT_JS+'<script>(function(){var d,b=document.getElementById("pwa-inst");window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();d=e;if(b)b.hidden=false});if(b)b.onclick=function(){if(d){d.prompt();d=null;b.hidden=true}}})();</script>'
page('apps.html','MADIVA App | Install on Android, iPhone and Windows','Install, share and scan the official MADIVA ARTHNITI ADVISORS app on Android, iPhone, Windows and Mac.','apps.html',body)

# ---------------- ACCOUNT ----------------
ACCT_HTML='<main id="main"><section class="sec"><div class="wrap narrow mdv-acct" id="acct">\n<div class="mdv-tabs"><button class="mdv-btn" data-t="login">Login</button><button class="mdv-btn" data-t="reg">Create New Account</button><button class="mdv-btn" data-t="forgot">Forgot Password</button></div>\n<div id="msg" role="status" style="margin:8px 0;font-weight:600"></div>\n<form id="f-login" data-p><h2>Welcome to MADIVA</h2><p>Sign in with your Login ID, username or registered email.</p>\n<label>Login ID / Username / Email<input name="identifier" required autocomplete="username"></label>\n<label>Password<input name="password" type="password" required autocomplete="current-password"></label>\n<button class="mdv-btn g" type="submit">Secure Login</button></form>\n<form id="f-reg" data-p hidden><h2>Create New Account</h2>\n<label>Full Name<input name="full_name" required></label>\n<label>Username (4-30 letters, digits, . or _)<input name="username" required pattern="[A-Za-z0-9_.]{4,30}"></label>\n<label>Email Address<input name="email" type="email" required></label>\n<label>Mobile Number (10 digits, India)<input name="mobile" required inputmode="numeric" pattern="[6-9][0-9]{9}"></label>\n<label>Education / Qualification<select name="qualification" required><option value="">Select</option><option>School Student</option><option>Higher Secondary</option><option>Undergraduate</option><option>Graduate</option><option>Postgraduate</option><option>CA Student</option><option>Chartered Accountant</option><option>Company Secretary</option><option>Cost Accountant</option><option>Other Professional Qualification</option></select></label>\n<label>Additional qualification details (optional)<input name="qualification_detail"></label>\n<p class="muted">Selecting a qualification does not confer or prove any professional membership or certification.</p>\n<label>Create Password (min 8 characters)<input name="password" type="password" minlength="8" required autocomplete="new-password"></label>\n<label>Confirm Password<input name="password2" type="password" minlength="8" required autocomplete="new-password"></label>\n<label><input type="checkbox" name="accept_terms" required> I accept the <a href="terms.html">Terms &amp; Conditions</a></label>\n<label><input type="checkbox" name="accept_privacy" required> I accept the <a href="privacy.html">Privacy Policy</a></label>\n<button class="mdv-btn g" type="submit">Register and send OTP</button></form>\n<form id="f-otp" data-p hidden><h2>Verify your account</h2><p>Enter the 6-digit OTP. The same code is sent to your email and your mobile number. Your account is activated only after the correct OTP is entered.</p>\n<div id="dlv" role="status" style="margin:6px 0;font-size:.95rem"></div>\n<label>OTP<input name="otp" required inputmode="numeric" pattern="[0-9]{6}" maxlength="6" autocomplete="one-time-code"></label>\n<button class="mdv-btn g" type="submit">Verify and activate</button> <button class="mdv-btn g" type="button" id="resend">Resend OTP</button></form>\n<form id="f-forgot" data-p hidden><h2>Forgot Password</h2><p>Enter your Login ID, username or registered email. We will send a secure reset link to the registered email.</p>\n<label>Login ID / Username / Email<input name="identifier" required></label><button class="mdv-btn g" type="submit">Send reset link</button></form>\n<form id="f-reset" data-p hidden><h2>Set a new password</h2><label>New password (min 8 characters)<input name="password" type="password" minlength="8" required autocomplete="new-password"></label><label>Confirm new password<input name="password2" type="password" minlength="8" required autocomplete="new-password"></label><button class="mdv-btn g" type="submit">Reset password</button></form>\n<p class="muted">We never ask for your portal passwords or OTPs for any other service.</p>\n</div></section></main>'
body=hero('MADIVA Account','Create your secure MADIVA account and access authorised professional services','Account','about')+ACCT_HTML+ACCT_JS
page('account.html','Login or Create Account | MADIVA ARTHNITI ADVISORS LLP','Secure MADIVA login, new account registration with mobile OTP verification, and password reset.','account.html',body,'<meta name="robots" content="noindex,follow">')


# ---------------- RESOURCE WORKSPACE ----------------
import json as _j2
RW_CSS=r"""
.rw{background:#fff;padding:18px 0 40px}.rw-w{max-width:1280px;margin:0 auto;padding:0 16px}
.rw-top{display:flex;gap:16px;align-items:center;flex-wrap:wrap;background:linear-gradient(135deg,#0A1830,#12284D);color:#fff;border-bottom:3px solid #B8892B;border-radius:14px 14px 0 0;padding:16px 20px}
.rw-top img{border-radius:50%;background:#fff;border:2px solid #B8892B;flex:none}.rw-id{flex:1;min-width:220px}
.rw-id h1{font-family:Georgia,serif;font-size:1.5rem;margin:0 0 4px;color:#fff}.rw-meta{display:flex;gap:8px;flex-wrap:wrap;font-size:13px}
.rw-tag{background:rgba(227,203,146,.16);border:1px solid #C6A15B;color:#F1DEA6;border-radius:999px;padding:2px 10px}
.rw-src{margin:8px 0 0;font-size:13px;color:#E3CB92;word-break:break-all}.rw-src b{color:#fff}
.rw-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;padding:12px 20px;background:#FFFDF8;border:1px solid #E3CB92;border-top:0}
.rw-btn{font:600 14px/1 inherit;font-family:inherit;border:1.5px solid #B8892B;background:#fff;color:#0A1830;border-radius:8px;padding:10px 14px;cursor:pointer;text-decoration:none;display:inline-block}
.rw-btn.g{background:#B8892B;color:#0A1830}.rw-btn:hover{box-shadow:0 2px 8px rgba(10,24,48,.2)}
.rw-note{font-size:12.5px;color:#444;padding:8px 20px;background:#fff;border:1px solid #E3CB92;border-top:0}
.rw-view{position:relative;border:1px solid #E3CB92;border-top:0;border-radius:0 0 14px 14px;background:#f6f4ee;min-height:60vh;overflow:hidden}
.rw-view iframe{display:block;border:0;background:#fff}
.rw-load{position:absolute;inset:0;display:flex;flex-direction:column;gap:12px;align-items:center;justify-content:center;background:rgba(255,253,248,.95);color:#0A1830;font-weight:600;z-index:2}
.rw-load[hidden],.rw-fb[hidden],.rw-view iframe[hidden]{display:none}
.rw-spin{width:44px;height:44px;border:4px solid #E3CB92;border-top-color:#0A1830;border-radius:50%;animation:rws 1s linear infinite}@keyframes rws{to{transform:rotate(360deg)}}
.rw-fb{padding:40px 20px;text-align:center;max-width:680px;margin:0 auto}.rw-fb h2{font-family:Georgia,serif;color:#0A1830}.rw-fb p{margin:10px 0}
.rw-fb .rw-act{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:18px}
.rw-btn:disabled{opacity:.45;cursor:not-allowed;box-shadow:none}
.rw-btn.big{background:linear-gradient(135deg,#E3CB92,#B8892B);color:#0A1830;font-size:15px;padding:12px 20px;margin-left:auto;box-shadow:0 2px 10px rgba(184,137,43,.4)}
.rw-sp{flex:1}
.rw-zm{display:inline-flex;align-items:center;border:1.5px solid #B8892B;border-radius:8px;background:#fff;overflow:hidden}.rw-zm button{border:0;background:#fff;font:700 15px inherit;font-family:inherit;padding:9px 11px;cursor:pointer;color:#0A1830}.rw-zm button:hover{background:#F6F2E8}.rw-zm span{min-width:48px;text-align:center;font-size:13px;font-weight:600}
.rw-view{--z:1;--h:72vh}.rw-view iframe{width:calc(100%/var(--z));height:calc(var(--h)/var(--z));transform:scale(var(--z));transform-origin:0 0}
.rw-st{font-size:12.5px;padding:8px 20px;background:#F6F2E8;border:1px solid #E3CB92;border-top:0;color:#0A1830;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.rw-st i{width:9px;height:9px;border-radius:50%;background:#B8892B;display:inline-block}.rw-st.ok i{background:#1b7a3d}.rw-st.no i{background:#a33}
.rw-msg{font-size:13px;padding:10px 20px;background:#FFF7E0;border:1px solid #E3CB92;border-top:0;color:#4a3a10}.rw-msg[hidden]{display:none}
#rw-main:fullscreen{background:#fff;overflow:auto;display:flex;flex-direction:column;padding:0}
#rw-main:fullscreen .rw-view{flex:1;border-radius:0;min-height:0}#rw-main:fullscreen .rw-view{--h:calc(100vh - 150px)}
#rw-main:fullscreen .rw-top{border-radius:0;padding:8px 16px}#rw-main:fullscreen .rw-note{display:none}
.rw-full #rw-main{position:fixed;inset:0;z-index:9999;background:#fff;display:flex;flex-direction:column;overflow:auto}
.rw-full .rw-view{flex:1;border-radius:0}.rw-full .rw-view{--h:calc(100vh - 150px)}.rw-full .rw-note{display:none}
@media(max-width:700px){.rw-btn.big{margin-left:0;flex:1 1 100%;text-align:center}.rw-top{padding:14px}.rw-id h1{font-size:1.2rem}.rw-view{--h:68vh}.rw-btn{flex:1 1 44%;text-align:center}}
"""
RW_JS=r"""(function(){'use strict';
var D=window.MDV_RES||{departments:[],resources:[]},EM=window.MDV_EMBED||{};
var AU={central:'Central Government',state:'State Government',private:'Private Platform',professional:'Professional Body'};
function slug(n){return String(n).toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'')}
function $(i){return document.getElementById(i)}
function okUrl(u){return /^https:\/\/[^\s]+$/i.test(u||'')}
var id=(location.search.match(/[?&]r=([a-z0-9-]{1,80})(?:&|$)/)||[])[1]||'';
var cur=null,tm=null;
function find(list){for(var i=0;i<list.length;i++){if(slug(list[i].name)===id&&okUrl(list[i].url))return list[i]}return null}
function deptName(r){var d=D.departments.filter(function(x){return x.slug===r.dept})[0];return d?d.name:''}
function setText(i,t){$(i).textContent=t}
function notFound(){$('rw-main').hidden=true;$('rw-nf').hidden=false}
var pos=0,mx=0,mode='',started=false,cdT=null;
function msg(t){var m=$('rw-msg');if(!t){m.hidden=true;return}m.textContent=t;m.hidden=false}
function stat(cls,t){$('rw-st').className='rw-st '+cls;setText('rw-sttxt',t)}
function navBtns(){$('rw-back').disabled=!(pos>1);$('rw-fwd').disabled=!(pos<mx)}
function openTab(){return window.open(cur.url,'_blank','noopener,noreferrer')}
function fallback(why){clearTimeout(tm);$('rw-load').hidden=true;$('rw-frame').hidden=true;$('rw-fb').hidden=false;setText('rw-why',why);
 stat('no','This official website does not allow display inside MADIVA. Embedded view is not available for it.');
 ['rw-back','rw-fwd','rw-refresh','rw-home','rw-print'].forEach(function(i){$(i).disabled=true});
 var n=5;clearInterval(cdT);$('rw-cd').textContent='Opening the official website in a new tab in '+n+' seconds…';
 cdT=setInterval(function(){n--;if(n>0){$('rw-cd').textContent='Opening the official website in a new tab in '+n+' seconds…';return}
  clearInterval(cdT);var w=null;try{w=openTab()}catch(e){}
  $('rw-cd').textContent=w?'Opened in a new tab.':'Your browser blocked the automatic tab. Please use the button below.'},1000)}
function loadFrame(){
 clearInterval(cdT);$('rw-cd').textContent='';msg('');
 $('rw-fb').hidden=true;$('rw-load').hidden=false;var f=$('rw-frame');f.hidden=false;
 clearTimeout(tm);
 if(EM[id]&&EM[id].s==='blocked'){fallback('This official website does not permit display inside other websites. This is a security setting of the website, and MADIVA does not bypass it.');return}
 stat('','Embedded view: loading. Display depends on the official website’s own security settings.');
 pos=0;mx=0;mode='';started=true;navBtns();
 ['rw-refresh','rw-home','rw-print'].forEach(function(i){$(i).disabled=false});
 f.onload=function(){clearTimeout(tm);$('rw-load').hidden=true;
  if(mode==='b'||mode==='f'){mode=''}else{pos++;mx=pos}
  navBtns();stat('ok','Embedded view loaded. If the page looks blank or a function (sign-in, DSC, download, print) does not work, the official website restricts it \u2014 use Open Official Portal.')};
 tm=setTimeout(function(){$('rw-load').hidden=true;setText('rw-hint','Not displaying? The website may block embedding. Use Open Official Portal.')},9000);
 f.src=cur.url}
var Z=[.5,.67,.8,.9,1,1.1,1.25,1.5,1.75,2],zi=4;
function setZ(d){zi=Math.max(0,Math.min(Z.length-1,zi+d));$('rw-view').style.setProperty('--z',Z[zi]);setText('rw-zv',Math.round(Z[zi]*100)+'%')}
function doBack(){if(pos>1){mode='b';pos--;history.back()}}
function doFwd(){if(pos<mx){mode='f';pos++;history.forward()}}
function doRefresh(){var f=$('rw-frame');
 try{f.contentWindow.location.reload();msg('');return}catch(e){}
 msg('The official website does not allow MADIVA to refresh the page you are on inside the view, so the start page was reloaded. Use the website’s own links, or Open Official Portal for a full refresh.');loadFrame()}
function doPrint(){var f=$('rw-frame');
 try{f.contentWindow.focus();f.contentWindow.print();return}catch(e){}
 msg('Your browser does not let MADIVA print a page of another website. Click inside the page and press Ctrl+P (Cmd+P on Mac), or use Open Official Portal and print from that tab.')}
function isFull(){return !!(document.fullscreenElement)||$('rw-root').classList.contains('rw-full')}
function doFull(){var el=$('rw-main'),root=$('rw-root');
 if(isFull()){if(document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen();root.classList.remove('rw-full');setText('rw-full','Full screen');return}
 if(el.requestFullscreen){el.requestFullscreen().then(function(){setText('rw-full','Exit full screen')}).catch(function(){root.classList.add('rw-full');setText('rw-full','Exit full screen')})}
 else{root.classList.add('rw-full');setText('rw-full','Exit full screen')}}
document.addEventListener('fullscreenchange',function(){if(!document.fullscreenElement)setText('rw-full','Full screen')});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&$('rw-root').classList.contains('rw-full')){$('rw-root').classList.remove('rw-full');setText('rw-full','Full screen')}});
function show(r){cur=r;
 document.title=r.name+' | MADIVA Resource Workspace';
 setText('rw-name',r.name);setText('rw-dept',deptName(r)||'Resource');setText('rw-cat',r.gov?'Official Government Portal':(AU[r.auth]||'Resource'));
 var host=r.url.replace(/^https:\/\//,'').split('/')[0];setText('rw-host',host);setText('rw-url',r.url);
 setText('rw-fbname',r.name);
 var o=$('rw-open'),o2=$('rw-open2');[o,o2].forEach(function(a){a.href=r.url;a.target='_blank';a.rel='noopener noreferrer'});
 if(!r.gov)setText('rw-own','This is a private commercial platform and is not a government portal.');
 $('rw-refresh').onclick=doRefresh;$('rw-home').onclick=loadFrame;$('rw-back').onclick=doBack;$('rw-zi').onclick=function(){setZ(1)};$('rw-zo').onclick=function(){setZ(-1)};$('rw-zv').onclick=function(){zi=4;setZ(0)};$('rw-fwd').onclick=doFwd;$('rw-print').onclick=doPrint;$('rw-full').onclick=doFull;
 try{var c=JSON.parse(localStorage.getItem('mdv_rc_clicks')||'{}');c[r.url]=(c[r.url]||0)+1;localStorage.setItem('mdv_rc_clicks',JSON.stringify(c))}catch(e){}
 loadFrame()}
var r0=find(D.resources||[]);
if(r0)show(r0);else notFound();
/* use the live directory when available, but only for the same approved resource */
var base='https://mysdjdkgpwudrrrwdgag.supabase.co',key='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
fetch(base+'/rest/v1/rpc/public_resource_directory',{method:'POST',headers:{apikey:key,Authorization:'Bearer '+key,'Content-Type':'application/json'},body:'{}'}).then(function(r){return r.ok?r.json():null}).then(function(j){
 if(!j||!j.resources||!j.resources.length)return;var r=find(j.resources);D={departments:j.departments||D.departments,resources:j.resources};
 if(r&&(!cur||r.url!==cur.url)){$('rw-main').hidden=false;$('rw-nf').hidden=true;show(r)}else if(!r&&!cur)notFound()}).catch(function(){});
})();"""
RW_BODY=('<main id="main"><section class="rw" id="rw-root"><div class="rw-w">'
 '<div id="rw-nf" hidden style="padding:50px 0;text-align:center"><h1>Resource not found</h1><p>This resource is not in the approved MADIVA Resource Centre list.</p><p><a class="rw-btn g" href="resource-centre.html">Back to Resource Centre</a></p></div>'
 '<div id="rw-main"><div class="rw-top"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS logo" width="56" height="56"><div class="rw-id"><h1 id="rw-name">Loading&hellip;</h1>'
 '<div class="rw-meta"><span class="rw-tag" id="rw-dept"></span><span class="rw-tag" id="rw-cat"></span></div>'
 '<p class="rw-src">Official source: <b id="rw-host"></b> &middot; <span id="rw-url"></span></p></div></div>'
 '<div class="rw-bar" role="toolbar" aria-label="Workspace controls"><a class="rw-btn" href="resource-centre.html">&larr; Resource Centre</a><button type="button" class="rw-btn" id="rw-back" disabled title="Previous page in the embedded view">&#9664; Back</button><button type="button" class="rw-btn" id="rw-fwd" disabled title="Next page in the embedded view">Forward &#9654;</button><button type="button" class="rw-btn" id="rw-refresh">Refresh</button><button type="button" class="rw-btn" id="rw-home">Reload start page</button><span class="rw-zm" role="group" aria-label="Page zoom"><button type="button" id="rw-zo" aria-label="Zoom out">&minus;</button><span id="rw-zv" title="Reset zoom">100%</span><button type="button" id="rw-zi" aria-label="Zoom in">+</button></span><button type="button" class="rw-btn" id="rw-full">Full screen</button><button type="button" class="rw-btn" id="rw-print">Print</button><a class="rw-btn big" id="rw-open" href="#">Open Official Portal &#8599;</a></div>'
 '<div class="rw-st" id="rw-st" role="status"><i></i><span id="rw-sttxt">Checking whether the official website allows display inside MADIVA&hellip;</span></div>'
 '<div class="rw-msg" id="rw-msg" role="status" hidden></div>'
 '<p class="rw-note">You are viewing an external website inside the MADIVA workspace. It is owned and operated by its own organisation, not by MADIVA. <span id="rw-own"></span> You may sign in, enter OTP and solve CAPTCHA directly on the official page shown here, where the website allows it. MADIVA cannot see or store your password, OTP, cookies or DSC PIN, and does not bypass any security control of the website. If sign-in, a download or DSC does not work in this view, use <b>Open Official Portal</b>. <span id="rw-hint"></span></p>'
 '<div class="rw-view" id="rw-view"><div class="rw-load" id="rw-load" role="status"><div class="rw-spin"></div><span>Opening official website&hellip;</span></div>'
 '<iframe id="rw-frame" title="Official website shown inside MADIVA workspace" referrerpolicy="no-referrer" sandbox="allow-forms allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox allow-downloads allow-modals" allow="fullscreen" loading="eager" hidden></iframe>'
 '<div class="rw-fb" id="rw-fb" hidden><h2>Open <span id="rw-fbname"></span> on the official website</h2><p id="rw-why"></p><p>Use the button below to open the genuine official website in a new tab. Your sign-in stays with that website.</p><p id="rw-cd" style="font-weight:600"></p><div class="rw-act"><a class="rw-btn g" id="rw-open2" href="#">Open Official Portal &#8599;</a><a class="rw-btn" href="resource-centre.html">Return to MADIVA Resource Centre</a></div></div></div></div>'
 '</div></section></main><noscript><p style="padding:20px">JavaScript is required to open the resource workspace. Return to the <a href="resource-centre.html">Resource Centre</a>.</p></noscript>')
import os as _os
_EMB=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'resource_embed.json')
_emb=_j2.load(open(_EMB)) if _os.path.exists(_EMB) else {}
open(os.path.join(OUT,'assets','resource-embed.js'),'w').write('window.MDV_EMBED='+_j2.dumps(_emb)+';')
open(os.path.join(OUT,'assets','resource-workspace.css'),'w').write(RW_CSS)
open(os.path.join(OUT,'assets','resource-workspace.js'),'w').write(RW_JS)
page('resource-workspace.html','Resource Workspace | MADIVA ARTHNITI ADVISORS LLP','Open official government portals and professional resources inside the MADIVA Resource Workspace, with a secure link to the official website.','resource-workspace.html',
 '<link rel="stylesheet" href="assets/resource-workspace.css?v=20261302"><meta name="robots" content="noindex">'+RW_BODY+'<script src="assets/resource-data.js?v=20261234"></script><script src="assets/resource-embed.js?v=20261302"></script><script src="assets/resource-workspace.js?v=20261302"></script>')

open(os.path.join(OUT,'assets','promo.css'),'w').write(_promo.CSS);open(os.path.join(OUT,'assets','promo.js'),'w').write(_promo.JS)
open(os.path.join(OUT,'assets','promo-ranchi.css'),'w').write(_promo_r.CSS);open(os.path.join(OUT,'assets','promo-ranchi.js'),'w').write(_promo_r.JS)
open(os.path.join(OUT,'assets','mdv-ui.css'),'w').write(MDV_CSS);open(os.path.join(OUT,'assets','mdv-ui.js'),'w').write(MDV_JS)
print('built',len(ALLPAGES),'pages')
# rebuild4 1797250621
# rebuild285
_site_hero('apps.html','MADIVA App','MADIVA App','Install &bull; Share &bull; Scan to Install',
 [('h2','Install MADIVA App','Install','Android, iPhone and Windows','doc'),('h2','Share MADIVA App','Share','Send the app to others','user'),('h2','Scan to install','Scan to Install','Use the QR code','book'),('a','contact.html','Contact Us','Help with installation','track')],_TALK)

# ---- Client Experience Centre pages
_CXH='<link rel="stylesheet" href="assets/cx.css?v=1">'
_CXS='<script src="assets/cx.js?v=1"></script>'
body=hero('MADIVA CLIENT EXPERIENCE CENTRE','Your Feedback. Our Commitment to Excellence.','Client Experience','about')+'<main id="main" class="cx"><section class="sec"><div class="wrap"><h2>Contact Us</h2><div class="cx-grid"><div class="cx-card" id="contact"><h3>Send us a message</h3><p class="n">Fields marked * are required. Office hours: <span id="cx-oh">Monday to Saturday, 9:00 AM to 6:00 PM</span>. Your details are used only to reply to you.</p><div id="cx-contact">Loading form...</div></div><div class="cx-card"><h3>Reach us directly</h3><p class="n">Phone: <a href="tel:9051234504">9051234504</a><br>Email: <a href="mailto:info@madiva.in">info@madiva.in</a><br>Office hours: Monday to Saturday, 9:00 AM to 6:00 PM</p><p class="n">Existing clients may quote their Client ID so that we can route the message to the right team.</p></div></div></div></section><section class="sec" style="background:#F6F2E8"><div class="wrap"><h2>Share your feedback</h2><div class="cx-grid"><div class="cx-card" id="feedback"><h3>Client feedback</h3><p class="n">For existing MADIVA clients. Your Client ID and registered phone number are verified privately. Each client may submit feedback once in 30 days. Feedback is published only after review and only with your consent.</p><div id="cx-feedback">Loading form...</div></div><div><h3 style="font-family:Georgia,serif;color:#0A1830;margin-top:0">Google reviews</h3><p>Google reviews are shown separately from feedback submitted on this website.</p><div id="cx-glink"></div></div></div></div></section><section class="sec"><div class="wrap"><h2>What clients say</h2><div id="cx-prev"></div><p style="margin-top:16px"><a class="btn gold" href="client-voices.html">View MADIVA Client Voices</a></p></div></section></main>'+_CXS
page('client-experience.html','MADIVA Client Experience Centre | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Contact MADIVA ARTHNITI ADVISORS LLP, share verified client feedback and read client voices.','client-experience.html',body,_CXH)
body=hero('MADIVA CLIENT VOICES','Genuine feedback from MADIVA clients and verified Google reviews.','Client Voices','about')+'<main id="main" class="cx"><section class="sec"><div class="wrap"><h2>Featured reviews</h2><div id="cx-feat"></div></div></section><section class="sec" style="background:#F6F2E8"><div class="wrap"><h2>Google reviews</h2><div id="cx-gr"></div><div id="cx-glink" style="margin-top:14px"></div></div></section><section class="sec"><div class="wrap"><h2>Feedback from MADIVA clients</h2><div id="cx-reviews"></div><p class="cx-note" style="margin-top:16px">Client feedback is published only with the client&rsquo;s consent. Wording may be corrected for spelling only; the meaning is never changed. Phone numbers and email addresses are never shown. <a href="client-experience.html#feedback">Share your feedback</a>.</p></div></section></main>'+_CXS
page('client-voices.html','MADIVA Client Voices | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Verified client feedback and Google reviews for MADIVA ARTHNITI ADVISORS LLP, a tax and compliance advisory firm in Kolkata.','client-voices.html',body,_CXH)
ALLPAGES.extend(['client-experience.html','client-voices.html']) if 'client-experience.html' not in ALLPAGES else None

# ---- generic premium hero card for remaining plain-hero pages
def _generic_hero():
    import gst_center as _G, html as _H
    skip={'404.html','account.html','client-dashboard.html','client-login.html','client-portal.html','client-signup.html','company-search.html','credits.html','disclaimer.html','privacy.html','terms.html','profile.html','qr.html','offline.html','legal.html','information-security.html'}
    ics=['book','scale','doc','track','user','ret']
    for fn in sorted(os.listdir(OUT)):
        if not fn.endswith('.html') or fn in skip or fn.startswith('google'): continue
        p=os.path.join(OUT,fn);h=open(p,encoding='utf-8').read()
        if 'cg-card' in h: continue
        m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>(.*?)</h1>(<p class="lead">.*?</p>)</div></section>',h,re.S)
        if not m: continue
        title=m.group(3);rest=h[m.end():]
        hs=[]
        for t in re.findall(r'<h2>([^<]{3,60})</h2>',rest):
            if t not in hs and 'Official sources' not in t: hs.append(t)
        hs=hs[:4]
        tiles=''
        for i,t in enumerate(hs):
            h=h.replace('<h2>%s</h2>'%t,'<h2 id="gh-%d">%s</h2>'%(i,t),1)
            tiles+='<a href="#gh-%d"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>Go to section</span></a>'%(i,_G.IC[ics[i]],t)
        for lab,href,ic,sub in [('All Services','services.html','book','Full service directory'),('Compliance Calendar','master-compliance-calendar.html','track','Verified due dates'),('Resource Centre','resource-centre.html','scale','Official portals'),('Contact Us','contact.html','user','Talk to our team')]:
            if tiles.count('<a ')>=4: break
            tiles+='<a href="%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>'%(href,_G.IC[ic],lab,sub)
        pill='Knowledge Centre' if fn.startswith('insight') or fn in('insights.html','legal-library.html','tools.html','state-tax-guide.html') else 'Professional Services'
        sub=re.sub(r'<[^>]+>','',m.group(4)).strip()
        card='<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>%s</p><span class="cg-pill">%s</span></div><div class="cg-tiles">%s</div><div class="cg-ft"><b>Talk to MADIVA</b><br>Office hours Monday to Saturday, 9:00 AM to 6:00 PM. Call 9051234504 or write to info@madiva.in.</div></div>'%(title,sub,pill,tiles)
        m=re.search(r'<section class="phero"([^>]*)><div class="wrap">(.*?)<h1>(.*?)</h1>(<p class="lead">.*?</p>)</div></section>',h,re.S)
        h=h[:m.start()]+'<section class="phero"%s><div class="wrap cg-hero2"><div>%s<h1>%s</h1>%s</div><div>%s</div></div></section>'%(m.group(1),m.group(2),m.group(3),m.group(4),card)+h[m.end():]
        open(p,'w',encoding='utf-8').write(h);print('hero',fn)
_generic_hero()

# ---------------- PREMIUM GLOBAL FOOTER BAR (build/deployment timestamp, IST) ----------------
def _global_footer_pass():
    import datetime as _dt, glob as _gl, json as _js
    IST=_dt.timezone(_dt.timedelta(hours=5,minutes=30))
    now=_dt.datetime.now(_dt.timezone.utc).astimezone(IST)
    h12=now.strftime('%I').lstrip('0') or '12'
    stamp='%s | %s:%s %s IST'%(now.strftime('%d-%m-%Y'),now.strftime('%I'),now.strftime('%M'),now.strftime('%p'))
    iso=now.strftime('%Y-%m-%dT%H:%M:%S+05:30')
    css=('<style id="mdv-meta-css">.mdv-meta{background:#0A1830;color:#F6F2E8;border-top:3px solid #B8892B;font-family:Georgia,"Times New Roman",serif;font-size:10px;line-height:1.5;letter-spacing:.03em;margin:0;padding:0}'
     '.mdv-meta .mm-r1{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:8px 24px;max-width:1240px;margin:0 auto;padding:12px 20px 10px}'
     '.mdv-meta .mm-r2{background:#0E1F3D;border-top:1px solid rgba(184,137,43,.45);padding:9px 20px 80px;text-align:center;font-size:10px;line-height:1.5;color:#E8ECF5;letter-spacing:.03em}.mdv-meta .mm-r2 p{margin:0 auto;max-width:1240px}'
     '.mdv-meta .mm-r1>p{margin:0;font-size:10px;white-space:nowrap}.mdv-meta .mm-c{text-align:center}.mdv-meta .mm-r1>p.mm-c{font-size:8px;letter-spacing:.02em;opacity:.9}.mdv-meta .mm-c time{font-size:8px}.mdv-meta .mm-rt{text-align:right}'
     '.mdv-meta b{color:#DDB760;font-weight:600}.mdv-meta time{color:#FFFDF8}'
     '.mdv-slim{padding-bottom:16px!important}'
     '.mdv-live{display:inline-flex;align-items:center;gap:6px;flex:0 0 auto;margin:0 8px;padding:4px 10px;border-radius:999px;font:700 11px/1 Arial,Helvetica,sans-serif;letter-spacing:.08em;color:#fff;white-space:nowrap;animation:mdvLiveBg 8s linear infinite}.mdv-live i{width:8px;height:8px;border-radius:50%;background:#fff;display:inline-block;animation:mdvLiveDot 1.2s ease-in-out infinite}.mdv-live small{font-size:9px;font-weight:600;opacity:.9;letter-spacing:.04em}'
     '@keyframes mdvLiveBg{0%{background:#0F9D58}25%{background:#B8892B}50%{background:#D93025}75%{background:#1A73E8}100%{background:#0F9D58}}@keyframes mdvLiveDot{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.25;transform:scale(.6)}}@media(max-width:600px){.mdv-live small{display:none}.mdv-live{margin:0 4px;padding:4px 8px}}@media(prefers-reduced-motion:reduce){.mdv-live,.mdv-live i{animation:none}.mdv-live{background:#0F9D58}}'
     '.mdv-socrow{background:#0A1830;border-top:1px solid rgba(184,137,43,.45);padding:22px 16px 20px;margin:0}.mdv-socrow ul{list-style:none;margin:0 auto;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:14px;max-width:1240px}.mdv-socrow li{margin:0;padding:0}'
     '.mdv-socrow a{width:46px;height:46px;border:1.5px solid #D6B36A;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#D6B36A;text-decoration:none;background:radial-gradient(circle at 30% 25%,rgba(255,255,255,.14),rgba(255,255,255,.02) 60%);box-shadow:0 0 0 4px rgba(214,179,106,.10),0 6px 16px rgba(0,0,0,.28);transition:transform .25s,background .25s,color .25s}.mdv-socrow a svg{width:20px;height:20px}'
     '.mdv-socrow a:hover,.mdv-socrow a:focus-visible{background:linear-gradient(135deg,#F1D58F,#D6B36A 55%,#B8913F);color:#0B1933;transform:translateY(-3px);outline:none}'
     '@media(max-width:600px){.mdv-socrow{padding:18px 12px 16px}.mdv-socrow ul{gap:10px}.mdv-socrow a{width:42px;height:42px}}@media(prefers-reduced-motion:reduce){.mdv-socrow a{transition:none}}'
     '.mdv-top{position:fixed;right:14px;bottom:14px;z-index:9980;width:52px;height:52px;border-radius:50%;border:0;background:#D9D9D9;color:#0A1830;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;font:600 13px/1 Arial,Helvetica,sans-serif;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .25s,transform .25s,background .2s,visibility .25s;box-shadow:0 2px 8px rgba(0,0,0,.35);padding:0}'
     '.mdv-top.on{opacity:1;visibility:visible;transform:none}.mdv-top:hover,.mdv-top:focus-visible{background:#EDEDED;transform:translateY(-2px)}.mdv-top:focus-visible{outline:2px solid #B8892B;outline-offset:2px}.mdv-top svg{display:block;margin-bottom:1px}.mdv-top span{display:block}'
     '@media(max-width:980px){.mdv-meta .mm-r1{grid-template-columns:1fr;justify-items:center;text-align:center;gap:3px;padding:10px 12px 8px}.mdv-meta .mm-r2{padding:8px 12px 80px}.mdv-meta .mm-c,.mdv-meta .mm-rt{text-align:center}}'
     '@media(prefers-reduced-motion:reduce){.mdv-top{transition:none}}</style>')
    _lk=lambda href,lab,svg,ext=False:'<li><a href="%s" aria-label="%s" title="%s"%s>%s</a></li>'%(href,lab,lab,' target="_blank" rel="noopener noreferrer"' if ext else '',svg)
    _sd=dict(SOCIAL)
    socrow=('<section class="mdv-socrow" id="mdv-socrow" aria-label="Contact and social links"><ul>'+_lk(WA,'WhatsApp',raw(WAI,20),True)+_lk('tel:+91'+C['phone'],'Call',raw(PHI,20))+_lk('mailto:'+C['email'],'Email',raw(MLI,20))+_lk(MAP,'Location',raw(PIN,20),True)+''.join(_lk(_sd[n],n,ICON[n],True) for n in ('Facebook','Instagram','LinkedIn') if _sd.get(n,'').startswith('https://'))+'</ul></section>')
    brand='MADIVA ARTHNITI ADVISORS&trade; LLP'
    bar=socrow+('<footer class="mdv-meta" id="mdv-meta" aria-label="Copyright and website information"><div class="mm-r1">'
     '<p>&copy; <span id="mdv-yr">%s</span> %s. All Rights Reserved.</p>'
     '<p class="mm-c">Website Last Updated: <time datetime="%s">%s</time></p>'
     '<p class="mm-rt">Designed &amp; Developed by <b>MADIVA &amp; JHA</b></p></div>'
     '<div class="mm-r2"><p>Responsive website, best viewed on the current versions of Microsoft Edge, Google Chrome, Mozilla Firefox and Safari on desktop, tablet and mobile.</p></div></footer>'
     '<button type="button" class="mdv-top" id="mdv-top" aria-label="Back to top" title="Back to top"><svg width="16" height="10" viewBox="0 0 16 10" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 8l6-6 6 6"/></svg><span>Top</span></button>'
     '<script>(function(){try{var y=document.getElementById("mdv-yr");if(y)y.textContent=new Date().getFullYear();var b=document.getElementById("mdv-top");if(!b)return;function f(){b.classList.toggle("on",(window.pageYOffset||document.documentElement.scrollTop)>320)}window.addEventListener("scroll",f,{passive:true});f();b.addEventListener("click",function(){var r=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;window.scrollTo({top:0,behavior:r?"auto":"smooth"})})}catch(e){}})();</script>')%(str(now.year),brand,iso,stamp)
    bar+='<script id="mdv-live-js">(function(){try{function add(){var n=document.querySelector(".nt-in");if(!n||n.querySelector(".mdv-live"))return;var w=n.querySelector(".nt-win");if(!w)return;var e=document.createElement("span");e.className="mdv-live";e.setAttribute("title","Live updates, 24/7, 365 days");e.innerHTML="<i></i>LIVE <small>24/7</small>";n.insertBefore(e,w)}add();new MutationObserver(add).observe(document.documentElement,{childList:true,subtree:true})}catch(x){}})();</script>'
    n=0
    for p in _gl.glob(os.path.join(OUT,'**','*.html'),recursive=True):
        if os.path.basename(p).startswith('google'): continue
        h=open(p,encoding='utf-8').read()
        if '</body>' not in h: continue
        if os.path.basename(p)!='contact.html': h=re.sub(r'<div class="cx-strip".*?</div>','',h,flags=re.S)
        h=re.sub(r'<section class="mdv-socrow".*?</section>','',h,flags=re.S)
        h=re.sub(r'<script id="mdv-live-js">.*?</script>','',h,flags=re.S)
        h=re.sub(r'<style id="mdv-meta-css">.*?</style>','',h,flags=re.S)
        h=re.sub(r'<footer class="mdv-meta" id="mdv-meta".*?<button type="button" class="mdv-top".*?</button><script>.*?</script>','',h,flags=re.S)
        h=re.sub(r'(<footer class="mdv-slim"[^>]*><div class="wrap"><p>)&copy; <span id="yr">2026</span> .*?&middot; (?=<a href="legal.html">)',r'\1',h,count=1,flags=re.S)
        i=h.rindex('</body>')
        h=h[:i]+bar+h[i:]
        j=h.index('</head>') if '</head>' in h else -1
        if j>=0: h=h[:j]+css+h[j:]
        open(p,'w',encoding='utf-8').write(h); n+=1
    open(os.path.join(OUT,'build-info.json'),'w').write(_js.dumps({'last_updated_ist':stamp,'iso':iso,'source':'deployment build'}))
    print('footer bar',n,'pages',stamp)
_global_footer_pass()
import seo_config as _SEO
_seo_problems,_seo_warns=_SEO.finalize(OUT,SITE_URL)
if _seo_problems and os.environ.get('SEO_STRICT','1')=='1': raise SystemExit('SEO check failed: '+'; '.join(_seo_problems))

# ---------------- BRAND STANDARD POST-PASS (final brand display rule) ----------------
# Public display name is MADIVA everywhere. The full name MADIVA ARTHNITI ADVISORS(TM) LLP is kept only on About Us and Legal.
# Structured-data legalName / alternateName are not displayed and keep the registered name.
import glob as _g, os as _o
_BR=re.compile(r'MADIVA(?: |%20)ARTHNITI(?:(?: |%20)ADVISORS(?:&trade;|\u2122|™)?)?(?:(?: |%20)LLP)?')
_LEG=re.compile(r'Legal entity: MADIVA ARTHNITI ADVISORS LLP, a Limited Liability Partnership\.')
_KEEP=re.compile(r'"(?:legalName|alternateName)": (?:"[^"]*"|\[[^\]]*\])')
def _brand(t):
    t=_LEG.sub('MADIVA is a Limited Liability Partnership.',t)
    keep=[]
    def hold(m): keep.append(m.group(0)); return '\x00K%d\x00'%(len(keep)-1)
    t=_KEEP.sub(hold,t)
    t=_BR.sub('MADIVA',t)
    return re.sub('\x00K(\\d+)\x00',lambda m:keep[int(m.group(1))],t)
_SKIP=('about.html','legal.html')
for _n_ in _SKIP:  # About/Legal: full name only inside <main>; header, footer, meta, popups use MADIVA
    _f=_o.path.join(OUT,_n_); _t=open(_f,encoding='utf8').read(); _a=_t.find('<main'); _b=_t.find('</main>')+7
    _t=_brand(_t[:_a])+_t[_a:_b]+_brand(_t[_b:]); open(_f,'w',encoding='utf8').write(_t)
for _f in _g.glob(_o.path.join(OUT,'**','*'),recursive=True):
    if not _o.path.isfile(_f) or _o.path.basename(_f) in _SKIP or _o.path.relpath(_f,OUT) in _SKIP: continue
    if not _f.endswith(('.html','.js','.json','.webmanifest','.vcf','.xml','.txt')): continue
    try: _t=open(_f,encoding='utf8').read()
    except Exception: continue
    _n=_brand(_t)
    if _n!=_t: open(_f,'w',encoding='utf8').write(_n)

# ---------------- PUBLIC SITE SEARCH (home page search bar) ----------------
import sitesearch as _ss
print('site search: indexed', _ss.run(OUT, '20261229'), 'entries')

# ---- Home page: LinkedIn company page section, placed below the home page content, above the footer
def _home_linkedin():
    f=os.path.join(OUT if 'OUT' in globals() else 'dist','index.html')
    s=open(f,encoding='utf8').read()
    if 'id="li-home"' in s: return
    i=s.find('<footer')
    if i<0: return
    sec=('<style>#li-home .qa-card{display:flex;align-items:center;gap:16px;max-width:520px;margin:0 auto;padding:16px 20px}#li-home .qa-t{flex:1}#li-home .qa-go{margin-left:auto}@media(max-width:480px){#li-home .qa-card{gap:12px;padding:14px}}</style>'
         '<section class="sec" id="li-home" aria-label="MADIVA on LinkedIn"><div class="wrap" style="max-width:720px">'
         '<h2 style="text-align:center;margin:0 0 6px">Follow MADIVA on LinkedIn</h2>'
         '<p style="text-align:center;margin:0 0 16px;color:#5c667a">Tax, GST and compliance updates from our practice.</p>'
         +LI_CARD+'</div></section>')
    s=s[:i]+sec+s[i:]
    open(f,'w',encoding='utf8').write(s)
# _home_linkedin()  # removed from home page at owner request
