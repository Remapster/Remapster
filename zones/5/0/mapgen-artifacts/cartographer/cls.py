import json,sys
sys.path.insert(0,'.')
import numpy as np
from PIL import Image, ImageDraw
from shapely.geometry import shape
from scipy import ndimage as nd
S=2
def H(t):
    a=np.array(Image.open(f'heightmap.{t}.webp')); k=a.shape[0]//4096; a=a[k//2::k,k//2::k] if k>1 else a
    j=json.load(open(f'heightmap.{t}.json'))['height']
    h=j['min']+a[...,0].astype(float)/255*(j['max']-j['min']); h[a[...,3]<128]=np.nan
    return h
hs,ht=H('surface'),H('tunnels')
N=4096
def ras(fs):
    m=Image.new('L',(N,N));d=ImageDraw.Draw(m)
    for f in fs:
        s=shape(f['geometry'])
        d.polygon([(x*S,y*S) for x,y in s.exterior.coords],fill=1)
        for i in s.interiors:
            pass
            d.polygon([(x*S,y*S) for x,y in i.coords],fill=0)
    return np.array(m)>0
F=json.load(open('walkable.geojson'))['features']
w=np.zeros((N,N),bool)
for f in F: w|=ras([f])
tun=w&~np.isnan(ht)&(np.isnan(hs)|(np.abs(hs-ht)>3))
np.savez_compressed('scratch/cls.npz',w=w,tun=tun,hs=hs,ht=ht)
im=np.full((N,N,3),255,np.uint8); im[w]=(150,220,150); im[tun]=(230,120,40)
def crop(n,b,z=1):
    x0,y0,x1,y1=[v*S for v in b]; i=Image.fromarray(im[y0:y1,x0:x1]);
    i=i.resize((i.width*z,i.height*z),0);i.save(f'scratch/{n}.png')
crop('all',(480,580,1580,1560))
