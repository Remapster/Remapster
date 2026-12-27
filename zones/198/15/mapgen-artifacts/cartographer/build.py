import json,re,math
from shapely.geometry import shape,Polygon,LineString,Point,box
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
P=[Polygon(shape(f['geometry']).exterior,[r for r in shape(f['geometry']).interiors if Polygon(r).area>100]) for f in g['features'][:2]]
traced={}
for m in re.finditer(r'<path id="wall-(t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    traced[m[1]]=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]
SKIP={'t50156','te8cda','t71070','t38da6','t0562e','te511d','t4d7da','t38fa3','t66c10','t76848'}
TL={k:LineString(v) for k,v in traced.items() if k not in SKIP}
# passages: edge as an axis value; offsets of the way's middle beyond, read off the zone views
PASS=[((640,1120),[(12,-1),(24,-4),(34,-9)]),((768,1056),[(-12,0),(-24,-3),(-34,-8)]),
 ((928,768),[(1,-12),(5,-24),(11,-34)]),((1024,1056),[(12,2),(25,6),(36,11)]),((1056,704),[(1,-12),(5,-24),(11,-34)]),
 ((1216,1184),[(-12,0),(-24,4),(-34,9)]),((1280,864),[(-16,0),(-32,1)]),((1568,1152),[(-1,12),(-5,24),(-11,34)])]
def smooth(p):
    e=p.buffer(-3.5,join_style=2).buffer(3.5,join_style=2,mitre_limit=1.5).intersection(p)
    e=e.buffer(2.5,join_style=1).buffer(-2.5,join_style=1)
    if e.geom_type!='Polygon': e=max(e.geoms,key=lambda a:a.area)
    return e
def onedge(a,b):
    for (x,y),_ in PASS:
        if abs(a[0]-x)<1 and abs(b[0]-x)<1 and abs(a[1]-y)<14 and abs(b[1]-y)<14: return True
        if abs(a[1]-y)<1 and abs(b[1]-y)<1 and abs(a[0]-x)<14 and abs(b[0]-x)<14: return True
    if abs(a[0]-b[0])<1 and (abs(a[0]-368)<1 or abs(a[0]-1728)<1): return True
    return abs(a[1]-b[1])<1 and abs(a[1]-633)<1 and a[0]<760
def rnd(q): return (round(q[0]),round(q[1]))
def dp(pts,t=1.3):
    out=[rnd(q) for q in LineString(pts).simplify(t).coords]; r=[out[0]]
    for q in out[1:]:
        if q!=r[-1]: r.append(q)
    return r
def d(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
out={'west-caves':[],'east-caves':[]}; used=set(); n=[0]
fc=[0]
def fid(k): fc[0]+=k; return fc[0]
def add(a,s): out[a].append(s)
clip=[ [box(0,0,2048,2048).difference(box(0,1130,368,2048)).difference(box(700,0,765,633))],
       [box(0,0,1728,2048)] ]
cont=[ [('exit-tahrongi',box(328,1100,368,1300)),('exit-attohwa',box(700,595,765,633))],
       [('exit-buburimu',Polygon([(1728,1280),(1808,1280),(1728,1360)]))] ]
pits={'west-caves':[[(751,967),(757,967),(760,970),(762,974),(763,978),(760,979),(757,976),(755,973),(751,971)],
 [(822,1120),(825,1122),(823,1125),(820,1127),(817,1129),(814,1128),(815,1124),(818,1122)]],
 'east-caves':[[(1119,1031),(1123,1031),(1126,1035),(1129,1038),(1128,1042),(1125,1042),(1122,1039),(1119,1035)],
 [(1221,877),(1225,877),(1227,881),(1230,885),(1233,886),(1233,889),(1228,889),(1225,886),(1222,881)],
 [(1424,837),(1427,837),(1426,841),(1423,843),(1420,846),(1418,849),(1413,849),(1415,843),(1419,840)]]}
for i,area in enumerate(out):
    p=smooth(P[i]); m=p.intersection(clip[i][0])
    if m.geom_type!='Polygon': m=max(m.geoms,key=lambda a:a.area)
    rings=[]; walls=[]; ends=[]
    for r in [m.exterior,*m.interiors]:
        c=list(r.coords)[:-1]; N=len(c)
        op=[onedge(c[k],c[(k+1)%N]) for k in range(N)]
        if not any(op):
            q=dp(c+[c[0]]); rings.append(q[:-1]); walls.append(q); continue
        s=next(k for k in range(N) if op[k-1]); ring=[]; run=[c[s]]
        for j in range(N):
            k=(s+j)%N
            if op[k]:
                if len(run)>1:
                    q=dp(run); ring+=q; walls.append(q)
                    ends+= [q[0],q[-1]]
                run=[c[(k+1)%N]]
            else: run.append(c[(k+1)%N])
        rings.append(ring)
    fl=' '.join(d(r,True) for r in rings)+' '+' '.join(d(r,True) for r in pits[area])
    add(area,f'<path id="floor-{fid(1)}" class="rm-f-floor_field" fill-rule="evenodd" data-layer="floor-L0" d="{fl}"/>')
    # context
    for name,b in cont[i]:
        e=p.intersection(b)
        if e.geom_type!='Polygon': e=max(e.geoms,key=lambda a:a.area)
        q=[rnd(z) for z in e.simplify(1.3).exterior.coords][:-1]
        # share the end points of the walls
        q=[min(ends,key=lambda w:math.dist(w,z)) if min(math.dist(w,z) for w in ends)<3 else z for z in q]
        add(area,f'<path id="floor-{fid(1)}" class="rm-f-floor_field" data-layer="context" d="{d(q,True)}"/>')
    for (c0,off) in PASS:
        near=sorted(ends,key=lambda w:math.dist(w,c0))[:2]
        if math.dist(near[0],c0)>14: continue
        a,b=near; mid=((a[0]+b[0])/2,(a[1]+b[1])/2); ctr=[mid]+[(mid[0]+u,mid[1]+v) for u,v in off]
        L=[a];R=[b]; w=math.dist(a,b)/2
        s0=None
        for k in range(1,len(ctr)):
            u=ctr[k-1]; v=ctr[min(k+1,len(ctr)-1)]; t=math.atan2(v[1]-u[1],v[0]-u[0])
            nx,ny=-math.sin(t)*w,math.cos(t)*w
            if s0 is None:
                s0=1 if (a[0]-mid[0])*nx+(a[1]-mid[1])*ny>0 else -1
            L.append(rnd((ctr[k][0]+s0*nx,ctr[k][1]+s0*ny))); R.append(rnd((ctr[k][0]-s0*nx,ctr[k][1]-s0*ny)))
        pg=Polygon(L+R[::-1]); print(c0,'context valid',pg.is_valid,L,R)
        add(area,f'<path id="floor-{fid(1)}" class="rm-f-floor_field" data-layer="context" d="{d(L+R[::-1],True)}"/>')
    # walls, cut where the nearest traced line changes
    for q in walls:
        lab=[]
        for a,b in zip(q,q[1:]):
            mm=Point((a[0]+b[0])/2,(a[1]+b[1])/2); k=min(TL,key=lambda t:TL[t].distance(mm)); lab.append(k if TL[k].distance(mm)<9 else None)
        for k in range(len(lab)):
            if lab[k] is None: lab[k]=lab[k-1] if k else next((x for x in lab if x),None)
        runs=[]
        for k,l in enumerate(lab):
            if runs and runs[-1][0]==l: runs[-1][2]=k+1
            else: runs.append([l,k,k+1])
        # short runs join the one before
        rr=[]
        for r in runs:
            if rr and (LineString(q[r[1]:r[2]+1]).length<25 or rr[-1][0]==r[0]): rr[-1][2]=r[2]
            else: rr.append(r)
        for l,s,e in rr:
            if l and l not in used: used.add(l); id_='wall-'+l
            else: n[0]+=1; id_=f'wall-{n[0]}'
            add(area,f'<path id="{id_}" class="rm-s-wall" data-layer="walls" d="{d(q[s:e+1])}"/>')
    for k,r in enumerate(pits[area]):
        n[0]+=1; add(area,f'<path id="wall-{n[0]}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d(r,True)}"/>')
LED={'west-caves':[('ledge-t4d7da',[(926,851),(925,859),(930,867),(932,873),(938,877),(938,883),(931,888),(925,893),(912,893),(908,890),(902,890),(898,893),(864,893),(855,889),(847,888)]),
 ('ledge-t66c10',[(853,863),(862,863),(870,856),(877,855),(884,846),(892,839),(900,839)]),
 ('ledge-1',[(911,846),(911,839),(918,843),(925,849)]),
 ('ledge-t38fa3',[(853,879),(845,878),(849,871),(851,866)])],
 'east-caves':[('ledge-2',[(1262,728),(1263,733),(1261,738),(1263,745)]),('ledge-3',[(1455,1112),(1455,1117),(1453,1122),(1455,1129)]),('ledge-4',[(1391,918),(1391,923),(1389,927),(1391,935)])]}
import itertools
for area,ls in LED.items():
    W=[ [tuple(map(int,z.split(','))) for z in re.findall(r'\d+,\d+',re.search(r' d="([^"]+)"',s)[1])] for s in out[area] if 'data-layer="walls"' in s and 'pit' not in s]
    for id_,pts in ls:
        ln=LineString(pts)
        for e in (0,-1):
            pt=Point(pts[e]); w=min(W,key=lambda w:LineString(w).distance(pt)); dd=LineString(w).distance(pt)
            if dd<8: o=LineString(w); pts[e]=rnd(o.interpolate(o.project(pt)).coords[0]); print(id_,e,'snapped',round(dd,1),pts[e])
        add(area,f'<path id="{id_}" class="rm-s-wall" data-layer="walls" d="{d(pts)}"/>')
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'
names={'west-caves':'West caves','east-caves':'East caves'}
for a,l in out.items(): s+=f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(l)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
print('unused traced',set(TL)-used)
