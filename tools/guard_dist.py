#!/usr/bin/env python3
"""Fail the build if source, development files or secrets would be published. Usage: python tools/guard_dist.py [dist]"""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else 'dist'
BAD_EXT = {'.py', '.sql', '.map', '.md', '.log', '.env', '.pem', '.key', '.p12', '.pfx', '.bak', '.tar', '.gz', '.zip', '.sh', '.yml', '.yaml', '.ts', '.scss', '.ini', '.toml', '.cfg', '.pyc'}
BAD_NAME = re.compile(r'(^\.env|\.env\.|secret|credential|id_rsa|service[_-]?role|backup|\.git(ignore|attributes)?$|package(-lock)?\.json|requirements\.txt|CLAUDE\.md)', re.I)
SECRET = [('Supabase secret key', re.compile(r'sb_secret_[A-Za-z0-9_-]{10,}')), ('service_role JWT', re.compile(r'service_role', re.I)),
          ('Private key block', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')), ('AWS key', re.compile(r'AKIA[0-9A-Z]{16}')),
          ('GitHub token', re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}')), ('Slack token', re.compile(r'xox[abpr]-[A-Za-z0-9-]{10,}')),
          ('Google API key', re.compile(r'AIza[0-9A-Za-z_-]{35}')), ('JWT-like secret', re.compile(r'eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}'))]
ALLOW_FILES = {'robots.txt'}
bad = []
for d, _, fs in os.walk(root):
    for f in fs:
        p = os.path.join(d, f)
        ext = os.path.splitext(f)[1].lower()
        if f == '_headers' or f in ALLOW_FILES:
            pass
        elif ext in BAD_EXT or BAD_NAME.search(f):
            bad.append('FILE ' + p)
        if ext in {'.html', '.js', '.css', '.json', '.txt', '.xml', '.webmanifest', '.vcf', ''} and os.path.getsize(p) < 3_000_000:
            t = open(p, encoding='utf-8', errors='ignore').read()
            for n, rx in SECRET:
                if rx.search(t):
                    bad.append('SECRET %s in %s' % (n, p))
if bad:
    print('GUARD FAILED:'); print('\n'.join(bad)); sys.exit(1)
print('guard ok: no source files, dev files or secret patterns in', root)
