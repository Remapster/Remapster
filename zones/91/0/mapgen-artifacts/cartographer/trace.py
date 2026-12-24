import json,numpy as np,heapq
from PIL import Image,ImageDraw
from shapely.geometry import shape,Point,LineString
from shapely.prepared import prep
g=np.load('scratch/slope.npy'); O=475
W={'A':[(308,494),(322,528),(341,550),(335,588)],'B':[(247,574),(250,625),(278,640),(278,672)],'C':[(182,606),(190,630),(212,640),(212,680)],
'D':[(92,815),(125,852),(145,848)],'E':[(307,765),(313,800),(312,835)],'F':[(335,658),(390,660),(407,690),(407,718)],
'G':[(467,606),(470,655),(530,668),(537,700),(600,765),(630,795),(628,850),(660,885),(660,912)],
'H':[(588,658),(620,662),(630,700),(632,755),(690,770),(665,800),(662,850),(690,860),(690,900)],
'I':[(685,628),(662,650),(690,690),(722,720),(725,800),(720,860)],'J':[(755,700),(757,745),(790,760)],
'K':[(575,850),(535,855),(500,900),(505,945),(560,950)],'L':[(312,896),(310,935),(335,950),(390,945),(408,965),(405,1020),(470,1048),(506,1102)],
'M':[(248,924),(250,945),(290,980),(330,985),(370,1015),(375,1050),(400,1077),(437,1080),(440,1135)],
'N':[(432,915),(438,1000),(478,1015)],'O':[(660,1020),(662,1085)],'P':[(690,1105),(725,1145),(722,1195)]}
def path(a,b):
    c=1/(0.08+np.minimum(g,1.6))**1.6
    x0,x1=sorted((a[0],b[0]));y0,y1=sorted((a[1],b[1])); x0-=25;y0-=25;x1+=25;y1+=25
    D={a:0};P={};q=[(0,a)]
    while q:
        d,p=heapq.heappop(q)
        if p==b: break
        if d>D[p]: continue
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                n=(p[0]+dx,p[1]+dy)
                if n==p or not(x0<=n[0]<=x1 and y0<=n[1]<=y1): continue
                e=d+c[n[1],n[0]]*(1.414 if dx and dy else 1)
                if e<D.get(n,1e18): D[n]=e;P[n]=p;heapq.heappush(q,(e,n))
    r=[b]
    while r[-1]!=a: r.append(P[r[-1]])
    return r[::-1]
def snap(p,r=5):
    s=g[p[1]-r:p[1]+r+1,p[0]-r:p[0]+r+1]; i=np.unravel_index(s.argmax(),s.shape); return (p[0]-r+int(i[1]),p[1]-r+int(i[0]))
fs=json.load(open('walkable.geojson'))['features']; pz=shape(fs[0]['geometry']); print(pz.bounds)
walk=prep(pz.buffer(0))
out={}
for k,w in W.items():
    w=[w[0]]+[snap(p) for p in w[1:-1]]+[w[-1]]
    L=[w[0]]
    for a,b in zip(w,w[1:]): L+=path(a,b)[1:]
    pts=[(x+O,y+O) for x,y in L]
    blocked=[not walk.contains(Point(x+.5,y+.5)) for x,y in pts]
    s=''.join('#' if b else '.' for b in blocked)
    print(k,len(pts),''.join('%d'%min(9,g[y,x]*5) for x,y in L)); print('  ',s)
    out[k]=dict(pts=pts,blocked=blocked)
json.dump(out,open('scratch/ledges.json','w'))
