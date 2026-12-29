# walkable ground lost inside drawn hills that would join two pieces of drawn way: local detour test
import json,re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S=4;X0,Y0=540,760;W,H=1000*S,580*S
g=json.load(open('walkable.geojson'))
im=Image.new('1',(W,H))
from shapely.geometry import shape,Polygon
def draw(polys):
    a=np.zeros((H,W),bool)
    for P in polys:
        m=Image.new('1',(W,H));d=ImageDraw.Draw(m)
        T=lambda c:[((x-X0)*S,(y-Y0)*S) for x,y in c]
        d.polygon(T(P.exterior.coords),fill=1)
        for i in P.interiors:d.polygon(T(i.coords),fill=0)
        a|=np.array(m)
    return a
ps=[]
for f in g['features']:
    s=shape(f['geometry']); ps+=list(getattr(s,'geoms',[s]))
ps=[p for p in ps if p.geom_type=='Polygon' and p.area>1]
w=draw(ps)
dr=open('drawing.svg').read()
fl=np.zeros((H,W),bool)
for fid in ('floor-100','floor-200'):
    d=re.search(r'\sd="([^"]+)"',re.search(r'<path[^>]*id="%s"[^>]*>'%fid,dr).group(0)).group(1)
    for r in d.split('M')[1:]:
        v=[float(q) for q in re.findall(r'-?\d+\.?\d*',r)]
        m=Image.new('1',(W,H));ImageDraw.Draw(m).polygon([((x-X0)*S,(y-Y0)*S) for x,y in zip(v[::2],v[1::2])],fill=1);fl^=np.array(m)
np.savez_compressed('scratch/s.npz',w=w,fl=fl)
a=np.array(Image.open('heightmap.land.webp').crop((X0*4,Y0*4,(X0+1000)*4,(Y0+580)*4))).astype(float);h=a[:,:,0]/3-42.58;h[a[:,:,3]==0]=np.nan
lost=nd.binary_opening(w&~fl,iterations=3)
L,n=nd.label(lost)
for k,o in enumerate(nd.find_objects(L)):
    m=L[o]==k+1
    if m.sum()/16<8: continue
    p=tuple(slice(max(0,q.start-24),q.stop+24) for q in o)
    M=L[p]==k+1; F=fl[p]
    c=nd.binary_dilation(M,iterations=7)&F
    # contact sites: separated when local floor (window) is not joined
    G,z=nd.label(nd.binary_erosion(F,iterations=3)|(c)); A,cn=nd.label(nd.binary_dilation(c,iterations=2))
    big=[i for i in range(1,cn+1) if (A==i).sum()>60]
    if len(big)<2: continue
    ys,xs=np.where(M); hv=h[p][M]
    print(round((xs.mean()+p[1].start)/4+X0),round((ys.mean()+p[0].start)/4+Y0),'area',round(M.sum()/16),'sites',len(big),'joined locally',len({int(np.bincount(G[A==i]).argmax()) for i in big})==1,'h',np.nanpercentile(hv,[5,50,95]).round(1))
