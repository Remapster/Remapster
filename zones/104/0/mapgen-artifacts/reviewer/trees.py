import re,json
from shapely.geometry import LineString,Polygon,box
import xml.etree.ElementTree as ET
def paths(f):
    for e in ET.parse(f).iter():
        d=e.get('d')
        if d and e.get('id'):
            for s in d.split('M'):
                p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)',s)]
                if len(p)>1: yield e.get('id'),e.get('class') or '',p,'Z' in d.upper()
T={}
for m in re.finditer(r'<use id="(tree[^"]*)" href="#rm-(pine-\d)"[^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',open('decor.svg').read()):
    x,y,w,h=map(float,m.groups()[2:]);T[m[1]]=(m[2],x,y,w,h)
print(len(T),{k:sum(v[0]==k for v in T.values()) for k in('pine-1','pine-2')},min(v[3] for v in T.values()),max(v[3] for v in T.values()))
def poly(v):
    _,x,y,w,h=v;return Polygon([(x+w/2,y),(x+w,y+h*.75),(x+w*.6,y+h),(x+w*.4,y+h),(x,y+h*.75)])
L=[(i,LineString(p)) for f in('drawing.svg',) for i,c,p,z in paths(f) if 'rm-s' in c]
L+=[(i,Polygon(p) if z and len(p)>3 else LineString(p)) for i,c,p,z in paths('decor.svg') if 'wood' not in c and 'hill' not in i]
for k,v in T.items():
    g=poly(v)
    for i,l in L:
        d=g.distance(l)
        if d<4: print(k,i,round(d,1))
    for k2,v2 in T.items():
        if k<k2 and g.distance(poly(v2))<5: print(k,k2,round(g.distance(poly(v2)),1))
    
