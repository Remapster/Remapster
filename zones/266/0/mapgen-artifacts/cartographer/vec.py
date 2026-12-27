import sys;sys.path.insert(0,'scratch')
from net import *
from PIL import ImageFont
from shapely.ops import linemerge,unary_union,polygonize,snap
from shapely.geometry import MultiLineString,box
from shapely.strtree import STRtree
from collections import defaultdict
S=np.load('scratch/S.npy');LL=np.load('scratch/LL.npy');z2=np.load('scratch/s2.npz')
keepends=[(530,845),(556,845),(723,1098),(749,1100),(851,1465),(877,1468),(1170,1530),(1197,1532),(1362,910),(1388,910),(1432,1335),(1430,1361),(1690,1142),(1687,1168)]
joins=[(767,652),(833,652),(868,1129),(954,1220),(1029,1220),(992,1649),(1054,1649)]
keepends+=joins
pts=set(map(tuple,np.argwhere(S)));seg=[]
for y,x in pts:
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        q=(y+dy,x+dx)
        if q in pts and (dy*dx==0 or ((y+dy,x) not in pts and (y,x+dx) not in pts)): seg.append(((x,y),(q[1],q[0])))
adj=defaultdict(set)
for p,q in seg: adj[p].add(q);adj[q].add(p)
def edges():
    out=[];seen=set();nodes=[p for p in adj if len(adj[p])!=2 and adj[p]]
    for n in nodes:
        for m in list(adj[n]):
            if (n,m) in seen:continue
            path=[n,m];seen.add((n,m))
            while len(adj[path[-1]])==2:
                a,b=adj[path[-1]];path.append(b if a==path[-2] else a)
            seen.add((path[-1],path[-2]));out.append(path)
    used={p for e in out for p in e}
    for p in list(adj):
        if p in used or not adj[p]:continue
        path=[p,next(iter(adj[p]))]
        while path[-1]!=p:
            a,b=adj[path[-1]];path.append(b if a==path[-2] else a)
        used|=set(path);out.append(path)
    return out
pruned=[]
def tip(p):return any((p[0]-a)**2+(p[1]-b)**2<9**2 for a,b in keepends)
while True:
    E=edges();n=0
    for e in E:
        ends=[p for p in(e[0],e[-1]) if len(adj[p])==1]
        if e[0]==e[-1] and len(e)<40 or ends and not any(tip(p) for p in ends):
            for p,q in zip(e,e[1:]):adj[p].discard(q);adj[q].discard(p)
            pruned.append(e);n+=1
    if not n:break
# small loops
nodes={p for p in adj if len(adj[p])>2}
def smooth(e):
    a=np.array(e,float)
    if len(a)<7:return a
    closed=e[0]==e[-1]
    b=ni.gaussian_filter1d(a[:-1] if closed else a,2.0,axis=0,mode='wrap' if closed else 'nearest')
    if closed:b=np.vstack([b,b[:1]])
    else:b[0],b[-1]=a[0],a[-1]
    return b
lines=[]
for e in E:
    l=LineString(smooth(e)).simplify(1.4)
    c=[(int(round(x)),int(round(y))) for x,y in l.coords]
    c=[c[0]]+[q for p,q in zip(c,c[1:]) if q!=p]
    if len(c)>1:lines.append(c)
json.dump(lines,open('scratch/lines.json','w'));json.dump([list(map(list,e)) for e in pruned],open('scratch/pruned.json','w'),default=int)
print(len(lines),len(pruned),sum(map(len,lines)))
polys=list(polygonize(unary_union([LineString(c) for c in lines])))
im=Image.new('RGB',(1600*2,1240*2),(245,245,245));d=ImageDraw.Draw(im)
f=lambda c:[((x-200)*2,(y-520)*2) for x,y in c]
for i,p in enumerate(sorted(polys,key=lambda p:-p.area)):
    q=p.representative_point();print(i,round(p.area),round(q.x),round(q.y),end='|')
for e in pruned:
    if len(e)>=28:
        d.line(f(e),fill=(0,120,255),width=3);m=e[len(e)//2];d.text((f([m])[0][0]+6,f([m])[0][1]),f'{e[0][0]},{e[0][1]} {e[-1][0]},{e[-1][1]}',fill=(0,60,160),font=ImageFont.load_default(17))
for c in lines:d.line(f(c),fill=(90,30,10),width=4)
for i,p in enumerate(sorted(polys,key=lambda p:-p.area)):
    q=p.representative_point();d.text(f([(q.x,q.y)])[0],str(i),fill=(220,0,0),font=ImageFont.load_default(26)) if 1 else d.text(f([(q.x,q.y)])[0],str(i),fill=(220,0,0))
im.save('scratch/vec.png')
