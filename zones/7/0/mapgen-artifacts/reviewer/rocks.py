import json,re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape,LineString,box as B
from shapely.ops import unary_union
S=4; X0,Y0,X1,Y1=540,760,1540,1340
im=Image.open('heightmap.land.webp'); a=np.array(im.crop((X0*S,Y0*S,X1*S,Y1*S)))
al=a[:,:,3]==0; h=a[:,:,0]/3-42.58
print('alpha0 share',al.mean(), 'chan', a[0,0], a[1000,700])
L,n=nd.label(al)
sz=nd.sum(al,L,range(1,n+1)); ob=nd.find_objects(L)
s=open('drawing.svg').read(); lines=[]
for t in re.findall(r'<path[^>]*>',s):
    if 'data-layer="walls"' not in t and 'data-layer="slopes"' not in t: continue
    if 'rm-s-slope' in t: continue
    d=re.search(r'\sd="([^"]+)"',t).group(1)
    for sub in d.split('M')[1:]:
        v=[float(q) for q in re.findall(r'-?\d+\.?\d*',sub)]
        p=list(zip(v[::2],v[1::2]))
        if len(p)>1: lines.append(LineString(p))
W=unary_union(lines)
res=[]
for i,(o,z) in enumerate(zip(ob,sz)):
    ar=z/S/S/.64
    if ar<9 or ar>1500: continue
    y0,y1,x0,x1=o[0].start/S+Y0,o[0].stop/S+Y0,o[1].start/S+X0,o[1].stop/S+X0
    if W.distance(B(x0,y0,x1,y1))<2: continue
    # surrounded by walked floor?
    res.append((round(ar),round((x0+x1)/2),round((y0+y1)/2),round(x1-x0,1),round(y1-y0,1)))
res.sort(reverse=True); print(len(res)); print(res)
g=json.load(open('walkable.geojson')); out=[]
for f in g['features']:
    P=shape(f['geometry'])
    for q in getattr(P,'geoms',[P]):
        for r in q.interiors:
            from shapely.geometry import Polygon
            R=Polygon(r); l=r.length/2
            if l>18 and R.area<400 and W.distance(R)>1.5 and not (1236<R.centroid.x<1392 and 1012<R.centroid.y<1188): out.append((round(l),[round(c) for c in R.bounds],round(R.area,0)))
out.sort(key=lambda t:-t[0]); print(len(out),out[:40])
