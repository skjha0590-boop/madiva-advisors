#!/usr/bin/env python3
"""Post-deployment check. Usage: python3 tools/verify_live.py https://USERNAME.github.io/REPO
Checks every page (HTTP 200), exact firm details, no placeholders/USERNAME, tel/mailto/WhatsApp links,
and decodes assets/profile-qr.png to confirm it opens <site>/profile.html.
Optional: pip install zxing-cpp pillow  (for the QR decode; otherwise scan the QR with a phone)."""
import sys,re,urllib.request
base=sys.argv[1].rstrip('/')
PAGES=['','about.html','services.html','gst-consultancy.html','income-tax.html','tds.html','accounting-bookkeeping.html','audit-financial-reporting.html','roc-mca-compliance.html','llp-company-incorporation.html','contact.html','profile.html','qr.html','company-profile.pdf','madiva-contact.vcf','sitemap.xml','robots.txt','assets/profile-qr.png','assets/logo.png']
EXPECT=['MADIVA ARTHNITI ADVISORS LLP','ACE-8422','19AAUFJ0829Q1ZE','8961381535','skjha0590@gmail.com']
ok=True
def get(u):
    try:
        with urllib.request.urlopen(u,timeout=30) as r: return r.status,r.read()
    except Exception as e: return getattr(e,'code',0),b''
for p in PAGES:
    s,body=get(base+'/'+p); flag='OK ' if s==200 else 'FAIL'
    if s!=200: ok=False
    print(flag,s,p or '(home)')
    if p.endswith('.html') or p=='':
        t=body.decode('utf8','ignore')
        for bad in ['USERNAME','example.github.io','[Office hours','[Designation']:
            if bad in t: print('   placeholder present:',bad); 
        for e in (EXPECT if p in ('','contact.html','profile.html') else []):
            if e not in t: print('   MISSING',e); ok=False
        if p=='contact.html':
            for k in ['tel:+918961381535','mailto:skjha0590@gmail.com','wa.me/918961381535']:
                if k not in t: print('   MISSING link',k); ok=False
s,png=get(base+'/assets/profile-qr.png')
try:
    import zxingcpp,io
    from PIL import Image
    res=[r.text for r in zxingcpp.read_barcodes(Image.open(io.BytesIO(png)))]
    want=base+'/profile.html'
    print('QR decodes to:',res); 
    if res!=[want]: print('QR MISMATCH, expected',want); ok=False
    else: print('QR OK')
except ImportError:
    print('zxing-cpp not installed: scan assets/profile-qr.png with a phone and confirm it opens',base+'/profile.html')
print('\nRESULT:','ALL CHECKS PASSED (also review the placeholder warnings above)' if ok else 'PROBLEMS FOUND')
