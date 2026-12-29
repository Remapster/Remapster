import re
from shapely.geometry import LineString,Polygon
src=open('drawing.svg').read()
W=[(i,LineString([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)])) for i,d in re.findall(r'<path id="(wall-\d+)"[^>]* d="([^"]*)"',src)]
for k,x,y,w,h in re.findall(r'href="#rm-(hill|mountain)"[^>]*? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',open('out/decor.svg').read()):
    x,y,w,h=map(float,(x,y,w,h)); f=.07
    t=Polygon([(x+w*.05,y+h*.92),(x+w/2,y+h*.06),(x+w*.95,y+h*.92)])
    for i,g in W:
        if g.distance(t)<3: print(k,'centre',x+w/2,'top',round(y),'foot',round(y+h),i,round(g.distance(t),1))
