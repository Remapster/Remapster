import re,glob,math,numpy as np
from PIL import Image
from shapely.geometry import LineString,Point,Polygon
from shapely.ops import unary_union
from shapely import affinity
for f in sorted(glob.glob('views/texture.caves-*x10.png')):
    x0,y0,x1,y1=map(int,re.findall(r'-(\d+)',f)[:4])
    a=np.asarray(Image.open(f).convert('RGB')).astype(int)
    a=a[:(y1-y0)*10]
    s=a[...,0]-a[...,2]; m=(s>=22)&(a.max(2)>50)
    from numpy import percentile as p
    yy,xx=np.nonzero(m)
    if len(xx)<30: print(f,'few',len(xx),s.max());continue
    print((x0,y0),len(xx),'x',[round(x0+v/10,1) for v in p(xx,[3,50,97])],'y',[round(y0+v/10,1) for v in p(yy,[3,50,97])])
t=open('drawing.svg').read()
def pts(d):return [tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
walls=[LineString(pts(d)) for d in re.findall(r'id="wall-[^"]*"[^>]*d="([^"]*)"',t)]
W=unary_union(walls)
drops=[(l,LineString(pts(d))) for l,d in re.findall(r'id="(ledge-[^"]*)"[^>]*d="([^"]*)"',t) if len(pts(d))==2]
floors={}
want={(1412,1020):225,(1220,996):135,(1156,1188):135,(932,1316):135,(740,1276):225,(548,1148):225,(620,924):315,(716,732):315,(940,772):45,(868,996):135}
for l,g in drops:
    mx,my=g.centroid.x,g.centroid.y
    base=min(want.items(),key=lambda k:math.dist(k[0],(mx,my)))[1]
    for K in(.3,.35,.4):
        best=max((min(W.distance(LineString([(mx-30*K*math.cos(r),my-30*K*math.sin(r)),(mx+8*K*math.cos(r),my+8*K*math.sin(r))])),4)*1+min(W.distance(Point(mx+35*K*math.cos(r),my+35*K*math.sin(r))),8)*.5 ,base+da) for da in range(-60,61,5) for r in[math.radians(base+da)])
        print(l,(mx,my),K,'base',base,'best',best)
