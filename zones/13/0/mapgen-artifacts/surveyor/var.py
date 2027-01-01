import json,copy,sys
b=json.load(open('out/trim.json'))
def w(n,f):
    d=copy.deepcopy(b); f(d['trims'][0]); json.dump(d,open(f'scratch/v_{n}.json','w'))
def noall(t): t['ops']=[o for o in t['ops'] if o['op']=='cut']
def none(t): t['ops']=[]
def tgt(t): t['target']=[{"source":"main","h":[-182,-166]}]; t['ops'].append({"op":"drop","names":["gb_yuka01"],"why":"x"})
def tgt2(t): t['target']=[{"source":"main","h":[-182,-166]}]; t['ops']=[o for o in t['ops'] if o.get('names')!=["gb_yuka01"]]+[{"op":"drop","names":["gb_yuka01"],"why":"x"}]
def lower(t):
    t['ops'].append({"op":"drop","names":["gb_yuka01"],"why":"x"})
    [o.update(above=2) for o in t['ops'] if o['op']=='cut']
def higher(t):
    t['ops'].append({"op":"drop","names":["gb_yuka01"],"why":"x"})
    [o.update(above=4) for o in t['ops'] if o['op']=='cut']
for n,f in dict(noall=noall,none=none,tgt=tgt,tgt2=tgt2,lower=lower,higher=higher).items(): w(n,f)
