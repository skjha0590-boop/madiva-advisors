# -*- coding: utf-8 -*-
"""MADIVA statutory source monitor (standard library only).

Runs every day at 06:00 IST from GitHub Actions. ALL categories in sources.json are checked on every run.
It fetches each official source (3 tries with back-off), fingerprints the readable text and compares it with the
previous run. A changed page becomes an administrator review item ("Notification under review"). The monitor
NEVER edits a published due date: dates change only after a person reads the notification on the official source.

Usage: python tools/compliance/monitor.py [--simulate FILE]   (FILE = JSON {id: html} for offline tests)
Exit 0 on a usable run, 1 if fewer than half of the sources could be read (the job then retries).
"""
import argparse, datetime as dt, hashlib, json, os, re, sys, time, urllib.request, urllib.error

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tools', 'compliance', 'sources.json')
OUT = os.path.join(ROOT, 'data', 'compliance-monitor.json')
ERR = os.path.join(ROOT, 'data', 'compliance-errors.log')
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
UA = 'Mozilla/5.0 (compatible; MADIVA-ComplianceMonitor/1.0; +https://madiva.in/)'

def now(): return dt.datetime.now(IST).strftime('%Y-%m-%d %H:%M IST')

def readable(html):
    html = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', html)
    t = re.sub(r'(?s)<[^>]+>', ' ', html)
    t = re.sub(r'&[a-z#0-9]+;', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

def fetch(url, tries=3, simulate=None, sid=None):
    last = ''
    for i in range(tries):
        try:
            if simulate is not None:
                if sid not in simulate: raise urllib.error.URLError('simulated source unavailable')
                return 200, simulate[sid]
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*'})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read(3_000_000).decode('utf-8', 'replace')
        except Exception as e:
            last = '%s: %s' % (type(e).__name__, str(e)[:120])
            if simulate is None and i < tries - 1: time.sleep(5 * (i + 1))
    raise RuntimeError(last)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--simulate'); a = ap.parse_args()
    sim = json.load(open(a.simulate, encoding='utf-8')) if a.simulate else None
    reg = json.load(open(SRC, encoding='utf-8'))['sources']
    prev = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    pmap = {s['id']: s for s in prev.get('sources', [])}
    started = now(); res = []; errs = []; review = list(prev.get('review_queue', []))
    for s in reg:
        r = {'id': s['id'], 'cat': s['cat'], 'name': s['name'], 'url': s['url'], 'checked': now()}
        old = pmap.get(s['id'], {})
        try:
            code, html = fetch(s['url'], simulate=sim, sid=s['id'])
            txt = readable(html); h = hashlib.sha256(txt.encode('utf-8')).hexdigest()[:16]
            r.update(status='ok', http=code, chars=len(txt), hash=h, last_ok=r['checked'])
            if len(txt) < 200:
                r['status'] = 'limited'; r['note'] = 'Page returned little readable text (it may need JavaScript). Reachability only.'
            r['last_change'] = old.get('last_change', '')
            if old.get('hash') and old['hash'] != h and r['status'] == 'ok':
                r['status'] = 'changed'; r['last_change'] = r['checked']
                review.append({'source': s['id'], 'cat': s['cat'], 'name': s['name'], 'url': s['url'], 'detected': r['checked'], 'state': 'Notification under review', 'action': 'Open the source, read any new notification or circular, and update the calendar only if it changes a due date.'})
        except Exception as e:
            r.update(status='unavailable', error=str(e), last_ok=old.get('last_ok', ''), hash=old.get('hash', ''), last_change=old.get('last_change', ''))
            errs.append('%s %s %s %s' % (r['checked'], s['id'], s['url'], str(e)))
        res.append(r)
    ok = sum(1 for r in res if r['status'] in ('ok', 'changed', 'limited'))
    ch = sum(1 for r in res if r['status'] == 'changed')
    fail = len(res) - ok
    usable = ok * 2 >= len(res)
    hist = (prev.get('history') or [])[-29:]
    hist.append({'at': started, 'sources': len(res), 'ok': ok, 'failed': fail, 'changed': ch})
    review = review[-100:]
    out = {'last_run': started, 'last_success': started if usable else prev.get('last_success', ''),
           'last_run_status': 'success' if usable else 'failed', 'schedule': 'Every day at 06:00 IST (all categories)',
           'sources_total': len(res), 'sources_ok': ok, 'sources_failed': fail, 'changed_this_run': ch,
           'review_queue': review, 'sources': res, 'history': hist}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if errs:
        open(ERR, 'a', encoding='utf-8').write('\n'.join(errs) + '\n')
    print('sources', len(res), 'ok', ok, 'failed', fail, 'changed', ch, 'status', out['last_run_status'])
    return 0 if usable else 1

if __name__ == '__main__':
    sys.exit(main())
