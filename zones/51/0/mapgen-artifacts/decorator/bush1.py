import re,json,math,sys,subprocess
import shapely
from shapely.geometry import Polygon,LineString,Point,box
from shapely.affinity import translate
from shapely.ops import unary_union
C='''735,670,L 865,660,S 785,740,M 895,715,L 895,775,M 955,755,S 755,822,S 795,860,S 905,865,M 635,845,L 555,925,S 650,925,L 375,942,S 360,972,S 690,1025,M 460,1068,S 560,1062,M 820,1015,M 880,1028,S
1090,760,M 1175,760,M 1265,780,L 1340,805,S 1310,855,M 1385,715,M 1515,690,L 1545,750,M 1445,780,L 1425,865,S 1020,850,L 1080,905,M 1120,895,S 1480,885,S 1545,890,M 1230,945,M 1300,965,L 1400,985,S 1480,965,M 1530,970,M 980,1035,S 1055,1030,S 1120,1035,M 1515,1025,M 1620,1010,S 1365,1050,M 1190,1090,M 1450,1090,L 1265,1115,L
760,1095,L 535,1130,M 710,1160,M 480,1220,S 595,1205,S 660,1250,M 455,1290,L 640,1328,L 380,1358,M 470,1385,L 690,1385,L 805,1375,M 750,1445,M 605,1445,S 470,1485,S 515,1465,S 518,1595,L 610,1535,M 760,1510,S 755,1570,L 630,1635,L 745,1675,M 830,1630,M 895,1560,M 865,1505,S 1015,1700,S
935,1155,M 965,1165,S 960,1220,M 960,1280,M 1015,1135,M 1120,1165,L 1165,1230,M 1060,1255,L 1250,1265,S 1370,1190,M 1275,1205,S 1435,1235,S 905,1365,L 1110,1365,S 1055,1430,S 960,1440,M 1025,1515,M 1050,1585,S 940,1630,M 1030,1665,M 1480,1155,S
1312,1602,S 1345,1645,M 1200,1675,S 1245,1735,S 1350,1715,S 1290,1785,M 1235,1625,S'''
C=[(int(a),int(b),k) for a,b,k in (t.split(',') for t in C.split())]
W={1:(88,54,44,51),2:(62,41,31,38),3:(32,25,16,23)}
# clumps: (variant, dx, dy of the foot, size, mirrored)
T={'L':[[(1,-10,0,1,0),(2,28,6,.95,1),(3,-40,10,1,0)],[(1,8,0,.95,1),(3,-32,8,1.05,0),(3,38,9,.95,1)]],
   'M':[[(2,-10,0,1,0),(3,22,6,1,1),(3,-32,8,.95,0)],[(2,8,0,.95,1),(3,-20,6,1.05,0)],[(1,0,0,.92,0),(3,30,7,1,1)]],
   'S':[[(3,-9,0,1,0),(3,10,5,1.05,1),(3,2,-10,.95,0)],[(3,-9,4,1.05,0),(3,9,0,.95,1)]],
   'T':[[(3,-6,-3,.9,0),(3,6,4,1,1)]]}
order={'L':'LMST','M':'MST','S':'ST'}
def bx(v,x,y,s): w,h,a,b=W[v]; return box(x-a*s+2,y-b*s+2,x+(w-a)*s-2,y+(h-b)*s-2)
def shape(t): return unary_union([bx(v,dx,dy+18,s) for v,dx,dy,s,m in t])
S={k:[(t,shape(t)) for t in v] for k,v in T.items()}
pts=lambda d:[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',q)] for q in d.split('M') if q.strip()]
dr=open('drawing.svg').read(); dec=open('out/decor.svg').read()
hard=[]
for m in re.finditer(r'<path [^>]*>',dr):
    e=m[0]; d=re.search(r' d="([^"]*)"',e)[1]; i=re.search(r'id="([^"]*)"',e)[1]
    for p in pts(d):
        if len(p)<2: continue
        if i.startswith('floor') and len(p)>2:
            cov='rm-f-paper' in e
            hard.append(LineString(p).buffer(8 if cov else 3) if not cov else Polygon(p).buffer(8))
        else: hard.append(LineString(p).buffer(4.5))
floors=[Polygon(pts(re.search(r' d="([^"]*)"',m[0])[1])[0],[q for q in pts(re.search(r' d="([^"]*)"',m[0])[1])[1:] if len(q)>3]).buffer(0) for m in re.finditer(r'<path id="floor-\d+" class="rm-f-floor_field"[^>]*>',dr)]
hard+=floors
for m in re.finditer(r'<path id="(water|pond)[^>]*>',dec):
    P=pts(re.search(r' d="([^"]*)"',m[0])[1]); hard.append(Polygon(P[0],P[1:]).buffer(0).buffer(4))
for m in re.finditer(r'<use [^>]*href="#rm-(\S+?)"[^>]*>',dec):
    x,y,w,h=[float(re.search(rf' {k}="([^"]*)"',m[0])[1]) for k in('x','y','width','height')]
    r=re.search(r'rotate\((\S+) (\S+) (\S+)\)',m[0]); t=re.search(r'translate\((\d+)',m[0])
    if t: x=float(t[1])-x-w
    b=box(x,y,x+w,y+h)
    if r: b=Point(float(r[2]),float(r[3])).buffer(24)
    hard.append(b.buffer(22 if 'banner' in m[0] else 2 if 'mountain' in m[0] else 6))
# where mg sets a sign: the far end of each tunnel to Aydeewa Subterrane, and room for its number
for x,y in ((1102,860),(853,924),(476,1135),(719,1126),(1352,1200),(1122,1190),(738,1257),(665,1290),(870,1321),(744,1430)): hard.append(Point(x,y).buffer(26))
sys.path.insert(0,'.')
AY={l['id'] for l in json.load(open('out/labels.json'))['labels'] if l.get('link',{}).get('zone')==68}
out=subprocess.run(['./mgpy','svgq.py','labels'],capture_output=True,text=True).stdout
for m in re.finditer(r'^(\S+)  ".*  box ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',out,re.M):
    if m[1] not in AY: hard.append(box(*map(float,m.groups()[1:])).buffer(5))
import svgq
LINES={l['id']:svgq.leader_line(l,svgq.label_layout(l)) for l in json.load(open('out/labels.json'))['labels'] if 'leader' in l}
LINES={k:v for k,v in LINES.items() if v is not None}
for l in json.load(open('out/labels.json'))['labels']:
    if l['id'] in AY: continue
    x,y=l['anchor']['map']
    if 'leader' in l or 'arrow' in l:
        o=l['label']['offset']; q=l.get('leader',{}).get('points') or []
        if 'arrow' in l:
            a=l['arrow']; c,s=math.cos(math.radians(a['angle'])),math.sin(math.radians(a['angle'])); g=a['gap']; n=g+a['length']
            hard.append(LineString([(x+c*g,y+s*g),(x+c*n,y+s*n)]).buffer(14))
        else: hard.append(LineString([(x,y)]+[(x+u,y+v) for u,v in q]+[(x+o[0],y+o[1])]).buffer(7)); hard.append(LINES[l['id']].buffer(7)) if l['id'] in LINES else None
hard=unary_union(hard); shapely.prepare(hard)
placed=[];miss=[]
R=[(dx,dy) for dx in range(-44,45,3) for dy in range(-44,45,3) if math.hypot(dx,dy)<=44]; R.sort(key=lambda p:math.hypot(*p))
rank={'L':0,'M':1,'S':2}
for n,(cx,cy,k) in sorted(enumerate(C),key=lambda t:rank[t[1][2]]):
    best=None
    for st,kk in enumerate(order[k]):
        L=S[kk]; L=L[n%len(L):]+L[:n%len(L)]
        for t,g in L:
            for dx,dy in R:
                c=math.hypot(dx,dy)+13*st
                if best and c>=best[0]: break
                G=translate(g,cx+dx,cy+dy)
                if hard.intersects(G) or any(G.distance(o)<5 for o in placed): continue
                best=(c,t,cx+dx,cy+dy,G,kk); break
    if best: placed.append(best[4]); C[n]=(cx,cy,k,best)
    else: miss.append((cx,cy,k))
open('scratch/n.txt','w').write(f'{len(placed)} of {len(C)}')
print(len(placed),'of',len(C),'clumps; none for',miss); print([(c[0],c[1],c[2],c[3][5],round(c[3][2]),round(c[3][3])) for c in C if len(c)>3 and 600<c[0]<1160 and 780<c[1]<1400]);print({k:sum(1 for c in C if len(c)>3 and c[3][5]==k) for k in 'LMST'})
# each clump into the area whose old hills were nearest
old=open('scratch/first_decor.svg').read(); areas=[]
for a,b in re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',old,re.S):
    for h in re.findall(r'<use href="#rm-hill"[^>]*x="([\d.]+)" y="([\d.]+)"',b): areas.append((float(h[0])+18,float(h[1])+17,a))
add={};cnt=0
for c in C:
    if len(c)<4: continue
    _,t,X,Y,_,_=c[3]; a=min(areas,key=lambda q:math.hypot(q[0]-X,q[1]-Y))[2]
    for v,dx,dy,s,m in sorted(t,key=lambda p:p[2]):
        w,h,ax,ay=W[v]; x=X+dx;y=Y+dy+18; cnt+=1
        mir=f' transform="translate({2*x:g} 0) scale(-1 1)"' if m else ''
        add.setdefault(a,[]).append(f'<use href="#rm-bush-{v}" data-layer="decorations" x="{x-ax*s:.1f}" y="{y-ay*s:.1f}" width="{w*s:.1f}" height="{h*s:.1f}"{mir}/>')
for a,v in add.items():
    i=dec.index(f'<g id="{a}"'); j=dec.index('</g>',i); dec=dec[:j]+'\n'.join(v)+'\n'+dec[j:]
open('out/decor.svg','w').write(dec); print(cnt,'bushes')
