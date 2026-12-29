import re,sys
exec(open('scratch/rocks.py').read())
D='out/drawing.svg';t=open(D).read()
def pts(d): return [[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',s)] for s in d.split('M')[1:]]
def setd(i,d):
    global t
    n=re.sub(rf'(<path id="{i}"[^>]*? d=")[^"]*',lambda m:m[1]+d,t); assert n!=t,i; t=n
def rm(i):
    global t
    n=re.sub(rf'<path id="{i}"[^>]*/>\n','',t); assert n!=t,i; t=n
def add(g,x):
    global t
    k_=t.index(f'<g id="{g}"');e=t.index('</g>',k_);t=t[:e]+x+'\n'+t[e:]
wn=max(int(x) for x in re.findall(r'id="wall-(\d+)"',t));ln=max(int(x) for x in re.findall(r'id="ledge-(\d+)"',t))
new={'rocks':[],'arch':[]}
rm('ledge-66');rm('ledge-tc0a6e')
setd('ledge-te2216','M1361,1145 L1364,1152 L1364,1164 L1362,1166 L1355,1166 L1348,1169 L1335,1171 L1330,1170 L1325,1166 L1321,1165 L1316,1169 L1308,1170')
setd('ledge-t04201','M1340,1040 L1340,1036 L1344,1035 L1350,1036 L1357,1039 L1361,1044')
for x0,x1,y in[(1351,1368,1207),(1351,1367,1238),(1351,1369,1272),(1416,1433,1240),(1448,1465,1208),(1448,1464,1238),(1399,1419,1257)]:
    w=x1-x0;ln+=1;new['arch'].append(f'ledge-{ln}')
    c=[(x0,y+3),(x0+round(w*.2),y),(x0+round(w/2),y-1),(x1-round(w*.2),y),(x1,y+3)]
    add('east-plain',f'<path id="ledge-{ln}" class="rm-s-slope" data-layer="slopes" d="M'+' L'.join(f'{a},{b}' for a,b in c)+'"/>')
from scipy.spatial import cKDTree
els=[(m[1],unary_union([LineString(s+([s[0]] if 'Z' in m[3] else [])) for s in pts(m[3])]),m[2]) for m in re.finditer(r'<path id="((?:wall|ledge)-\w+)"[^>]*data-layer="(\w+)"[^>]*? d="([^"]+)"',t)]
holes={'west':[], 'east':[]};used={i for i,_,_ in els}
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    q=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    if len(q)>1: tr.append((m[1],LineString(q)))
for a,q in sorted(R2,key=lambda z:-z[0]):
    if a>100 or a<10: continue
    g=q.convex_hull if a<13.5 else q
    g=rnd(g.buffer(.9 if a>13 else 1.0,join_style=2).simplify(.7)); g=max(polys(g),key=lambda z:z.area)
    near=[(i,round(l.distance(g),1),lay) for i,l,lay in els if l.distance(g)<3]
    if near: print('near',round(a,1),[round(v) for v in g.centroid.coords[0]],near)
    if any(i.startswith('wall') for i,_,_ in near): continue
    ti=max(((l.intersection(g.buffer(3)).length/l.length,i) for i,l in tr if i not in used and i.replace('wall','ledge') not in used),default=(0,''))
    if ti[0]>.8: i=ti[1];used.add(i)
    else: wn+=1;i=f'wall-{wn}'
    sd='west' if g.centroid.x<930 else 'east'
    cs=[(round(x),round(y)) for x,y in g.exterior.coords[:-1]]
    if not g.exterior.is_ccw: cs=cs[::-1]
    holes[sd].append(cs);new['rocks'].append(i)
    add(sd+'-plain',f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="M'+' L'.join(f'{x},{y}' for x,y in cs)+' Z"/>')
for sd in holes:
    k_=t.index(f'<g id="{sd}-plain"');m=re.compile(r'<path id="(floor-\d+)"[^>]*? d="([^"]+)"').search(t,k_)
    ext=Polygon(pts(m[2])[0]).exterior.is_ccw
    dd=m[2]+''.join(' M'+' L'.join(f'{x},{y}' for x,y in(c if not ext else c[::-1]))+' Z' for c in holes[sd])
    setd(m[1],dd);print(sd,m[1],len(holes[sd]))
hh=lambda x,y:np.nanmedian(f[int((y-o[1]-1)*k):int((y-o[1]+2)*k),int((x-o[0]-1)*k):int((x-o[0]+2)*k)])
for i,l,lay in els:
    if lay!='slopes':continue
    x,y=l.interpolate(.5,normalized=True).coords[0]
    crest=max(hh(x+dx,y+e) for e in range(1,16,2) for dx in(-4,0,4))
    n=min(hh(x,y-e) for e in range(3,14,2));w=min(hh(l.bounds[0]-e,y+8) for e in(2,6,10));e_=min(hh(l.bounds[2]+e,y+8) for e in(2,6,10))
    if crest-n<4 or i in new['arch']: print(i,(round(x),round(y)),'crest %.1f north %.1f west %.1f east %.1f'%(crest,n,w,e_))
RK=unary_union([Polygon(c) for v in holes.values() for c in v])
new['clipped']=[]
for i,l,lay in els:
    if lay!='slopes' or l.distance(RK)>=2.3: continue
    ps=sorted(lines(l.difference(RK.buffer(3.2))),key=lambda z:-z.length)
    b=ps[0] if ps else None
    print('clip',i,round(l.length),[round(z.length) for z in ps])
    if b is None or b.length<13: continue
    setd(i,'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in b.coords));new['clipped'].append(i)
if '--write' in sys.argv: open(D,'w').write(t); json.dump(new,open('scratch/new.json','w'))
print(new)
