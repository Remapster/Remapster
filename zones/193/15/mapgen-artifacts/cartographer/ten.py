import re,sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import box,Polygon,LineString
from shapely.ops import unary_union
m=np.array(Image.open('heightmap.L0.webp'))[...,3]<128
f='out/drawing.svg'; s=open(f).read()
pts=lambda d:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
area=lambda p:sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))/2
fl=re.search(r'<path id="floor-2"[^>]* d="([^"]*)"',s).group(1)
ringA=area(pts(fl.split('Z')[0]))
lines=[(i,LineString(pts(d))) for i,d in re.findall(r'<path id="((?:wall-|ledge)[^"]*)"[^>]* d="([^"]*)"',s) if len(pts(d))>2]
new=[];holes=''
C=((843,973),(1077,1075),(825,1290),(1096,1290),(811,1326),(1109,1326),(818,1355),(1102,1355),(875,1361),(1067,1361))
for i,(x,y) in enumerate(C,23):
    x0,y0=2*x-40,2*y-40
    l,n=nd.label(nd.binary_fill_holes(m[y0:y0+80,x0:x0+80]),np.ones((3,3)))
    k=l[32:49,32:49]; k=np.bincount(k[k>0]).argmax()
    g=unary_union([box((x0+c)/2,(y0+r)/2,(x0+c+1)/2,(y0+r+1)/2) for r,c in zip(*np.nonzero(l==k))])
    if g.geom_type!='Polygon': g=g.buffer(.3)
    g=Polygon(g.exterior); q=g.buffer(1).buffer(-1).simplify(.9)
    p=[(round(a),round(b)) for a,b in q.exterior.coords[:-1]]
    p=[a for j,a in enumerate(p) if a!=p[j-1]]
    if i==29: keep=p
    if i==30: p=[(1920-a,b) for a,b in keep]
    if area(p)*ringA>0: p=p[::-1]
    P=Polygon(p); near=sorted((round(t.distance(P),1),n) for n,t in lines)[:2]
    print(i,(x,y),p,P.is_valid,'area',P.area,g.area,'diff',round(P.symmetric_difference(g).area,1),g.bounds,near)
    d='M'+' L'.join('%d,%d'%a for a in p)+' Z'
    holes+=' '+d; new.append('<path id="wall-%d" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(i,d))
if 'write' in sys.argv:
    assert 'id="wall-23"' not in s
    s=s.replace(fl,fl+holes,1); j=s.index('</g>\n<g id="west-tunnel"'); open(f,'w').write(s[:j]+''.join(new)+s[j:])
