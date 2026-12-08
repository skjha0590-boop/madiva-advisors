#!/usr/bin/env python3
"""Static QC of dist/: exact name, contact data, links, placeholders. Run: python3 tools/qc_static.py"""
import re,glob,os,urllib.parse
D=os.path.join(os.path.dirname(__file__),'..','dist')
REF=dict(name='MADIVA ARTHNITI ADVISORS LLP',phone='8961381535',email='skjha0590@gmail.com',llpin='ACE-8422',gstin='19AAUFJ0829Q1ZE',pin='700154',
 addr_tokens=['3rd Floor','Flat No. 3D','Block 1','BSA Nagar Housing Complex Phase 1','Holding No. 366','Malipara','Santanu Bastralay','Boral','Kolkata','700154','West Bengal'])
errs=[];warn=[]
files=sorted(glob.glob(D+'/*.html'))
allids={}
for f in files:
    s=open(f,encoding='utf8').read(); allids[os.path.basename(f)]=set(re.findall(r'id="([^"]+)"',s))
for f in files:
    n=os.path.basename(f); s=open(f,encoding='utf8').read(); txt=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    # name variants
    for m in re.findall(r'(?i)madiva\s+arthniti\s+advisors(?:\s+llp)?',txt):
        if m!=REF['name']: errs.append('%s: name variant "%s"'%(n,m))
    if re.search(r'(?i)advisors\s*™|™',txt): warn.append(n+': TM symbol present')
    # contact data
    for m in set(re.findall(r'(?<!\d)(?:\+?91[\s-]?)?([6-9]\d{4}[\s-]?\d{5})(?!\d)',txt)):
        if m.replace(' ','').replace('-','')!=REF['phone']: errs.append('%s: unknown phone %s'%(n,m))
    for m in set(re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+',txt)):
        if m!=REF['email']: errs.append('%s: unknown email %s'%(n,m))
    for m in set(re.findall(r'\b\d{2}[A-Z]{5}\d{4}[A-Z]\dZ\w\b',txt)):
        if m!=REF['gstin']: errs.append('%s: unknown GSTIN %s'%(n,m))
    for m in set(re.findall(r'\b(?<!\d{2})[A-Z]{5}\d{4}[A-Z]\b',txt)): errs.append('%s: PAN-like string %s'%(n,m))
    for m in set(re.findall(r'\bACE-\d+\b',txt)):
        if m!=REF['llpin']: errs.append('%s: unknown LLPIN %s'%(n,m))
    for w in ['DPIN','UDYAM','Udyam No','Certificate of Enlistment','0917P']:
        if w in txt: errs.append('%s: private identifier "%s" on public page'%(n,w))
    if 'USERNAME' in s: errs.append(n+': USERNAME placeholder')
    for ph in re.findall(r'\[[^\]]{3,60}\]',txt): warn.append('%s: placeholder %s'%(n,ph))
    # links
    for h in re.findall(r'href="([^"]+)"',s):
        if h.startswith('tel:'):
            if h!='tel:+91'+REF['phone']: errs.append('%s: bad tel %s'%(n,h))
        elif h.startswith('mailto:'):
            if h!='mailto:'+REF['email']: errs.append('%s: bad mailto %s'%(n,h))
        elif h.startswith('https://wa.me/'):
            if not h.startswith('https://wa.me/91'+REF['phone']+'?text='): errs.append('%s: bad wa link %s'%(n,h))
        elif h.startswith('http'): pass
        elif h.startswith('#'):
            if h[1:] not in allids[n]: errs.append('%s: missing anchor %s'%(n,h))
        else:
            p,_,a=h.partition('#')
            if not os.path.exists(os.path.join(D,p)): errs.append('%s: broken link %s'%(n,h))
            elif a and p.endswith('.html') and a not in allids.get(p,set()): errs.append('%s: missing anchor %s'%(n,h))
    for h in re.findall(r'src="([^"]+)"',s):
        if not h.startswith(('http','data:')) and not os.path.exists(os.path.join(D,h)): errs.append('%s: broken src %s'%(n,h))
    # address on pages that show it
    if n in ('about.html','contact.html','profile.html'):
        for t in REF['addr_tokens']:
            if t not in txt: errs.append('%s: address token missing "%s"'%(n,t))
    for need in ['<title>','name="description"','name="viewport"','lang="en"']:
        if need not in s: errs.append('%s: missing %s'%(n,need))
    t=re.search(r'<title>(.*?)</title>',s).group(1)
    if len(t)>75: warn.append('%s: title long (%d)'%(n,len(t)))
v=open(os.path.join(D,'madiva-contact.vcf')).read()
for k in [REF['name'],'+91'+REF['phone'],REF['email'],REF['pin']]:
    if k not in v: errs.append('vcf missing '+k)
print('pages checked:',len(files))
print('ERRORS (%d):'%len(errs)); [print(' -',e) for e in errs]
print('NOTES (%d):'%len(warn)); [print(' -',w) for w in sorted(set(warn))]
