import json,re,math,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
S=2 # raster scale
dr=open('drawing.svg').read()
els=re.findall(r'<path id="([^"]+)" class="([^"]+)" data-layer="([^"]+)"[^>]*? d="([^"]+)"',dr)
def subs(d):
    out=[]
    for sp in re.findall(r'M[^M]*',d):
        pts=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sp)]
        out.append((pts,'Z' in sp))
    return out
floor=np.zeros((2048*S,2048*S),bool)
lines=Image.new('1',(2048*S,2048*S)); L=ImageDraw.Draw(lines)
walls={}
for i,c,l,d in els:
    if l.startswith('floor') :
        for pts,_ in subs(d):
            im=Image.new('1',(2048*S,2048*S)); ImageDraw.Draw(im).polygon([(x*S,y*S) for x,y in pts],fill=1); floor^=np.array(im)
    if c.startswith('rm-s'):
        for pts,z in subs(d):
            walls[i]=pts
            L.line([(x*S,y*S) for x,y in pts+(pts[:1] if z else [])],fill=1,width=3*S)
dist=N.distance_transform_edt(~np.array(lines))/S
# ---- road
R=json.load(open('scratch/road.json'))
gate=[(1041.1,786.4),(1062,789),(1085,788),(1105.8,782.4)]
def smooth(p,n=2):
    for _ in range(n):
        q=[p[0]]
        for a,b in zip(p,p[1:]): q+= [(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q+[p[-1]]
    return p
def band(p,w):
    p=smooth(p,1); l=[];r=[]
    for i,(x,y) in enumerate(p):
        a=p[max(0,i-1)];b=p[min(len(p)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1
        l.append((x-dy/n*w/2,y+dx/n*w/2)); r.append((x+dy/n*w/2,y-dx/n*w/2))
    return l+r[::-1]
W=8
main=R['ne'][::-1]+[(1096,786),(1085.5,787.7),(1074,788),(1062,788)]+R['main']+R['south'][1:]
road=[('road.main',band(main,W)),('road.west',band([(945,1329)]+R['west'][1:],W))]
rim=Image.new('1',(2048*S,2048*S));D=ImageDraw.Draw(rim)
for _,p in road: D.polygon([(x*S,y*S) for x,y in p],fill=1)
rdist=N.distance_transform_edt(~np.array(rim))/S
fmt=lambda p:'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in p)
out={}
def add(g,x): out.setdefault(g,[]).append(x)
# ---- sea
c=[(0,560)]+walls['wall-901']+walls['wall-902']+walls['wall-903']+walls['wall-904']
c=c+[(1205,2010),(1170,2048),(2048,2048),(2048,0),(0,0)]
add('coast','<path id="water.bastore-sea" data-layer="water" class="rm-f-water" d="%s Z"/>'%fmt(c))
# ---- ponds: holes of floor-1
names=[('water.promises',(590,1200)),('water.partings',(545,1390)),('water.pond-east',(1325,1262)),('water.pond-west',(688,1200))]
f1=[d for i,_,_,d in els if i=='floor-1'][0]
for pts,_ in subs(f1):
    cx=sum(p[0] for p in pts)/len(pts);cy=sum(p[1] for p in pts)/len(pts)
    for n,(x,y) in names:
        if math.hypot(cx-x,cy-y)<25:
            add('fields','<path id="%s" data-layer="water" class="rm-f-pond rm-s-water_edge" d="%s Z"/>'%(n,fmt(pts)))
for n,p in road: add('fields','<path id="%s" data-layer="decorations" class="rm-f-road" d="%s Z"/>'%(n,fmt(p)))
# ---- keep
add('fort','<path id="keep" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1315,867 L1341,867 L1341,893 L1315,893 Z"/>')
add('fort','<path id="keep.tower" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1324,876 L1332,876 L1332,884 L1324,884 Z"/>')
# ---- stencils
def shape(kind,s):
    if kind=='tree': pts=[(20*math.cos(a)*r,-32+17*math.sin(a)*r) for a in np.linspace(0,6.28,20) for r in(.5,1)]+[(0,-8),(0,2),(4,1),(-4,1),(21,-30),(-21,-30),(22,-24),(-22,-24),(18,-18),(-18,-18),(10,-16),(-10,-16)]
    elif kind=='mountain': pts=[(x,y) for y in(-2,-20,-40,-60,-76) for x in np.linspace(-1,1,9)*58*(1-(-y)/82)]
    else: pts=[(x,y) for y in(0,-10,-20,-30) for x in np.linspace(-1,1,5)*17*(1-(-y)/36)]
    return np.array(pts)*s
def look(A,P): return A[(P[:,1]*S).astype(int),(P[:,0]*S).astype(int)]
def place(kind,tx,ty,s,ok,rad):
    sh=shape(kind,s);best=None
    for dx in range(-rad,rad+1,2):
        for dy in range(-rad,rad+1,2):
            q=math.hypot(dx,dy)
            if q>rad or(best and q>=best[0]):continue
            P=sh+(tx+dx,ty+dy)
            if ok(P,tx+dx,ty+dy): best=(q,tx+dx,ty+dy)
    return best
Sz={'tree':(44,52,22,50),'mountain':(120,80,60,78),'hill':(36,34,18,32)}
def use(g,i,k,x,y,s,m):
    w,h,ax,ay=[v*s for v in Sz[k]]
    t=' transform="translate(%g 0) scale(-1 1)"'%(2*x) if m else ''
    add(g,'<use id="%s" data-layer="decorations" href="#rm-%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(i,k,x-ax,y-ay,w,h,t))
scl=[1,.92,1.06,.95,1.08,.9,1.03]
T=[(1197,725),(1248,710),(1281,737),(1120,757),(1152,772),(1224,770),(1020,790),(1081,810),(1044,825),(960,845),(992,870),(892,878),(861,930),(892,975),(856,1014),(887,1077),(856,1098),(920,1126),(953,1171),(988,1206),(956,1230),(985,1270),(1025,1277),(924,1306),(867,1351),(956,1350),(923,1382),(959,1425),(1060,1466),(1004,1497),(979,1532),(1063,1532),(1114,1564),(1091,1592),(1140,1600),(1120,1647)]
done=[]
fd=floor
left=list(enumerate(T,1))
for rad in(16,26,40):
    rest=[]
    for n,(x,y) in left:
        b=None
        for s,slack in((scl[n%7],3),(.9,3),(.9,0),(.9,-6),(.9,-12)):
            def ok(P,X,Y,sl=slack):
                Q=P if sl>=0 else (P-(X,Y-29*s))*(.72 if sl>-10 else .4)+(X,Y-29*s)
                if sl<-10: Q=np.vstack([Q,[(X,Y),(X,Y-8),(X,Y-14)]])
                return look(dist,P).min()>4 and look(rdist,Q).min()>max(sl,0) and look(fd,P).all() and all(math.hypot((X-a)/42,(Y-b)/50)>1 for a,b in done)
            b=place('tree',x,y+18,s,ok,rad)
            if b:break
        if not b: rest.append((n,(x,y)));continue
        done.append(b[1:]);use('fields','tree.%d'%n,'tree',b[1],b[2],s,n%2==0)
        if b[0]>26: print('tree',n,'moved',round(b[0]),b[1:])
    left=rest
print('left out',left,'placed',len(done))
M=[('hill',922,755,'north-rock'),('hill',898,803,'north-rock'),('hill',1187,790,'north-rock'),('hill',1203,840,'north-rock'),('hill',832,1180,'west-rock'),('hill',872,1215,'west-rock'),('hill',845,1250,'west-rock'),('hill',905,1240,'west-rock'),
('mountain',1083,900,'central-massif'),('mountain',1187,950,'central-massif'),('mountain',1000,935,'central-massif'),('mountain',1115,975,'central-massif'),('mountain',970,1000,'central-massif'),('mountain',1235,1050,'central-massif'),('mountain',1426,970,'central-massif'),('mountain',1410,1070,'central-massif'),('hill',1062,1040,'central-massif'),('hill',1215,1110,'central-massif'),('hill',1290,1130,'central-massif'),('hill',1330,1145,'central-massif'),('hill',1040,900,'central-massif')]
dm=[]
H={'mountain':68,'hill':30}
for n,(k,x,y,g) in enumerate(M,1):
    def ok(P,X,Y):
        if look(dist,P).min()<6 or look(floor,P).any(): return False
        return all(abs(X-a)>(50 if k==kk=='mountain' else 34 if k==kk else 64)*.95 or abs(Y-b)>(46 if k==kk=='mountain' else 26 if k==kk else 60 if False else 40) for a,b,kk in dm)
    s=scl[n%7];b=place(k,x,y+H[k],s,ok,60)
    if not b: print('no room',k,n,x,y);continue
    if b[0]>25: print(k,n,'moved',round(b[0]),b[1:])
    dm.append((b[1],b[2],k));use(g,'%s.%d'%(k,n),k,b[1],b[2],s,n%2==0)
base=open('decor.svg').read()
for g,xs in out.items(): base=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(xs)+'\n',base)
open('out/decor.svg','w').write(base)
