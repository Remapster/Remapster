import json,subprocess,glob
import numpy as np
from PIL import Image,ImageDraw
from shapely.geometry import shape
import sys;X0,Y0,X1,Y1=map(int,sys.argv[2:6])
f=glob.glob('%s/map-*.png'%sys.argv[1])[0]
im=np.asarray(Image.open(f).convert('RGB')).astype(int);print(f,im.shape)
Z=im.shape[1]/(X1-X0)
ink=(im.sum(2)<230)   # wall ink 43 22 06
d=json.load(open('walkable.geojson'))
m=Image.new('L',(im.shape[1],im.shape[0]),0);dr=ImageDraw.Draw(m)
g=shape(d['features'][0]['geometry'])
t=lambda r:[((x-X0)*Z,(y-Y0)*Z) for x,y in r.coords]
dr.polygon(t(g.exterior),fill=1)
for r in g.interiors: dr.polygon(t(r),fill=0)
free=(np.asarray(m)==1)&~ink
try:
    from scipy.ndimage import label
    L,n=label(free)
    s=np.bincount(L.ravel());s[0]=0
    for i in np.argsort(-s)[:15]:
        if s[i]<40*Z*Z*0.5: continue
        ys,xs=np.where(L==i);print('px2',round(s[i][path]),[round(v) for v in (xs.min()/Z+X0,ys.min()/Z+Y0,xs.max()/Z+X0,ys.max()/Z+Y0)])
except ImportError: print('no scipy')
