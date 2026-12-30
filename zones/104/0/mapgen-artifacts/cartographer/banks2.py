import sys;sys.path.insert(0,'.')
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
from shapely.geometry import LineString
from shapely import STRtree
import re
try:
    import contourpy; print('contourpy')
except ImportError: print('no contourpy')
z=np.load('scratch/b.npz');f=z['f'];rng=z['rng'];near=z['near'];s=float(z['s']);X0,Y0=640,580
import contourpy
fs=nd.median_filter(f,3)
lines=contourpy.contour_generator(z=fs).lines(-2.4)
out=[]
for L in lines:
    if len(L)<30: continue
    xi=np.clip(L[:,0].round().astype(int),0,f.shape[1]-1); yi=np.clip(L[:,1].round().astype(int),0,f.shape[0]-1)
    ok=(rng[yi,xi]>float(sys.argv[1]))&~near[yi,xi]
    ok=nd.binary_closing(np.r_[np.zeros(25,bool),ok,np.zeros(25,bool)],iterations=14)[25:-25]
    lab,n=nd.label(ok)
    for k in range(1,n+1):
        P=L[lab==k]/s+[X0,Y0]
        if len(P)<8: continue
        g=LineString(P)
        if g.length<16: continue
        out.append(g)
print(len(out))
d=open('out/drawing.svg').read()
g=np.clip((f+9)/14,0,1)*200+30
im=Image.fromarray(np.dstack([g]*3).astype('uint8')).resize((1950,1950)); dr=ImageDraw.Draw(im); q=2.5
for m in re.findall(r'data-layer="walls"[^>]* d="([^"]*)"',d):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m)]
    dr.line([((x-X0)*q,(y-Y0)*q) for x,y in pts],fill=(60,90,255),width=3)
import json
sv=[]
for n,l in enumerate(out):
    t=l.simplify(1.0); c=[(round(x),round(y)) for x,y in t.coords]
    sv.append(c); dr.line([((x-X0)*q,(y-Y0)*q) for x,y in c],fill=(255,40,40),width=5)
    x,y=c[len(c)//2]; dr.text(((x-X0)*q+8,(y-Y0)*q),str(n),fill=(255,255,0),font_size=26)
    print(n,round(l.length),c[0],c[-1],len(c))
json.dump(sv,open('scratch/banks.json','w'))
im.save('scratch/banks.png')
