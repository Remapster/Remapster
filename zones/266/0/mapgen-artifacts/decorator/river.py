import re,json,sys
from lxml import etree
from shapely.geometry import *
from shapely.ops import unary_union,polygonize
root=etree.parse('drawing.svg').getroot()
L=[]
for e in root.iter('{*}path'):
    if e.get('data-layer') in('walls','walls-hidden') and 'trail' not in e.get('class') and e.get('id') not in('wall-56','wall-57','wall-58','wall-59','wall-60','wall-61'):
        d=e.get('d');p=[tuple(map(float,x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+',d)]
        if 'Z' in d:p.append(p[0])
        L.append((e.get('id'),p))
E=[(p[0],i) for i,p in L]+[(p[-1],i) for i,p in L]
X=[]
for a,i in E:
    for b,j in E:
        if a<b and 0<Point(a).distance(Point(b))<=3: X.append(LineString([a,b]))
near=[a for a,i in E if a[1]<600 and 1340<a[0]<1400]; print('E top',near)
caps=[LineString([(789,559),(809,550)]),LineString([(1004,1647),(1038,1649)])]
near.sort(); 
caps.append(LineString([near[0],near[-1]]))
P=list(polygonize(unary_union([LineString(p) for _,p in L]+X+caps)))
for q in P:
    if q.contains(Point(993,1130)):
        print(q.area,q.bounds,len(q.interiors)); c=list(q.exterior.coords)
        # drop collinear helper points
        out=[c[0]]
        for k in range(1,len(c)-1):
            if LineString([out[-1],c[k+1]]).distance(Point(c[k]))>0.3 : out.append(c[k])
        d='M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in out)+' Z'
        json.dump(d,open('scratch/river.json','w')); print(len(out)); print(d)
