import json,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from i18n_data import ROWS
import json as _j
_BN={ord(c):str(i) for i,c in enumerate('০১২৩৪৫৬৭৮৯')}
def _extra():
    out=[]
    here=os.path.dirname(os.path.abspath(__file__))
    for kf,mods in (('i18n_keys1.json',('i18n_t1a','i18n_t1b')),):
        K=_j.load(open(os.path.join(here,kf),encoding='utf-8'))
        T={}
        for m in mods:
            T.update(__import__(m).T)
        for i,(h,b) in T.items():
            if h is None: continue
            out.append((K[i],h,b.translate(_BN)))
    return out
from i18n_t2 import ROWS2
ROWS=ROWS+_extra()+[(a,b,c.translate(_BN)) for a,b,c in ROWS2]
out=os.path.join(os.path.dirname(__file__),'..','dist','assets','i18n')
os.makedirs(out,exist_ok=True)
for i,c in ((1,'hi'),(2,'bn')):
    d={r[0]:r[i] for r in ROWS if r[i]}
    open(os.path.join(out,c+'.js'),'w',encoding='utf-8').write("MDV_I18N.add(%s,%s);\n"%(json.dumps(c),json.dumps(d,ensure_ascii=False)))
    print(c,len(d))
