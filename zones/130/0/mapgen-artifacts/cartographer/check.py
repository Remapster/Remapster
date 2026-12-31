import re,json
from shapely.geometry import Polygon,Point
s=open('out/drawing.svg').read()
def rings(d): return [Polygon([tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',r)]) for r in re.split(r'(?=M)',d) if r.strip()]
fl=[];b={}
old=open('drawing.svg').read(); pits=set(re.findall(r'<path id="([^"]+)"[^>]*data-pit="1"',old))
for i,l,d in re.findall(r'<path id="([^"]+)" data-layer="([^"]+)"[^>]* d="([^"]+)"',s):
    if l.startswith('floor') or l=='context':
        g=None
        for r in rings(d):
            r=r.buffer(0); g=r if g is None else g.symmetric_difference(r)
        fl.append((i,l,g))
    if i in pits: b[i]=(rings(d)[0],d)
print(len(b),'basins; closed:',all(d.strip().endswith('Z') for _,d in b.values()))
for i,(g,_) in b.items():
    for f,l,h in fl:
        a=g.buffer(0).intersection(h).area
        if a>.5: print(i,'has floor',f,l,round(a,1),'of',round(g.area,1))
t=open('brief.md').read().split('## Hollows with water')[1].split('## Not floor')[0]
for x,y in re.findall(r'\((\d+), (\d+)\)',t):
    q=Point(int(x),int(y)); m=min(b,key=lambda k:b[k][0].distance(q))
    if b[m][0].distance(q)>0: print('hollow',x,y,'outside; nearest',m,round(b[m][0].distance(q),1))
