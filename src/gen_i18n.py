import json,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from i18n_data import ROWS
out=os.path.join(os.path.dirname(__file__),'..','dist','assets','i18n')
os.makedirs(out,exist_ok=True)
for i,c in ((1,'hi'),(2,'bn')):
    d={r[0]:r[i] for r in ROWS if r[i]}
    open(os.path.join(out,c+'.js'),'w',encoding='utf-8').write("MDV_I18N.add(%s,%s);\n"%(json.dumps(c),json.dumps(d,ensure_ascii=False)))
    print(c,len(d))
