import re
from PIL import Image
import numpy as np
from collections import deque
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
Z=4
im=np.asarray(Image.open('views/texture.cave-750-750-1280-1290-x4.png').convert('RGB')).astype(int)
m=(im[...,0]>180)&(im[...,1]>90)&(im[...,1]<190)&(im[...,2]<110)
s=open('drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s).group(1)
rings=[[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',r)] for r in d.split('Z') if r.strip()]
floor=Polygon(rings[0],rings[1:])
rows=[]
for y in range(m.shape[0]):
    r=np.flatnonzero(np.diff(np.r_[0,m[y].astype(int),0]))
    for a,b in zip(r[::2],r[1::2]): rows.append(box(750+a/Z,750+y/Z,750+b/Z,750+(y+1)/Z))
u=unary_union(rows)
gs=list(u.geoms) if hasattr(u,'geoms') else [u]
for g in sorted(gs,key=lambda g:-g.area):
    if g.area<8: continue
    print([round(x) for x in g.bounds],round(g.area),'infloor',round(g.intersection(floor).area/g.area,2),'holes',[round(Polygon(h).area) for h in g.interiors])
import pickle;pickle.dump((gs,floor),open('scratch/g.pkl','wb'))
