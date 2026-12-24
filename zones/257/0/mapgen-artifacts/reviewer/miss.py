import json,re
try:
    from shapely.geometry import Polygon,shape
    from shapely.ops import unary_union
except Exception as e: print(e); raise
def rings(d):
    out=[]
    for sub in d.split('M')[1:]:
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        out.append(list(zip(n[::2],n[1::2])))
    return out
def parse(f,pat):
    g=[]
    for m in re.finditer(r'<path ([^>]*)>',open(f).read()):
        a=m.group(1); i=re.search(r'\bid="([^"]*)"',a); d=re.search(r'\bd="([^"]*)"',a)
        if i and d and re.match(pat,i.group(1)):
            p=None
            for r in rings(d.group(1)):
                if len(r)>2:
                    q=Polygon(r).buffer(0); p=q if p is None else p.symmetric_difference(q)
            if p is not None: g.append(p)
    return unary_union(g)
fl=parse('drawing.svg',r'floor-(?!4$|7$|11$)')
j=json.load(open('walkable.geojson'))
print(j['features'][0]['properties'], j['features'][0]['geometry']['type'], str(j['features'][0]['geometry']['coordinates'])[:120])
w=[]
from collections import Counter
print(Counter(str({k:v for k,v in f['properties'].items() if isinstance(v,(bool,str)) and len(str(v))<14}) for f in j['features']).most_common(8))
for f in j['features']:
    if 'Polygon' in f['geometry']['type']: w.append(shape(f['geometry']).buffer(0))
W=unary_union(w); print(W.bounds, W.area/10.24, fl.area/10.24)
m=W.difference(fl).buffer(-2).buffer(2)
for p in sorted(getattr(m,'geoms',[m]),key=lambda p:-p.area)[:15]:
    print(round(p.area/10.24,1),[round(x) for x in p.bounds])
