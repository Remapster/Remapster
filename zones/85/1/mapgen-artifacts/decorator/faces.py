import re,xml.etree.ElementTree as ET
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union,polygonize
r=ET.parse('drawing.svg').getroot()
W=[];F=[]
for e in r.iter():
    l=e.get('data-layer');d=e.get('d')
    if not d or not l: continue
    subs=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)]+([] if 'Z' not in s else [None]) for s in re.split(r'(?=M)',d) if s.strip()]
    for s in subs:
        z=s[-1] is None
        if z: s=s[:-1]; s=s+[s[0]]
        if l.startswith('walls'): W.append(LineString(s))
        elif l in('floor-L0','context') and len(s)>3: F.append((e.get('id'),Polygon(s).buffer(0)))
# evenodd per id
fl={}
for i,p in F: fl[i]=fl[i].symmetric_difference(p) if i in fl else p
floor=unary_union(list(fl.values()))
if __name__=='__main__':
    caps=[LineString([(960,662),(960,679)]),LineString([(530,926),(538,926)]),LineString([(530,932),(538,926)]),LineString([(1241,1456),(1268,1450)]),LineString([(1231,1456),(1268,1450)])]
    paper=box(500,600,1700,1500).difference(floor.buffer(0.3)).difference(unary_union(W+caps).buffer(0.3))
    for g in sorted(paper.geoms,key=lambda g:-g.area):
        if g.area>15: print(round(g.area),[round(v) for v in g.bounds],[round(v) for v in g.representative_point().coords[0]])
