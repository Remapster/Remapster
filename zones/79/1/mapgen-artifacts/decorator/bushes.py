import re,json,math,random
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
from shapely import affinity
src=open('drawing.svg').read(); dec=open('out/decor.svg').read()
def rings(d): return [[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M') if s.strip()]
def poly(d):
    g=Polygon()
    for r in rings(d):
        if len(r)>3: g=g.symmetric_difference(Polygon(r).buffer(0))
    return g
hard=[]
for t in re.findall(r'<path [^>]*>',src):
    d=re.search(r' d="([^"]*)"',t)[1]
    if 'id="floor' in t: hard.append(poly(d).buffer(4))
    else: hard+= [LineString(r).buffer(6) for r in rings(d) if len(r)>1]
for t in re.findall(r'<path [^>]*>',dec):
    if 'id="water.' in t: hard.append(poly(re.search(r' d="([^"]*)"',t)[1]).buffer(5))
hard.append(box(1386,1135,1426,1171))
for l in json.load(open('out/labels.json'))['labels']:
    a=l.get('arrow')
    if a:
        x,y=l['anchor']['map']; r=math.radians(a['angle']); L=a['length']
        hard.append(LineString([(x,y),(x+L*math.cos(r),y+L*math.sin(r))]).buffer(9))
        hard.append(Point(x+L*math.cos(r),y+L*math.sin(r)).buffer(15))
for b in [(800,1217,972,1262),(1025,615,1275,660),(1017,497,1163,532),(1205,1231,1313,1291)]: hard.append(box(*b).buffer(7))
H=unary_union(hard)
from shapely.prepared import prep
PH=prep(H)
S={1:((88,54),(44,51),[(0,52),(3,34),(22,6),(56,0),(74,14),(88,42),(86,54)]),
   2:((62,41),(31,38),[(0,26),(18,5),(48,0),(62,22),(54,38),(8,41)]),
   3:((32,25),(16,23),[(0,3),(28,0),(32,20),(26,25),(2,25)])}
# centre x, y, width, height of each cluster of the game map, less 440,540
C=[(965,60,40,30),(877,128,55,35),(1010,128,65,35),(842,192,65,40),(760,232,80,50),(815,285,60,40),(1032,252,40,25),(603,312,80,50),(952,318,85,50),(595,378,40,30),(627,415,40,30),(808,370,50,35),(985,395,60,45),(770,428,90,40),(722,470,35,30),(825,468,40,35),(1035,458,85,50),(1075,517,55,35),(622,540,60,60),(172,550,55,40),(285,555,80,45),(475,558,80,35),(403,575,40,28),(740,580,50,35),(868,575,30,25),(918,550,60,60),(1035,585,65,40),(245,615,60,35),(150,635,40,30),(460,625,90,50),(545,648,60,40),(115,658,45,30),(815,642,60,35),(910,622,40,30),(400,683,50,30),(800,715,90,50),(912,690,75,45),(160,728,40,30),(285,745,75,45),(180,785,35,30),(825,770,60,40),(880,806,50,35),(535,822,30,30),(600,838,90,45),(715,836,40,35),(790,843,75,45),(365,825,35,25),(318,857,60,35),(210,872,75,45),(945,845,35,25),(880,888,70,35),(545,895,50,40)]
R=random.Random(79)
def shape(v,x,y,s,m):
    (w,h),(ax,ay),p=S[v]
    q=[((-1 if m else 1)*(a-ax)*s+x,(b-ay)*s+y) for a,b in p]
    return Polygon(q)
def seqs(w,h):
    a=w*h
    if a>=3400: return [(1,2,3,2,3,3),(1,2,3,2,3),(1,2,3,3),(2,3,2,3),(2,3,3),(2,3),(3,3)]
    if a>=2000: return [(1,3,2,3),(1,2,3),(2,3,2,3),(2,3,3),(2,3),(3,3,3),(3,3)]
    if a>=1400: return [(2,3,2),(2,3,3),(2,3),(3,3,3),(3,3)]
    return [(2,3),(3,3,3),(3,3)]
order=sorted(range(len(C)),key=lambda i:-C[i][2]*C[i][3]); used=[];res={}
for i in order:
    cx,cy,w,h=C[i]; cx+=440; cy+=540; best=None
    for k,sq in enumerate(seqs(w,h)):
        for _ in range(250 if w*h>=2000 else 1500):
            P=[];U=Polygon()
            for n,v in enumerate(sq):
                for _t in range(14):
                    s=round(R.uniform(.9,1.08),2); m=R.random()<.5
                    if n==0: x=cx+R.gauss(0,12);y=cy+h*.3+R.gauss(0,10)
                    else:
                        x=cx+R.uniform(-.6,.6)*(w+14); y=cy+h*.3+R.uniform(-.6,.5)*(h+6)
                    x=round(x);y=round(y); g=shape(v,x,y,s,m)
                    if PH.intersects(g) or any(g.distance(o)<6 for o in used): continue
                    if n:
                        f=g.intersection(U).area/g.area
                        if not .08<f<.4: continue
                        if any(q[0]==v and v==2 and shape(*q).intersects(g) for q in P): continue
                    P.append((v,x,y,s,m));U=U.union(g);break
                else: break
            if len(P)<len(sq): continue
            c=U.centroid; T=box(cx-w/2,cy-h/2,cx+w/2,cy+h/2)
            sc=math.hypot(c.x-cx,c.y-cy)+k*7-25*U.intersection(T).area/T.area+45*U.difference(T.buffer(9)).area/T.area
            if best is None or sc<best[0]: best=(sc,P,U,math.hypot(c.x-cx,c.y-cy))
    if not best: print('NONE',i,cx,cy); continue
    used.append(best[2]); res[i]=best[1]
    print(i,(cx,cy),len(best[1]),'off',round(best[3]))
f=lambda n:f'{n:.1f}'.rstrip('0').rstrip('.')
M=[];W=[]
for i in sorted(res):
    for v,x,y,s,m in sorted(res[i],key=lambda q:q[2]):
        (w,h),(ax,ay),_=S[v]
        t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
        (W if C[i][0]<370 else M).append(f'<use href="#rm-bush-{v}" data-layer="decorations" x="{f(x-ax*s)}" y="{f(y-ay*s)}" width="{f(w*s)}" height="{f(h*s)}"{t}/>')
A=[(1117,1160,.65,'one-way-i9'),(1373,712,.5,'one-way-k6'),(1339,808,.5,'one-way-j6')]
M+=[f'<use id="{n}" href="#rm-one-way" data-layer="decorations" x="{f(X-44*K)}" y="{f(Y-21*K)}" width="{f(112*K)}" height="{f(40*K)}" transform="rotate(90 {X} {Y})"/>' for X,Y,K,n in A]
dec=re.sub(r'<use (?:id="one-way-\w+" )?href="#rm-(hill|mountain|bush-\d|one-way)"[^>]*/>\n','',dec)
dec=dec.replace('<use id="camp-tent"','\n'.join(M)+'\n<use id="camp-tent"',1)
dec=re.sub(r'(<path id="edge.pond-west"[^>]*/>\n)',lambda m:m[1]+'\n'.join(W)+'\n',dec)
open('out/decor.svg','w').write(dec); print(len(M)+len(W)-3,'bushes',len(res),'clumps')
