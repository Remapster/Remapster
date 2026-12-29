# r0 2026-12-29: the Tor's floor: + narrow ledges the 50 degree cut lost, + small steps (1 yalm or less), + the tested places. Vector union on the old pieces, nothing else changes.
import sys,re,json,os;sys.path[:0]=['.','scratch']
import numpy as np,shapely,measure,subprocess
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
import terr
SRC,OUT='scratch/prev_r0.svg','scratch/tor_new.svg'
b=terr.b;TOR=box(1247,1024,1379,1183);CR=box(1284,1058,1342,1148).difference(unary_union([Polygon([(1330,1058),(1342,1058),(1342,1068)])]))
f,g,k,o,w,t,s,X,Y=terr.terraces(SRC)
src=open(SRC).read();polys=lambda G:[p for p in getattr(G,'geoms',[G]) if p.geom_type=='Polygon' and p.area>0]
def rings(d):return [[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
body=re.search(r'<g id="parradamo-tor"[^>]*>(.*?)</g>',src,re.S)[1]
old=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"/>',body):
    r=rings(m[2]);old.append((m[1],Polygon(r[0],[q for q in r[1:] if len(q)>2]).buffer(0)))
def fine(mask,sig=1.2,z=3):
    a=nd.gaussian_filter(np.kron(mask,np.ones((z,z))).astype(float),sig*z/2)>.5
    return measure.mask_polygon(a,k*z,o)
inT=shapely.contains_xy(TOR.difference(CR),X,Y)&(X+Y*0>0)
obst=[];                                                     # hills and rocks as drawn
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]* d="([^"]+)"/>',src):
    r=rings(m[2])
    if m[2].strip().endswith('Z') and len(r[0])>2: obst.append(Polygon(r[0]).buffer(0))
OB=unary_union(obst)
inT&=~shapely.contains_xy(OB.buffer(1),X,Y)
# 1. ledges
l,n=nd.label(t&inT,np.ones((3,3)));keep=np.zeros(t.shape,bool);log=[]
for i,sl in enumerate(nd.find_objects(l),1):
    q=l[sl]==i;L=np.hypot(np.ptp(X[sl][q]),np.ptp(Y[sl][q]))
    if g[sl][q].min()>11.5 or np.mean(s[sl][q])>55 or q.sum()<7:continue
    near=nd.binary_dilation(np.pad(q,8),np.ones((3,3)),iterations=5)
    y0,x0=sl[0].start-8,sl[1].start-8;W_=w[max(0,y0):sl[0].stop+8,max(0,x0):sl[1].stop+8]
    if L<1.8 and not (near[-W_.shape[0]:,-W_.shape[1]:]&W_).any():continue
    keep[sl]|=q
A=w|keep
# 2. small steps: a bare strip whose floor above and floor below lie 1 yalm apart or less
from torslope import field
G=field(f,k,1.0);nn=np.hypot(G[1],G[2])+1e-6;uy,ux=np.nan_to_num(G[1]/nn),np.nan_to_num(G[2]/nn)
yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]]
fin=np.isfinite(f)
def steps(A,reach=6):
    hu=np.full(f.shape,np.nan);hd=np.full(f.shape,np.nan);du=np.full(f.shape,99.);dd=np.full(f.shape,99.)
    for r in range(1,reach+1):
        for sg,h,d in((1,hu,du),(-1,hd,dd)):
            a=np.clip(np.round(yy+sg*uy*r).astype(int),0,f.shape[0]-1);c=np.clip(np.round(xx+sg*ux*r).astype(int),0,f.shape[1]-1)
            hit=A[a,c]&np.isnan(h);h[hit]=f[a,c][hit];d[hit]=r
    return ~A&fin&inT&(du+dd<=reach+1)&(np.abs(hu-hd)<=1.0)
for _ in range(2):A|=steps(A)
new=fine((A&~w)|(nd.binary_dilation(A&~w)&w))
base=unary_union([p for _,p in old])
F=unary_union([base,new.buffer(.03)])
# 3. links
extra=[]
if os.path.exists('scratch/joins.json'): extra=[LineString(p).buffer(.45) for p in json.load(open('scratch/joins.json')) if len(p)>1]
# 4. tested in the game (feedback): the bay, the end by 1366,1078, the two ways up
TEST=json.load(open('scratch/tested.json'))
J=unary_union(extra) if extra else Polygon()
F=unary_union([F,J]+[LineString(p).buffer(.5) for p in TEST['ramps']])
near=lambda m:unary_union(polys(measure.mask_polygon(m,k,o)))
for p in TEST['ledges']:
    band=LineString(p).buffer(.42);z=shapely.contains_xy(LineString(p).buffer(4),X,Y)
    far=unary_union([near(z&(g>-13)),near(z&(g<-18.6))])          # the ledge above and the ground below stay apart from it
    F=unary_union([F.difference(band.buffer(.3).intersection(far)),band])
# the plain's floor is drawn too: keep the Tor's floor off the hills
F=F.difference(OB)
F=unary_union([q for p in polys(F) for q in polys(shapely.set_precision(p,.1))])
F=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>.35]) for p in polys(F)])
ps=[q for p in polys(F) for q in polys(shapely.set_precision(shapely.make_valid(p.simplify(.13)),.1)) if q.area>=2.2]
ps.sort(key=lambda p:-p.area)
fm=lambda cs:' L'.join(f'{x:.1f},{y:.1f}' for x,y in cs)
used=set();nx=[400];rows=[]
for p in ps:
    c=sorted(((q.intersection(p).area,i) for i,q in old if i not in used),reverse=True)
    if c and c[0][0]>.4: i=c[0][1]
    else: nx[0]+=1;i=f'floor-{nx[0]}'
    used.add(i);rows.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="'+' '.join('M'+fm(r.coords[:-1])+' Z' for r in[p.exterior,*p.interiors])+'"/>')
out=src.replace(body,'\n'+'\n'.join(rows)+'\n');open(OUT,'w').write(out)
print('pieces before',len(old),'now',len(ps),'area',round(base.area),round(unary_union(ps).area))
