exec(open('scratch/u.py').read().split("fs=[]")[0].replace("print(","(lambda *a:None)("))
from shapely.geometry import Polygon
import numpy as np, glob
from PIL import Image
S=[shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['piece'] in (3,4,13,14,15,16,17)]
u=unary_union(S).buffer(1.2,join_style=2).buffer(-1.2,join_style=2)
def P(r,t=1.1): return ' '.join('%d,%d'%(round(x),round(y)) for x,y in r.simplify(t).coords)
for p in getattr(u,'geoms',[u]):
    if p.area<100: continue
    print('EXT',P(p.exterior))
    for h in p.interiors:
        if Polygon(h).area>8: print(' hole',round(Polygon(h).area),P(h))
im=np.array(Image.open('views/texture.cave-960-930-1160-1130-x5-ruler.png').convert('RGB')).astype(int)
m=(im[...,0]>230)&(im[...,2]<60)&(im[...,1]>110)&(im[...,1]<170)
try:
    import cv2
    cs,h=cv2.findContours(m.astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for c,hh in zip(cs,h[0]):
        if cv2.contourArea(c)<300: continue
        a=cv2.approxPolyDP(c,5,True)[:,0]
        print('orange','in' if hh[3]>=0 else 'out',' '.join('%d,%d'%(round(960+(x-38)/5),round(930+(y-58)/5)) for x,y in a))
except ImportError: print('nocv')
