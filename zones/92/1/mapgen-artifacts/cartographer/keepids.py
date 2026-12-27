"""Gives each shape of out/drawing.svg the id of the shape of previous/drawing.svg it lies along; new shapes get new ids."""
import re
from lxml import etree
from shapely import LineString, Polygon
from shapely.ops import unary_union
S='./'
def read(p):
    t=etree.parse(p); out=[]
    for e in t.iter('{*}path'):
        d=e.get('d'); L=[]
        for part in d.split('M')[1:]:
            q=[tuple(map(float,a.split(','))) for a in re.findall(r'-?[\d.]+,-?[\d.]+',part)]
            if 'Z' in part:q.append(q[0])
            if len(q)>1:L.append(LineString(q))
        out.append((e,unary_union(L)))
    return t,out
_,old=read(S+'drawing.svg'); t,new=read(S+'out/drawing.svg')
c=[]
for i,(e,g) in enumerate(new):
    for f,h in old:
        if e.get('data-layer')==f.get('data-layer') and e.get('id').split('-')[0]==f.get('id').split('-')[0]:
            a=g.intersection(h.buffer(1.6)).length
            if a>.4*g.length: c.append((-a-(e.getparent().get('id')==f.getparent().get('id'))*5,i,f.get('id')))
got={};used=set()
for a,i,f in sorted(c):
    if i in got or f in used:continue
    got[i]=f;used.add(f)
m={k:max(int(f.get('id').split('-')[1]) for f,_ in old if f.get('id').startswith(k)) for k in('wall','floor')}
for i,(e,_) in enumerate(new):
    if i not in got:
        k=e.get('id').split('-')[0];m[k]+=1;got[i]=f'{k}-{m[k]}'
    e.set('id',got[i])
open(S+'out/drawing.svg','w').write(etree.tostring(t,encoding=str)+'\n')
print('kept',len(used),'new',[v for v in got.values() if v not in used],'gone',[f.get('id') for f,_ in old if f.get('id') not in used])
