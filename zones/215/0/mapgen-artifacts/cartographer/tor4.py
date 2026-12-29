from lib import *
from collections import deque,defaultdict
SRC='scratch/before.svg'
B=(1235,1015,1395,1195)
z=np.load('scratch/tor.npz');h,h1=z['h'],z['h1']
E={a['id']:a for a in els(SRC)}
ps={i:poly(a) for i,a in E.items() if a['data-layer']=='floor-L0' and i!='floor-100' and poly(a).intersects(shapely.box(*B))}
yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]];X=B[0]+(xx+.5)/4;Y=B[1]+(yy+.5)/4
P=np.zeros(h.shape,int)
for i,g in ps.items():P[rast(g,B)&(P==0)]=int(i[6:])
hh=np.where(np.isfinite(h),h,h1)
ok=np.isfinite(hh)
# region of work: the Tor hole of floor-200 without its cracks and the boulders at its foot
tor=(X>1251)&(X<1377)&(Y>1027)&(Y<1181.5)
crack=(X>1286)&(X<1339)&(Y>1058)&(Y<1148)
rocks=((X>1372.2)&(Y>1049)&(Y<1061))|((X>1367.5)&(Y>1158)&(Y<1171))|((X>1277)&(X<1287)&(Y>1177))|((X>1372.5)&(Y>1115)&(Y<1123))|((X<1254.5)&(Y>1176))|((X>1259)&(X<1264)&(Y<1033))|((X>1291)&(X<1299)&(Y<1029))
W=tor&~crack&~rocks
k2=np.ones((2,2));k3=np.ones((3,3));four=ndi.generate_binary_structure(2,1)
A=ndi.binary_opening(ok&(P==0)&W,k2)
A|=ok&(P==0)&W&(hh>-18.5)&(hh<-14.5)&(X>1350)&(Y>1098)&(Y<1146)
# assign by flood with steps up to the climb
lab=P.copy();q=deque(zip(*np.nonzero((P>0)&ok&ndi.binary_dilation(A,four))))
# nearest height first: ledges take what is level with them
import heapq
hq=[]
def push(y,x):
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        v,u=y+dy,x+dx
        if 0<=v<h.shape[0] and 0<=u<h.shape[1] and A[v,u] and lab[v,u]==0:
            s=abs(hh[v,u]-hh[y,x])
            if s<=1.0: heapq.heappush(hq,(s,v,u,lab[y,x]))
for y,x in q:push(y,x)
while hq:
    s,v,u,l=heapq.heappop(hq)
    if lab[v,u]:continue
    lab[v,u]=l;push(v,u)
rest=A&(lab==0)
f=np.where(rest,hh,np.nan);L=measure.floors(f,1.0)
nid=440;new={}
used={int(m) for m in re.findall(r'id="floor-(\d+)',open(SRC).read())}
for c in np.unique(L[L>=0]):
    m=L==c
    if m.sum()/16<2.4: continue
    while nid in used:nid+=1
    lab[m]=nid;new[nid]=(m.sum()/16,X[m].min(),Y[m].min(),X[m].max(),Y[m].max(),hh[m].min(),hh[m].max());used.add(nid)
# drawn where the data has a cliff (not on the top, not the tested bay)
D0=ndi.binary_opening((P>0)&~ok&W,k3)
bay=(X>1349)&(X<1360)&(Y>1128)&(Y<1145)
Q=[(1252,1154,1256,1166),(1319,1033,1323,1039),(1314,1029,1319,1033),(1295,1035,1299,1039),(1257,1082,1261,1086)]
R=np.zeros(h.shape,bool)
for b in Q:R|=D0&(X>b[0])&(X<b[2])&(Y>b[1])&(Y<b[3])
R&=~bay
def ring(p,eps=.13):
    pts=np.asarray(p)[:-1];far=int(np.argmax(np.hypot(*(pts-pts[0]).T)))
    o=[]
    for part in (pts[:far+1],np.vstack([pts[far:],pts[:1]])):
        o+= [part[i] for i in measure.simplify(part,eps)[:-1]]
    return o
def dstr(g):
    out=[]
    for G in getattr(g,'geoms',[g]):
        if G.area<1.2:continue
        for r in [G.exterior]+[i for i in G.interiors if shapely.Polygon(i).area>=.4]:
            p=[(round(x,1),round(y,1)) for x,y in ring(r.coords)]
            if r is G.exterior and shapely.Polygon(p).area<1.7:break
            out.append('M'+' L'.join('%g,%g'%q for q in p)+' Z')
    return ' '.join(out)
s=open(SRC).read();log=[]
org=(B[0],B[1]);made=[]
for i in sorted(set(np.unique(lab))|set(np.unique(P[R]))):
    if i==0:continue
    fid=f'floor-{i}';add=(lab==i)&(P==0);rem=R&(P==i)
    if not add.any() and not rem.any():continue
    g=ps.get(fid,shapely.Polygon());a0=g.area
    if add.any(): g=g.union(measure.mask_polygon(add,4,org).buffer(.06,join_style='mitre'))
    # do not overlap other pieces
    oth=shapely.union_all([p for j,p in ps.items() if j!=fid]+made)
    if add.any(): g=g.difference(oth.difference(ps.get(fid,shapely.Polygon())))
    if rem.any(): g=g.difference(measure.mask_polygon(rem,4,org).buffer(.05,join_style='mitre'))
    g=g.buffer(0)
    if fid in ps:
        n=0;d=dstr(g)
        s,n=re.subn(r'(<path id="%s" [^>]* d=")[^"]*'%fid,lambda m:m.group(1)+d,s);assert n==1
    else:
        s=s.replace('</g>\n<g id="chasm"','<path id="%s" data-layer="floor-L0" class="rm-f-floor_field" d="%s"/>\n</g>\n<g id="chasm"'%(fid,dstr(g)))
    if fid in ps: ps[fid]=g
    else: made.append(g)
    b=[round(v) for v in ((lambda m:(X[m].min(),Y[m].min(),X[m].max(),Y[m].max()))(add if add.any() else rem))]
    log.append((fid,round(a0,1),round(g.area,1),'+%.1f'%(add.sum()/16),'-%.1f'%(rem.sum()/16),b))
open(SVG,'w').write(s)
for l in log:print(*l)
print('new',{k:tuple(round(float(x),1) for x in v) for k,v in new.items()})
