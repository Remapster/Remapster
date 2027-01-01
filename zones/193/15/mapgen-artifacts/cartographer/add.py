import re,numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import box,Polygon,LineString
from shapely.ops import unary_union
m=np.array(Image.open('heightmap.L0.webp'))[...,3]<128
f='out/drawing.svg'; s=open(f).read()
pts=lambda d:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
fl=re.search(r'<path id="floor-2"[^>]* d="([^"]*)"',s).group(1)
area=lambda p:sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))/2
ringA=area(pts(fl.split('Z')[0])); print('ring',ringA,'old hole',area(pts(fl.split('Z')[1])))
lines=[LineString(pts(d)) for d in re.findall(r'<path id="(?:wall-t|ledge)[^>]* d="([^"]*)"',s)]
new=[];holes=''
for i,(x,y) in enumerate(((854,992),(1065,1056),(800,1367),(1119,1367)),16):
    x0,y0=2*x-40,2*y-40
    l,n=nd.label(nd.binary_fill_holes(m[y0:y0+80,x0:x0+80]),np.ones((3,3)))
    k=l[36:45,36:45]; k=np.bincount(k[k>0]).argmax()
    g=unary_union([box((x0+c)/2,(y0+r)/2,(x0+c+1)/2,(y0+r+1)/2) for r,c in zip(*np.nonzero(l==k))])
    if g.geom_type!='Polygon': g=g.buffer(.3)
    g=Polygon(g.exterior); q=g.buffer(1).buffer(-1).simplify(.9)
    p=[(round(a),round(b)) for a,b in q.exterior.coords[:-1]]
    p=[a for j,a in enumerate(p) if a!=p[j-1]]
    if area(p)*ringA>0: p=p[::-1]
    P=Polygon(p); print(i,p,P.is_valid,P.area,g.area,P.bounds,'clear of wall',min(t.distance(P) for t in lines))
    d='M'+' L'.join('%d,%d'%a for a in p)+' Z'
    holes+=' '+d; new.append('<path id="wall-%d" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(i,d))
s=s.replace(fl,fl+holes,1)
j=s.index('</g>\n<g id="west-tunnel"'); s=s[:j]+''.join(new)+s[j:]
open(f,'w').write(s)
