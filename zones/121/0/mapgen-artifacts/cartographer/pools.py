import re
from shapely.geometry import Polygon,MultiPolygon
P='out/drawing.svg'; s=open(P).read()
def parse(d): return [[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',x)] for x in d.split('M')[1:]]
def get(i):
    m=re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%i,s); return m
def put(i,d):
    global s
    m=get(i); s=s[:m.start(1)]+d+s[m.end(1):]
def fmt(pts,z): return 'M'+' L'.join('%d,%d'%p for p in pts)+('Z' if z else '')
# (wall, a, b, points on the way from a to b)
INS=[((701,969),(701,974),[(701,971)]),((701,974),(715,989),[(705,978)]),
 ((724,967),(717,975),[(721,970)]),((717,975),(723,982),[(720,978)]),
 ((885,1160),(869,1163),[(878,1161)]),((872,1174),(880,1171),[(878,1172)]),((880,1171),(889,1174),[(886,1173)]),
 ((1014,1351),(1000,1351),[(1010,1351),(1003,1351)]),((1000,1362),(1011,1363),[(1003,1362)])]
def ins(pts,closed):
    out=[];n=len(pts)
    for k,p in enumerate(pts):
        out.append(p)
        if k==n-1 and not closed: break
        q=pts[(k+1)%n]
        for a,b,l in INS:
            if (p,q)==(a,b): out+=l; hit[(a,b)]=hit.get((a,b),0)+1
            if (p,q)==(b,a): out+=l[::-1]; hit[(a,b)]=hit.get((a,b),0)+1
    return out
hit={}
for i in re.findall(r'<path id="(wall-[^"]+)"',s):
    d=get(i)[1]; z=d.rstrip().endswith('Z'); subs=parse(d)
    new=[ins(x,z) for x in subs]
    if new!=subs: print(i); put(i,' '.join(fmt(x,z) for x in new))
print(hit); assert len(hit)==len(INS); hit={}
rings=[ins(x,True) for x in parse(get('floor-1')[1])]
assert len(hit)==len(INS)
g=Polygon()
for r in rings: g=g.symmetric_difference(Polygon(r))
print('valid',g.is_valid,g.geom_type,g.area)
pools=[Polygon([(701,971),(721,970),(717,975),(720,978),(705,978),(701,974)]),
 Polygon([(878,1161),(885,1160),(886,1173),(880,1171),(878,1172)]),
 Polygon([(1003,1351),(1010,1351),(1011,1363),(1003,1362)])]
a=g.area
for p in pools: g=g.difference(p)
print(g.geom_type,g.area,a-sum(p.area for p in pools))
gs=list(g.geoms) if hasattr(g,'geoms') else [g]
R=[]
for q in gs:
    print(q.bounds,q.area,len(q.interiors))
    for r in [q.exterior,*q.interiors]:
        c=list(r.coords)[:-1]; assert all(x==int(x) and y==int(y) for x,y in c),c
        R.append([(int(x),int(y)) for x,y in c])
put('floor-1',' '.join(fmt(r,True) for r in R))
for i in ('ledge-1','ledge-2'): s=re.sub(r'<path id="%s"[^>]*/>\n'%i,'',s)
def add(after,l):
    global s
    m=re.search(r'<path id="%s"[^>]*/>\n'%after,s)
    s=s[:m.end()]+''.join(f'<path id="{i}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{d}"/>\n' for i,d in l)+s[m.end():]
add('wall-t324a6',[('shore-1','M701,971 L721,970'),('shore-2','M705,978 L720,978')])
add('wall-tb81f0',[('shore-3','M878,1161 L878,1172'),('shore-4','M885,1160 L886,1173')])
add('wall-te834e',[('shore-5','M1003,1351 L1003,1362'),('shore-6','M1010,1351 L1011,1363')])
open(P,'w').write(s)
