import json,re
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
P=[];L=[]
for m in re.finditer(r'<path id="(\S+)" data-layer="(\S+)".*? d="([^"]+)"',s):
    for r in m[3].split('M')[1:]:
        c=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)]
        (P if m[2]=='floor-L0' else L).append(Polygon(c) if m[2]=='floor-L0' else LineString(c))
f=max(P,key=lambda p:p.area); f=[p for p in P]
lines=unary_union(L)
d=json.load(open('scratch/dr.json'));k=d if isinstance(d,list) else d.get('drops') or list(d.values())
def pts(x):
    r=[]
    def w(o):
        if isinstance(o,list) and len(o)==2 and all(isinstance(v,(int,float)) for v in o): r.append(tuple(o))
        elif isinstance(o,(list,dict)):
            for v in (o.values() if isinstance(o,dict) else o): w(v)
    w(x);return r
print(type(d),list(d)[:8] if isinstance(d,dict) else '',str(k[0])[:300])
main=sorted(P,key=lambda p:-p.area)[:2]; area=main[0].difference(main[1])
for x in k:
    q=[p for p in pts(x) if p[0]>250]
    if len(q)<2: continue
    l=LineString(q)
    if area.contains(l) and l.distance(lines)>6: print({a:b for a,b in x.items() if not isinstance(b,list)},[tuple(map(round,l.coords[0])),tuple(map(round,l.coords[-1]))])
