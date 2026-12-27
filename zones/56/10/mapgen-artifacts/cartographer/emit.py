import pickle,shapely,collections
from shapely import Polygon,LineString,MultiLineString,box,Point
from shapely.ops import linemerge,unary_union
S,ids,pillars=pickle.load(open('scratch/cov.pkl','rb'))
def ring(r):
    p=[]
    for x,y in r.coords:
        q=(int(x+.5),int(y+.5))
        if not p or p[-1]!=q: p.append(q)
    if p[0]!=p[-1]: p.append(p[0])
    # spikes left by rounding
    ch=True
    while ch and len(p)>4:
        ch=False
        for i in range(1,len(p)-1):
            if p[i-1]==p[i+1]: del p[i:i+2]; ch=True; break
    return p
rings=[[ring(g.exterior)]+[ring(h) for h in g.interiors] for g in S]
seg=collections.defaultdict(list)
for rs,i in zip(rings,ids):
    for r in rs:
        for a,b in zip(r,r[1:]): seg[tuple(sorted((a,b)))].append(i)
LAND=lambda n:n not in('water','outside','rock')
BANK=lambda n:n.startswith('bank')
area=lambda n:n
walls=collections.defaultdict(list); opens=[]
ctx=lambda n:n.startswith('context')
def onclip(a,b):
    for ax,v,lo,hi in((0,1408,1050,1480),(1,1472,1000,1410),(1,960,1030,1100),(1,896,980,1200),(0,1088,890,962),(0,768,915,1130),(0,896,1300,1322)):
        if abs(a[ax]-v)<=1 and abs(b[ax]-v)<=1 and lo<=min(a[1-ax],b[1-ax]) and max(a[1-ax],b[1-ax])<=hi: return True
for (a,b),n in seg.items():
    n=sorted(set(n))
    if len(n)==1: n=n+['outside']
    if any(ctx(x) for x in n): continue
    if n==['water','outside'] or n==['outside','water']:
        if onclip(a,b): continue
        walls['beach'].append((a,b)); continue
    if 'rock' in n: walls['beach'].append((a,b)); continue
    if 'outside' in n:
        o=[x for x in n if x!='outside'][0]
        if onclip(a,b): opens.append((o,a,b)); continue
        walls[o].append((a,b)); continue
    if 'water' in n:
        o=[x for x in n if x!='water'][0]; walls['islands' if o=='islands' else o].append((a,b)); continue
    bk=[x for x in n if BANK(x)]
    if bk and any(x=='beach' for x in n): walls[bk[0]].append((a,b))
print('open',opens)
out=collections.defaultdict(list); nw=nf=0
def pd(r): return 'M'+' L'.join(f'{x},{y}' for x,y in (r[:-1]))+' Z'
def floor(ar,rs,layer,cl,extra=''):
    global nf; nf+=1
    rs=[r for r in rs if len(r)>=4 and Polygon(r).area>=2]
    sgn=lambda r:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]))>0
    rs=[r if sgn(r)==(i==0) else r[::-1] for i,r in enumerate(rs)]
    if not rs: return
    P=Polygon(rs[0],rs[1:])
    if not P.is_valid:
        P=shapely.make_valid(P); rs=[]
        for g in getattr(P,'geoms',[P]):
            if g.geom_type in('Polygon','MultiPolygon'):
                for q in getattr(g,'geoms',[g]):
                    if q.area>=4: rs+=[ring(q.exterior)]+[ring(h) for h in q.interiors]
        big=max(rs,key=lambda r:Polygon(r).area); print('mended',ar,[Polygon(r).area for r in rs])
        rs=[r if sgn(r)==(r is big) else r[::-1] for r in [big]+[r for r in rs if r is not big]]
    out[ar].append(f'<path id="floor-{nf}" class="{cl}" data-layer="{layer}"{extra} d="{" ".join(pd(r) for r in rs)}"/>')
def wall(ar,pts,cl='rm-s-wall',layer='walls',extra='',kind='wall'):
    global nw; nw+=1
    pts=[(round(x),round(y)) for x,y in pts]; pts=[p for i,p in enumerate(pts) if not i or p!=pts[i-1]]
    if len(pts)<2 or (len(pts)==2 and LineString(pts).length<4): return
    d=pd(pts) if pts[0]==pts[-1] else 'M'+' L'.join(f'{x},{y}' for x,y in pts)
    out[ar].append(f'<path id="{kind}-{nw}" class="{cl}" data-layer="{layer}"{extra} d="{d}"/>')
F='rm-f-floor_field'
# rock posts of the three rooms with a drop, and the drops
posts=[('caves-west',[(980,1114),(990,1114),(990,1119),(986,1121),(985,1126),(979,1126),(978,1119)],[(986,1123),(985,1131),(987,1144)]),
       ('caves-south',[(1043,1306),(1054,1306),(1054,1311),(1050,1313),(1049,1318),(1043,1318),(1042,1311)],[(1050,1315),(1050,1328),(1051,1337)]),
       ('caves-south',[(922,1363),(927,1362),(934,1363),(934,1368),(929,1370),(927,1376),(922,1376)],[(932,1369),(941,1369),(954,1371)])]
pil=[ring(p.exterior) for p in pillars]
beachr=[]
for rs,i in zip(rings,ids):
    if i in('water','rock'): continue
    P=Polygon(rs[0])
    rs=rs+[r for r in pil if P.contains(Polygon(r))]
    rs=rs+[p+[p[0]] for a,p,_ in posts if P.contains(Polygon(p))]
    floor(i if not ctx(i) else 'beach',rs,'context' if ctx(i) else 'floor-L0',F,' data-unreached="1"' if i=='islands' else '')
bridges=[('rope-bridge-south',box(930,1211,990,1220),0),('rope-bridge-north',box(1083,995,1092,1052),1)]
banks=unary_union([Polygon(r[0]) for r,i in zip(rings,ids) if BANK(i)])
cut=[]
for ar,b,ax in bridges:
    g=b.difference(banks)
    if hasattr(g,'geoms'): g=max(g.geoms,key=lambda q:q.area)
    r=ring(g.exterior); floor(ar,[r],'floor-L1','rm-f-floor_built'); 
    x0,y0,x1,y1=b.bounds
    for l in ([LineString([(x0,y0),(x1,y0)]),LineString([(x0,y1),(x1,y1)])] if ax==0 else [LineString([(x0,y0),(x0,y1)]),LineString([(x1,y0),(x1,y1)])]):
        q=l.difference(banks); q=max(q.geoms,key=lambda t:t.length) if hasattr(q,'geoms') else q
        wall(ar,q.coords,'rm-s-wall_built')
    cut.append(b)
for ar,sg in walls.items():
    m=unary_union([LineString(s) for s in sg]) if BANK(ar) else MultiLineString([LineString(s) for s in sg])
    if BANK(ar): m=m.difference(unary_union([c.buffer(.01) for c in cut]))
    m=linemerge(m) if m.geom_type!='LineString' else m
    for l in (m.geoms if hasattr(m,'geoms') else [m]):
        if ar=='beach':
            U=unary_union(cut); hid=l.intersection(U)
            if hid.length>1:
                for q in (hid.geoms if hasattr(hid,'geoms') else [hid]):
                    if q.length>1: wall(ar,q.coords,layer='walls-hidden')
                r=l.difference(U); r=linemerge(r) if hasattr(r,'geoms') else r
                for q in (r.geoms if hasattr(r,'geoms') else [r]): wall(ar,q.coords)
                continue
        wall(ar,l.coords,extra=' data-unreached="1"' if ar=='islands' else '')
for r in pil:
    c=Polygon(r).centroid
    ar=[i for rs,i in zip(rings,ids) if i.startswith('cave') and Polygon(rs[0]).contains(c)][0]
    wall(ar,r)
for ar,p,l in posts: wall(ar,p+[p[0]]); wall(ar,l,kind='ledge')
# store platforms
pn=[(910,1415),(936,1415),(936,1421),(928,1421),(928,1431),(910,1431)]
ps=[(910,1450),(928,1450),(928,1459),(936,1459),(936,1465),(910,1465)]
for p in(pn,ps): floor('store',[p+[p[0]]],'floor-L1','rm-f-floor_built')
wall('store',[(936,1415),(936,1421),(928,1421),(928,1431),(910,1431),(910,1415)],'rm-s-wall_built',kind='ledge')
wall('store',[(910,1465),(910,1450),(928,1450),(928,1459)],'rm-s-wall_built',kind='ledge')
wall('store',[(936,1459),(936,1465)],'rm-s-wall_built',kind='ledge')
# ways on: 40 px past each open end
g=collections.defaultdict(list)
for o,a,b in opens: g[(o,a[0] if a[0]==b[0] else -a[1], a[1]//60 if a[0]==b[0] else 0)].append((a,b))
for (o,key,_),s in g.items():
    pts=sorted({p for x in s for p in x}); a,b=pts[0],pts[-1]; print(o,key,a,b)
    if o.startswith('cave'):
        q=[a,b,(b[0]-40,b[1]),(a[0]-40,a[1])] if key>0 else [a,b,(b[0],b[1]-40),(a[0],a[1]-40)]
    elif b[1]>950: q=[a,b,(1056,928),(1046,928)] 
    else: q=[a,b,(1142,884),(1140,856),(1103,856),(1106,880)]
    floor(o,[q+[q[0]]],'context',F)
order=['beach','bank-south-west','bank-south','bank-north','bank-east','caves-west','caves-south','cave-east','islands','rope-bridge-south','rope-bridge-north','store']
assert set(out)<=set(order),set(out)
src=open('drawing.svg').read()
body=''.join(f'<g id="{a}" data-name="{a.replace("-"," ").capitalize()}">\n'+'\n'.join(out[a])+'\n</g>\n' for a in order)
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))
print(nf,nw)
