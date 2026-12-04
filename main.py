import json,re,os
from pathlib import Path
w=lambda s:re.findall(r'[^\W_]+',s)
n=lambda s:[t for t in w(s) if t[0].isupper() and t!='I']
o=Path(os.getenv('MAKEFUN_OUTPUT_DIR','/output'))
o.mkdir(parents=True,exist_ok=True)
v=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent woohoo friend game'.split()))
for p in Path(os.getenv('MAKEFUN_INPUT_DIR','/input')).glob('*.in'):
 d=json.loads(p.read_text(encoding='utf-8'));m=d['message'];s={t.lower() for t in w(m) if len(t)>2}
 a=list(dict.fromkeys(t for h in d['history'] if h.startswith('user: ') and s.intersection(w(h[6:].lower())) for t in n(h[6:])))
 r=d['name']+', '+v[d['mood']]+'! '+('thinking of '+' '.join(a)+' - ' if a else '')+'sweet day, my dear'
 b=n(m)
 (o/(p.stem+'.out')).write_text(json.dumps(dict(reply=r,remember=[' '.join(b)] if b else []),ensure_ascii=False)+'\n',encoding='utf-8')
