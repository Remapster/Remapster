import json, re, numpy as np
from PIL import Image
from scipy import ndimage as nd
import shapely
from shapely.geometry import shape, Polygon, MultiPolygon, LineString, box, Point
from shapely.ops import unary_union, linemerge
from PIL import ImageDraw
X0,Y0,X1,Y1=690,560,1560,1560; K=2
W=(X1-X0)*K; H=(Y1-Y0)*K
Image.MAX_IMAGE_PIXELS=None
a=np.asarray(Image.open('heightmap.landing.webp').getchannel('A').crop((X0*4,Y0*4,X1*4,Y1*4)))>0
S=a.reshape(H,2,W,2).mean((1,3))>=.5
def mask(g):
    im=Image.new('1',(W,H)); d=ImageDraw.Draw(im)
    for p in getattr(g,'geoms',[g]):
        if p.is_empty: continue
        d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in p.exterior.coords],fill=1)
        for r in p.interiors: d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in r.coords],fill=0)
    return np.asarray(im)
yy,xx=np.mgrid[0:H,0:W]; px=xx/K+X0+.25; py=yy/K+Y0+.25
S=nd.binary_closing(S,iterations=2)|S
S|=(px>1020)&(px<1124)&(py>1020)&(py<1092)          # hole in the data of the big island
S[:(608-Y0)*K+1]=S[(608-Y0)*K+2]                    # carry the cut edge on, clipped again below
F=[f for f in json.load(open('walkable.geojson'))['features'] if f['properties']['level']==0]
polys=[]
for f in F:
    g=shape(f['geometry']).buffer(0)
    for p in getattr(g,'geoms',[g]):
        if p.area>90: polys.append(Polygon(p.exterior))
isl=[(1040,1100),(1160,960),(1230,1088)]
polys=[p.buffer(3) if any(p.contains(Point(q)) for q in isl) else p for p in polys]
L=unary_union(polys)
cut=[Polygon([(945,780),(1010,780),(1010,852),(977,852),(976,835),(974,823),(971,817.5),(945,814)]),
     Polygon([(1310,1255),(1264,1255),(1263,1290),(1264,1310),(1266,1321),(1275,1326),(1310,1326)]),
     Polygon([(914,1046),(935,1046),(935,1122),(914,1122)])]
L=L.difference(unary_union(cut))
Lm=mask(L); Lm=np.array(Lm); Lm[:(608-Y0)*K+1]=Lm[(608-Y0)*K+3]
# tunnels: what of S lies behind the mouths
T=[Polygon([(690,790),(870,790),(879,808),(890,813.5),(880,835),(690,835)]),
   Polygon([(690,968),(856,968),(860,976),(872,985),(872,1126),(885,1128),(885,1140),(885,1150),(913,1185),(920,1199),(916,1213),(906,1220),(890,1240),(830,1400),(690,1400)]),
   Polygon([(1160,1357.5),(1190,1357.5),(1210,1351),(1235,1360),(1235,1530),(1030,1530),(1030,1470),(1090,1450),(1100,1357.5)])]
Tm=mask(unary_union(T))&S
S&=~((py>1356.5)&(py<1361)&(px>1155)&(px<1188)); Tm&=S
d=lambda r:nd.generate_binary_structure(2,1)
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
wat=nd.binary_opening(S&~Lm&~Tm,disk(6))
# only pieces of water worth it
lab,n=nd.label(wat); sz=nd.sum(wat,lab,range(1,n+1)); wat=np.isin(lab,1+np.where(sz>1500*K*K)[0])
land=S&~wat&~Tm
lab,n=nd.label(land); sz=nd.sum(land,lab,range(1,n+1)); keep=np.isin(lab,1+np.where(sz>90*K*K)[0])
drop=land&~keep
M=[~S|(drop&~nd.binary_dilation(wat,iterations=3)), wat|(drop&nd.binary_dilation(wat,iterations=3)), keep, Tm]
sig=[1.6*K]*3+[.9*K]
G=np.stack([nd.gaussian_filter(m.astype(float),1.3*K) for m in M]); C=G.argmax(0)
C[py<608]=0
def poly(m):
    bs=[]
    for r in range(m.shape[0]):
        e=np.flatnonzero(np.diff(np.r_[0,m[r].astype(int),0]))
        for s,t in zip(e[::2],e[1::2]): bs.append(box(X0+s/K,Y0+r/K,X0+t/K,Y0+(r+1)/K))
    g=unary_union(bs); return [p for p in getattr(g,'geoms',[g])]
P=[]; kind=[]
for k in range(4):
    for p in poly(C==k):
        P.append(p); kind.append(k)
# small remains go to their main neighbour
import itertools
big=[i for i,p in enumerate(P) if p.area>=60]
for i,p in enumerate(P):
    if i in big: continue
    j=max(big,key=lambda b:P[b].boundary.intersection(p.boundary).length); P[j]=P[j].union(p)
P=[P[i] for i in big]; kind=[kind[i] for i in big]
Q=shapely.coverage_simplify(np.array(P),2.5)
import pickle; pickle.dump((list(Q),kind),open('scratch/cov.pkl','wb'))
for p,k in zip(Q,kind): print(k,round(p.area),[round(v) for v in p.bounds],len(p.exterior.coords),len(p.interiors))
