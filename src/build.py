# -*- coding: utf-8 -*-
import os, html, json
exec(open(os.path.join(os.path.dirname(__file__),'content.py'),encoding='utf-8').read())
OUT=os.path.join(os.path.dirname(__file__),'..','dist')
SITE_URL=os.environ.get('SITE_URL','').rstrip('/')   # e.g. https://USERNAME.github.io/madiva-advisors
e=html.escape
C=CFG
WA='https://wa.me/%s?text=%s'%(C['wa'],'Hello%20MADIVA%20ARTHNITI%20ADVISORS%20LLP%2C%20I%20would%20like%20to%20make%20an%20enquiry.')
MAP='https://www.google.com/maps/search/?api=1&query='+'Holding+No+366+Malipara+Santanu+Bastralay+Boral+Kolkata+700154'
MAPEMBED='https://maps.google.com/maps?q=Boral%2C%20Kolkata%20700154&output=embed'
def ic(k,s=24): return '<svg class="ic" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'%(s,s,ICONS[k])
PH='<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
WAI='<path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c.5 2.5 2.5 4.5 5 5l1-1.5-2-1-1 .8c-.8-.4-1.5-1.1-1.9-1.9l.8-1-1-2z"/>'
MLI='<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'
def raw(p,s=20): return '<svg class="ic" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'%(s,s,p)
NAV=[('index.html','Home'),('about.html','About Us'),('services.html','Services'),('contact.html','Contact Us')]
SVC_MENU=[('gst-consultancy.html','GST'),('income-tax.html','Income Tax'),('tds.html','TDS & TCS'),('accounting-bookkeeping.html','Accounting'),('audit-financial-reporting.html','Audit & Reporting'),('roc-mca-compliance.html','ROC / MCA'),('llp-company-incorporation.html','LLP & Company Incorporation')]
def canon(fn): return '<link rel="canonical" href="%s/%s">'%(SITE_URL,fn if fn!='index.html' else '') if SITE_URL else ''
def head(fn,title,desc,extra=''):
    og='<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:image" content="%s/assets/og-image.jpg"><meta name="twitter:card" content="summary_large_image">'%(e(title),e(desc),SITE_URL) if SITE_URL else ''
    ld=json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","description":TAGLINE,"logo":SITE_URL+"/assets/logo.png","name":C['name'],"telephone":'+91'+C['phone'],"email":C['email'],
      "address":{"@type":"PostalAddress","streetAddress":C['addr1'],"addressLocality":C['city'],"postalCode":C['pin'],"addressRegion":C['state'],"addressCountry":"IN"},
      "areaServed":"Kolkata, West Bengal, India"}) if fn=='index.html' else ''
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
     '<title>%s</title><meta name="description" content="%s">%s%s<meta name="theme-color" content="#14284B">'
     '<link rel="icon" href="assets/favicon.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png"><link rel="stylesheet" href="assets/style.css">%s%s</head><body>')%(e(title),e(desc),canon(fn),og,'<script type="application/ld+json">%s</script>'%ld if ld else '',extra)
def header(cur):
    items=''
    for f,n in NAV:
        if f=='services.html':
            sub=''.join('<a href="%s">%s</a>'%(a,b) for a,b in SVC_MENU)
            items+='<li class="has-sub"><a href="services.html"%s>%s</a><div class="sub">%s</div></li>'%(' aria-current="page"' if cur in [x[0] for x in SVC_MENU]+['services.html'] else '',n,sub)
        else: items+='<li><a href="%s"%s>%s</a></li>'%(f,' aria-current="page"' if f==cur else '',n)
    return ('<a class="skip" href="#main">Skip to content</a><header class="hd"><div class="wrap hd-in"><a class="brand" href="index.html" aria-label="MADIVA ARTHNITI ADVISORS LLP - Home"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP logo" width="52" height="52"><span><b>MADIVA ARTHNITI</b> <small>ADVISORS LLP</small></span></a>'
     '<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>'
     '<nav id="nav"><ul>%s</ul><a class="btn gold sm" href="tel:+91%s">%s Call</a></nav></div></header>')%(items,C['phone'],raw(PH,16))
def footer():
    cols=''.join('<li><a href="%s">%s</a></li>'%(a,b) for a,b in SVC_MENU)
    return ('<footer class="ft"><div class="wrap"><div class="ft-g"><div><img src="assets/logo.png" alt="" width="64" height="64"><p class="ft-n">%s</p><p class="muted">(Formerly known as %s)</p><p class="muted">LLPIN: %s<br>GSTIN: %s</p><p class="tag">'+TAGLINE+'</p></div>'
     '<div><h4>Services</h4><ul>%s</ul></div><div><h4>Company</h4><ul><li><a href="about.html">About Us</a></li><li><a href="contact.html">Contact Us</a></li><li><a href="profile.html">Company Profile</a></li><li><a href="qr.html">Profile QR Code</a></li></ul></div>'
     '<div><h4>Contact</h4><p>%s</p><p><a href="tel:+91%s">%s</a><br><a href="mailto:%s">%s</a></p><p><a href="%s" rel="noopener" target="_blank">WhatsApp us</a></p></div></div>'
     '<p class="disc">%s</p><p class="copy">&copy; <span id="yr">2026</span> %s. All rights reserved.</p></div></footer>'
     '<div class="dock"><a href="tel:+91%s">%s<span>Call</span></a><a href="%s" target="_blank" rel="noopener">%s<span>WhatsApp</span></a><a href="mailto:%s">%s<span>Email</span></a></div>'
     '<script src="assets/config.js"></script><script src="assets/site.js"></script></body></html>')%(C['name'],C['former'],C['llpin'],C['gstin'],cols,e(C['addr']),C['phone'],C['phone_disp'],C['email'],C['email'],WA,e(DISCLAIMER),C['name'],C['phone'],raw(PH),WA,raw(WAI),C['email'],raw(MLI))
def hero(h1,intro,crumb=None,icon=None):
    return '<section class="phero"><div class="wrap">%s<h1>%s</h1><p class="lead">%s</p></div></section>'%('<p class="crumb"><a href="index.html">Home</a> / %s</p>'%crumb if crumb else '',h1,intro)
def cta():
    return ('<section class="cta"><div class="wrap cta-in"><div><h2>Talk to us about your requirement</h2><p>Share your question on WhatsApp or call us. We reply during office hours.</p></div>'
     '<div class="cta-b"><a class="btn gold" href="%s" target="_blank" rel="noopener">%s WhatsApp</a><a class="btn ghost" href="tel:+91%s">%s %s</a><a class="btn ghost" href="contact.html">Send enquiry</a></div></div></section>')%(WA,raw(WAI,18),C['phone'],raw(PH,18),C['phone_disp'])
def write(fn,body): open(os.path.join(OUT,fn),'w',encoding='utf-8').write(body)
pages_all=['index.html','about.html','services.html','contact.html','profile.html','qr.html']+list(PAGES)

# HOME
t='MADIVA ARTHNITI ADVISORS LLP | Tax, GST and Compliance, Kolkata'
d='Tax, GST, TDS, accounting, audit support and ROC/MCA compliance for businesses and individuals in Kolkata. MADIVA ARTHNITI ADVISORS LLP (LLPIN ACE-8422).'
cards=''.join('<a class="card" href="%s">%s<h3>%s</h3><p>%s</p><span class="more">Learn more &rarr;</span></a>'%(p,ic(i),a,b) for a,b,i,p in SERVICES)
b=head('index.html',t,d)+header('index.html')+('<main id="main"><section class="hero"><div class="wrap hero-in"><div><p class="eyebrow">Kolkata &middot; Tax, Compliance and Accounting</p><h1>Clear numbers. Timely filings. <em>Practical advice.</em></h1>'
 '<p class="lead">We help businesses and individuals with GST, income tax, TDS, accounting, audit support and company and LLP compliance, with partner-led delivery and 21+ years of combined partner experience.</p>'
 '<div class="hero-b"><a class="btn gold" href="%s" target="_blank" rel="noopener">%s WhatsApp Enquiry</a><a class="btn ghost" href="tel:+91%s">%s Call Now</a></div></div>'
 '<div class="hero-card"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP" width="170" height="170"><p class="hc-n">%s</p><p class="hc-s">LLPIN %s</p><ul><li>GST and Income Tax</li><li>TDS / TCS</li><li>Accounting and Financial Statements</li><li>ROC / MCA and LLP Matters</li></ul></div></div></section>'
 '<section class="sec"><div class="wrap"><p class="eyebrow dk">What we do</p><h2>Our Services</h2><div class="grid">%s</div></div></section>'
 '<section class="stats"><div class="wrap"><div class="sg">'+''.join('<div><b>%s</b><span>%s</span><small>%s</small></div>'%s for s in STATS)+'</div><p class="note">Drawn from the firm\'s compliance tracker; round figures, approximate.</p></div></section>'
 '<section class="sec alt"><div class="wrap two"><div><p class="eyebrow dk">What sets us apart</p><h2>One firm. Every compliance. Partner-led.</h2><p>Compliance is not paperwork. It is the discipline that protects a business, its owners and its reputation.</p></div>'
 '<ul class="ticks">'+''.join('<li>%s</li>'%x for x in APART)+'</ul></div></section>'
 '<section class="banner"><picture><source media="(max-width:700px)" srcset="assets/brand-mobile.jpg"><img src="assets/brand-desktop.jpg" alt="MADIVA ARTHNITI ADVISORS LLP: Tax, GST, Accounts, Audit Support, Corporate Compliance" loading="lazy"></picture></section>'
 '%s</main>')%(WA,raw(WAI,18),C['phone'],raw(PH,18),C['name'],C['llpin'],cards,cta())+footer()
write('index.html',b)

# ABOUT
def ul(items): return ''.join('<span>%s</span>'%x for x in items)
team=''.join('<div class="person"><div class="av">%s</div><h3>%s</h3>%s<p class="exp">%s</p><p>%s</p></div>'%(''.join(w[0] for w in p['name'].split()[:2]),p['name'],('<p class="role">%s</p>'%p['role'] if p['role'] and not p['role'].startswith('[') else ''),p['exp'],p['bio']) for p in TEAM)
vals=''.join('<div class="hcard"><h3>%s</h3><p>%s</p></div>'%v for v in VALUES)
models=''.join('<div class="hcard"><h3>%s</h3><p>%s</p></div>'%v for v in MODELS)
prom=''.join('<div class="pr"><b>%02d</b><h4>%s</h4><p>%s</p></div>'%(n+1,a.upper() if False else a,t) for n,(a,t) in enumerate(PROMISES))
b=head('about.html','About Us | MADIVA ARTHNITI ADVISORS LLP, Kolkata','About MADIVA ARTHNITI ADVISORS LLP: our story, name, vision, mission, values and leadership. Partner-led tax, GST, accounts, audit support and corporate compliance in Kolkata.')+header('about.html')+hero('About Us','One firm. Every compliance. Partner-led.','About Us')+('<main id="main"><section class="sec"><div class="wrap two"><div><h2>Our story and our name</h2>'
 '<p>%s is a Kolkata-based professional consultancy offering integrated services in direct and indirect taxation, accounting and financial reporting, audit support, and corporate and LLP compliance. We act as a single point of responsibility for our clients\' recurring statutory obligations, and for the moments that matter: new registrations, departmental notices, changes in constitution and bank finance.</p>'
 '<p>The firm began as %s, building on the professional practice of its founding partner. As the practice grew in scope and in the range of clients it served, the partners adopted a name that better reflects the firm\'s purpose. With the approval of the Registrar of Companies, the firm is now %s; its LLP identity, GST registration, partners and commitments to clients remain unchanged.</p><p>%s</p></div>'
 '<div class="facts"><h3>Firm details</h3><dl><dt>Name</dt><dd>%s</dd><dt>Formerly</dt><dd>%s</dd><dt>Constitution</dt><dd>Limited Liability Partnership</dd><dt>LLPIN</dt><dd>%s</dd><dt>GSTIN</dt><dd>%s (West Bengal)</dd><dt>Registered office</dt><dd>%s</dd></dl></div></div></section>'
 '<section class="sec alt"><div class="wrap two vm"><div class="vmc"><p class="eyebrow dk">Our vision</p><p>To be recognised as one of the most trusted tax, finance and compliance consultancies for growing businesses in eastern India.</p></div><div class="vmc"><p class="eyebrow dk">Our mission</p><p>To simplify taxation, accounting and regulatory compliance through sound judgement, systematic processes and dependable, personal support.</p></div></div></section>'
 '<section class="sec"><div class="wrap"><h2>Our values</h2><div class="hgrid">%s</div></div></section>'
 '<section class="sec alt"><div class="wrap"><h2>Leadership</h2><div class="team">%s</div></div></section>'
 '<section class="sec"><div class="wrap"><h2>Whom we serve</h2><div class="chips l">%s</div><h2>Industries we know</h2><div class="chips l">%s</div><h2>GST footprint: eleven states</h2><div class="chips l">%s</div><p class="muted">Figures are approximate. In keeping with our duty of confidentiality, no client is named.</p></div></section>'
 '<section class="sec alt"><div class="wrap"><h2>How we work</h2><div class="hgrid">%s</div><div class="flow">Understand &rarr; Scope &rarr; Onboard &rarr; Validate &rarr; Review &rarr; File &rarr; Track</div>'
 '<p class="muted">Quality and confidentiality: law checked for the period; reconciled before filing; partner maker-checker review; every working documented; data used only for your work; nothing shared without consent. Technology: TallyPrime, Excel with control checks, government portals and digital signatures.</p></div></section>'
 '<section class="sec"><div class="wrap"><h2>Six promises we keep</h2><div class="prg">%s</div></div></section>%s</main>')%(C['name'],C['former'],C['name'],ARTHNITI,C['name'],C['former'],C['llpin'],C['gstin'],e(C['addr']),vals,team,ul(SERVE),ul(INDUSTRIES),ul(STATES),models,prom,cta())+footer()
write('about.html',b)

# SERVICES
b=head('services.html','Our Services | MADIVA ARTHNITI ADVISORS LLP, Kolkata','GST, income tax, TDS and TCS, accounting, financial statements, audit support, ROC/MCA compliance, DSC and company or LLP incorporation in Kolkata.')+header('services.html')+hero('Our Services','Tax, accounting and compliance services under one roof.','Services')+'<main id="main"><section class="sec"><div class="wrap"><div class="grid">%s</div></div></section>%s</main>'%(cards,cta())+footer()
write('services.html',b)

# SERVICE PAGES
for fn,p in PAGES.items():
    hs=''.join('<div class="hcard"><h3>%s</h3><p>%s</p></div>'%(a,b) for a,b in p['handles'])
    ds=''.join('<li>%s</li>'%x for x in p['docs'])
    fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in p['faq'])
    side=''.join('<li><a href="%s"%s>%s</a></li>'%(a,' class="on"' if a==fn else '',b) for a,b in SVC_MENU)
    faqld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]})
    b=head(fn,p['title'],p['desc'],'<script type="application/ld+json">%s</script>'%faqld)+header(fn)+hero(p['h1'],p['intro'],'<a href="services.html">Services</a> / '+p['nav'])+('<main id="main"><section class="sec"><div class="wrap layout"><div><h2>What we handle</h2><div class="hgrid">%s</div><h2>Documents usually needed</h2><ul class="ticks">%s</ul><h2>Common questions</h2>%s</div>'
      '<aside><div class="side"><h4>Our services</h4><ul>%s</ul></div><div class="side gold-b"><h4>Need help?</h4><p>Message us your question.</p><a class="btn gold sm" href="%s" target="_blank" rel="noopener">WhatsApp</a> <a class="btn ghost-d sm" href="tel:+91%s">Call</a></div></aside></div></section>%s</main>')%(hs,ds,fq,side,WA,C['phone'],cta())+footer()
    write(fn,b)

# CONTACT
b=head('contact.html','Contact Us | MADIVA ARTHNITI ADVISORS LLP, Kolkata','Contact MADIVA ARTHNITI ADVISORS LLP, Boral, Kolkata. Call, WhatsApp, email or send an enquiry.')+header('contact.html')+hero('Contact Us','Call, message or send an enquiry. We reply during office hours.','Contact Us')+('<main id="main"><section class="sec"><div class="wrap two"><div>'
 '<div class="cbox"><a href="tel:+91%s">%s<span><small>Call</small>%s</span></a><a href="%s" target="_blank" rel="noopener">%s<span><small>WhatsApp</small>%s</span></a><a href="mailto:%s">%s<span><small>Email</small>%s</span></a><a href="%s" target="_blank" rel="noopener">%s<span><small>Address</small>%s</span></a></div>'
 '%s</div>'
 '<form id="enq" class="form" novalidate><h2>Send an enquiry</h2><p class="muted">Do not enter PAN, Aadhaar, passwords or bank details here. Your enquiry reaches us by email through a free form service, or opens in WhatsApp for you to send.</p>'
 '<label>Name<input name="name" required maxlength="80" autocomplete="name"></label><label>Mobile<input name="phone" required inputmode="tel" maxlength="15" autocomplete="tel" placeholder="10-digit mobile"></label>'
 '<label>Email (optional)<input name="email" type="email" maxlength="100" autocomplete="email"></label>'
 '<label>Service<select name="service"><option>General enquiry</option>%s</select></label><label>Message<textarea name="message" required rows="4" maxlength="1000"></textarea></label>'
 '<input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn gold" type="submit">Send enquiry</button><p id="fmsg" role="status" class="fmsg"></p></form></div></section>'
 '<section class="sec alt"><div class="wrap"><h2>Find us</h2><div class="map"><iframe title="Map" src="%s" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p><a class="btn navy sm" href="%s" target="_blank" rel="noopener">Open in Google Maps</a></p><p class="muted">%s</p></div></section></main>')%(
 C['phone'],raw(PH),C['phone_disp'],WA,raw(WAI),'Chat on WhatsApp',C['email'],raw(MLI),C['email'],MAP,raw('<path d="M12 21s7-6 7-11a7 7 0 1 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>'),'Boral, Kolkata 700154',('<p class="muted">Office hours: %s</p>'%C['hours'] if not C['hours'].startswith('[') else ''),''.join('<option>%s</option>'%a for a,_,_,_ in SERVICES),MAPEMBED,MAP,e(C['addr']))+footer()
write('contact.html',b)

# PROFILE (digital business card)
b=head('profile.html','Company Profile | MADIVA ARTHNITI ADVISORS LLP','Company profile and digital business card of MADIVA ARTHNITI ADVISORS LLP: contact, address, LLPIN, GSTIN and services.')+header('profile.html')+hero('Company Profile','Digital business card','Company Profile')+('<main id="main"><section class="sec"><div class="wrap"><div class="card-p"><img src="assets/logo.png" alt="" width="120" height="120"><h2>%s</h2><p class="muted">(Formerly known as %s)</p>'
 '<dl><dt>LLPIN</dt><dd>%s</dd><dt>GSTIN</dt><dd>%s</dd><dt>Address</dt><dd>%s</dd><dt>Phone / WhatsApp</dt><dd>%s</dd><dt>Email</dt><dd>%s</dd></dl>'
 '<div class="cta-b"><a class="btn gold" href="tel:+91%s">Call</a><a class="btn gold" href="%s" target="_blank" rel="noopener">WhatsApp</a><a class="btn navy" href="%s" target="_blank" rel="noopener">Directions</a><a class="btn navy" href="madiva-contact.vcf" download>Save Contact</a><a class="btn ghost-d" href="company-profile.pdf" download>Download Profile (PDF)</a></div>'
 '<h3>Services</h3><div class="chips">%s</div></div></div></section></main>')%(C['name'],C['former'],C['llpin'],C['gstin'],e(C['addr']),C['phone_disp'],C['email'],C['phone'],WA,MAP,''.join('<span>%s</span>'%a for a,_,_,_ in SERVICES))+footer()
write('profile.html',b)

# QR page (client-side generation from live URL)
b=head('qr.html','Company Profile QR Code | MADIVA ARTHNITI ADVISORS LLP','Scan to open the company profile of MADIVA ARTHNITI ADVISORS LLP.')+header('qr.html')+hero('Company Profile QR Code','Scan to open our company profile and save our contact.','QR Code')+('<main id="main"><section class="sec"><div class="wrap" style="text-align:center"><canvas id="qrc" width="480" height="480" style="max-width:100%;border:1px solid #ddd;border-radius:12px"></canvas><p class="muted" id="qrurl"></p><p><a class="btn gold" id="dl" href="qr.html" download="MADIVA_Profile_QR.png">Download QR (PNG)</a> <a class="btn navy" href="profile.html">Open profile page</a></p></div></section></main>'
 '<script src="assets/qrcode.js"></script><script src="assets/qr-page.js"></script>')+footer()
write('qr.html',b)

# 404, robots, sitemap
write('404.html',head('404.html','Page not found | MADIVA ARTHNITI ADVISORS LLP','Page not found')+header('')+hero('Page not found','The page you are looking for does not exist.')+'<main id="main"><section class="sec"><div class="wrap"><a class="btn gold" href="index.html">Go to Home</a></div></section></main>'+footer())
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\n'+('Sitemap: %s/sitemap.xml\n'%SITE_URL if SITE_URL else ''))
if SITE_URL:
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>%s/%s</loc></url>'%(SITE_URL,'' if f=='index.html' else f) for f in pages_all if f!='qr.html')+'</urlset>')
# vCard
v=['BEGIN:VCARD','VERSION:3.0','FN:%s'%C['name'],'ORG:%s'%C['name'],'TEL;TYPE=WORK,VOICE:+91%s'%C['phone'],'EMAIL;TYPE=WORK:%s'%C['email'],
 'ADR;TYPE=WORK:;;%s;%s;%s;%s;India'%(C['addr1'].replace(',',r'\,'),C['city'],C['state'],C['pin']),'END:VCARD']
open(OUT+'/madiva-contact.vcf','w').write('\r\n'.join(v)+'\r\n')
if SITE_URL:
    try:
        import qrcode
        q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=14,border=4)
        q.add_data(SITE_URL+'/profile.html'); q.make(fit=True)
        q.make_image(fill_color='#14284B',back_color='white').save(OUT+'/assets/profile-qr.png')
    except ImportError:
        print('qrcode module missing: static QR PNG skipped (qr.html still works)')
print('built',len(pages_all)+1)
