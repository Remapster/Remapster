import sys,json;sys.path.insert(0,'scratch')
from base import *
ln=[(e.get('id')[6:],e.get('data-h'),s) for e,s in lines() if e.get('data-trace')=='plateau']
own=[LineString(s) for e,s in lines('out/drawing.svg') if e.get('data-layer')=='walls' and len(s)>1]
from shapely.ops import unary_union
U=unary_union(own).buffer(5)
ds=[Polygon(s) for e,s in lines('out/drawing.svg') if e.get('id')=='floor-1']
fl=Polygon(ds[0]) 
for r in ds[1:]: fl=fl.difference(r.buffer(0))
import subprocess
out=[]
for id,h,s in ln:
    l=LineString(s)
    if l.difference(U).length>.7*l.length and l.intersection(fl).length>.8*l.length:
        # drop: height either side
        out.append((id,s,l.length))
from PIL import Image
im=Image.open('heightmap.plateau.webp')
import numpy as np
a=np.asarray(im)[:,:,0].astype(float)*.6059-80.5
def hh(x,y): return a[int(y*4),int(x*4)]
for id,s,L in sorted(out,key=lambda t:t[1][0][1]):
    l=LineString(s);d=[]
    for f in (.15,.35,.5,.65,.85):
        p=l.interpolate(f,True);q=l.interpolate(min(1,f+.03),True);dx,dy=q.x-p.x,q.y-p.y;n=(dx*dx+dy*dy)**.5 or 1
        d.append(abs(hh(p.x-dy/n*2.5,p.y+dx/n*2.5)-hh(p.x+dy/n*2.5,p.y-dx/n*2.5)))
    print(id,'%.0fpx'%L,'drops',' '.join('%.1f'%v for v in d),' '.join('%d,%d'%p for p in s))
