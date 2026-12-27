# free-standing raises of 2.5+ yalm and 9+ square yalms with no drawn line, for a look
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import json,re
from shapely.geometry import Polygon,Point
a=np.asarray(Image.open('heightmap.under-decks.webp')).astype(float)
r=a[...,0];al=a[...,3]>0
h=-8.63+r*.1886; h[~al]=99
h=h[1640:2580,1400:2860]; 
g=nd.grey_opening(h,footprint=np.hypot(*np.mgrid[-26:27,-26:27])<=26)
m=(h-g>2)&(h<60); l,n=nd.label(m)
s=open('out/drawing.svg').read(); L=[Polygon([tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]) for d in re.findall(r'data-layer="walls" d="([^"]+Z)"',s)]
for k,o in enumerate(nd.find_objects(l),1):
    q=l[o]==k; A=q.sum()/10.24
    y,x=[(z.start+z.stop)/4+b/2 for z,b in zip(o,(1640,1400))]
    if 9<A<120 and not any(p.buffer(3).contains(Point(x,y)) for p in L): print(round(x),round(y),'yalm2',round(A),'up',round((h-g)[o][q].max(),1),'size',(o[1].stop-o[1].start)/2,(o[0].stop-o[0].start)/2)
