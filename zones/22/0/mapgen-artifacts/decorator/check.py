import re,math
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
d=open('drawing.svg').read(); o=open('out/decor.svg').read()
def pts(p): return [tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
A={k:re.search(r'\b%s="([^"]*)"'%k,'') for k in ()}
fl=[];wl={}
for m in re.finditer(r'<path [^>]*>',d):
    t=m[0]; i=re.search(r' id="([^"]+)"',t)[1]; p=re.search(r' d="([^"]+)"',t)[1]
    if 'data-layer="floor' in t: fl+= [Polygon(pts(s)).buffer(0) for s in re.split(r'(?=M)',p) if len(pts(s))>2]
    else:
        q=pts(p); wl[i]=LineString(q+([q[0]] if 'Z' in p else []))
from functools import reduce
floor=reduce(lambda a,b:a.symmetric_difference(b),fl)
G={}
for m in re.finditer(r'<use id="(grid-\d+|spire)"[^>]*>',o):
    t=m[0]; g=lambda k:float(re.search(r' %s="([^"]+)"'%k,t)[1])
    b=box(g('x'),g('y'),g('x')+g('width'),g('y')+g('height'))
    s=re.search(r'translate\((\S+) 0\)',t)
    if s: b=affinity.scale(b,-1,1,origin=(float(s[1])/2,0))
    r=re.search(r'rotate\((\d+) (\S+) (\S+)\)',t)
    if r: b=affinity.rotate(b,float(r[1]),origin=(float(r[2]),float(r[3])))
    G[m[1]]=b
lab=box(418.6,1133,662,1177.1)
for k,b in G.items():
    near=[(j,round(b.distance(c),1)) for j,c in G.items() if j!=k and b.distance(c)<4]
    w=[i for i,l in wl.items() if b.distance(l)<2]
    print(k,[round(v) for v in b.bounds],'floor%%=%.0f'%(100*b.intersection(floor).area/b.area),w,near,'label %.0f'%b.distance(lab) if b.distance(lab)<20 else '')
print('FEET')
src=open('scratch/r0.py').read()
for i,m in enumerate(re.finditer(r"\((?:W|N|E|SE|SO|SP),'([A-Z]-\d+)',(\d+),(\d+),",src),1):
    p=Point(float(m[2]),float(m[3])); print(i,m[1],round(min(l.distance(p) for l in wl.values()),1),end=' | ')
