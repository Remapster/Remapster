import sys; sys.path[:0]=['.','scratch']
import numpy as np, pickle, re, measure, shapely
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from shapely.geometry import LineString, Polygon, Point, box, MultiLineString
from shapely.ops import unary_union
def parts(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type in('Polygon','LineString') and not p.is_empty]
G=pickle.load(open('scratch/geo.pkl','rb')); floor,S,seaP=G['floor'],G['S'],G['seaP']
N=2048
def ras(g,buf=0):
    im=Image.new('L',(N,N),0); d=ImageDraw.Draw(im)
    for p in parts(g):
        if p.geom_type=='LineString': d.line(list(p.coords),fill=1,width=3); continue
        d.polygon(list(p.exterior.coords),fill=1)
        for r in p.interiors: d.polygon(list(r.coords),fill=0)
    return np.array(im)>0
def noise(seed,s):
    a=nd.gaussian_filter(np.random.default_rng(seed).normal(size=(N,N)),s); return a/a.std()
src=open('scratch/r0.svg').read()
P=re.findall(r'<path id="([^"]+)" class="([^"]+)" data-layer="([^"]+)"[^>]*? d="([^"]+)"',src)
wall=[]
for i,c,l,d in P:
    if l=='walls' and c=='rm-s-wall' and i not in ['wall-%d'%k for k in range(1,9)]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
        if d.endswith('Z'): p.append(p[0])
        wall.append(LineString(p))
# lines that run along the old floor edge are real cliffs: the floor keeps to them
edge=unary_union([LineString(r.coords) for p in parts(floor) for r in [p.exterior,*p.interiors]])
real=[]
for w in wall:
    k=w.intersection(edge.buffer(4))
    real+=[g for g in parts(k) if g.geom_type=='LineString' and g.length>=16]
W=ras(unary_union(real)) ; dW=nd.distance_transform_edt(~W)
az=ras(box(1540,790,1650,868)); dW=np.minimum(dW,nd.distance_transform_edt(~az))
m=ras(floor).astype(float)
old=nd.gaussian_filter(m,3)-.5
new=nd.gaussian_filter(m,13)-(.33+.10*np.clip(noise(5,17),-1.6,1.6))
w=np.clip((dW-5)/16,0,1); F=(w*new+(1-w)*old)>0
lab,n=nd.label(F); sz=np.bincount(lab.ravel()); F=np.isin(lab,[i for i in range(1,n+1) if sz[i]>4000])
gmS=ras(S); inl=ras(seaP.buffer(3)); land=(~gmS)&~inl
pickle.dump(dict(F=F,land=land,m=m>0,dW=dW,real=real,wall=wall,inl=inl),open('scratch/r1.pkl','wb'))
g=Image.open('views/gamemap-64-64-1984-1984-x1.png').convert('RGB'); pic=Image.new('RGB',(N,N),(200,200,200)); pic.paste(g,(64,64)); a=np.array(pic)
def rim(x): return x^nd.binary_erosion(x)
a[rim(m>0)]=(220,0,0); a[rim(land)]=(0,60,220); a[rim(F)]=(0,150,0); a[W]=(90,0,0)
im=Image.fromarray(a)
im.crop((1040,1180,1420,1880)).resize((760,1400)).save('scratch/q1.png'); im.crop((560,480,1240,860)).resize((1360,760)).save('scratch/q2.png'); im.crop((280,840,1240,1860)).save('scratch/q3.png'); im.crop((1000,960,1760,1500)).resize((1520,1080)).save('scratch/q4.png')
