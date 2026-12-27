import json,numpy as np
from collections import deque
from PIL import Image,ImageDraw
from shapely.geometry import shape,box
d=json.load(open('walkable.geojson'))
g=[shape(f['geometry']).buffer(0) for f in d['features']]
p=max(g,key=lambda q:q.area).difference(box(940,850,1100,950))
p=p.buffer(-1);im=Image.new('1',(3200,4000));dr=ImageDraw.Draw(im);o=(700,560);s=4
for q in getattr(p,'geoms',[p]):
    dr.polygon([((x-o[0])*s,(y-o[1])*s) for x,y in q.exterior.coords],fill=1)
    for h in q.interiors: dr.polygon([((x-o[0])*s,(y-o[1])*s) for x,y in h.coords],fill=0)
a=np.array(im);S=((860-o[0])*s,(930-o[1])*s);G=((1020-o[0])*s,(1050-o[1])*s)
prev={S:None};Q=deque([S])
while Q:
    c=Q.popleft()
    if c==G:break
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if 0<=n[0]<3200 and 0<=n[1]<4000 and a[n[1],n[0]] and n not in prev:prev[n]=c;Q.append(n)
c=G;r=[]
while c:r.append((c[0]/s+o[0],c[1]/s+o[1]));c=prev.get(c)
print(len(r),r[::-90])
