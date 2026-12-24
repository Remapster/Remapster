import sys,json,re; sys.path.insert(0,'.')
import numpy as np
from shapely.geometry import *
from shapely.ops import unary_union,linemerge
from shapely import set_precision
fs=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
P=unary_union([f.buffer(1.2,join_style=2) for f in fs]).buffer(-1.2,join_style=2)
P=max(getattr(P,'geoms',[P]),key=lambda g:g.area)
P=Polygon(P.exterior,[r for r in P.interiors if Polygon(r).area>120])
crag=[r for r in P.interiors if box(1090,585,1245,795).contains(Polygon(r))]
P=Polygon(P.exterior,[r for r in P.interiors if r not in crag])
TW=box(600,660,664.5,720); TM=box(1384,530,1450,598.5)
main=P.difference(TW).difference(TM)
main=max(getattr(main,'geoms',[main]),key=lambda g:g.area)
main=main.buffer(-2).buffer(4.5).buffer(-2.5)
main=max(getattr(main,'geoms',[main]),key=lambda g:g.area)
def rnd(r): 
    c=[(round(x),round(y)) for x,y in r.simplify(1.3).coords]
    return [p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
main=Polygon(rnd(main.exterior),[rnd(r) for r in main.interiors if Polygon(r).area>120])
print('valid',main.is_valid,len(main.exterior.coords),len(main.interiors),'symdiff',main.symmetric_difference(P.difference(TW).difference(TM)).area)
# exits
EX={'exit-meriphataud':box(780,300,960,430),'exit-sarutabaruta':box(900,1585,1060,1700),'exit-buburimu':box(1379,960,1500,1060)}
if __name__=='__main__':
    tw=P.intersection(TW.buffer(1)); tm=P.intersection(TM.buffer(1))
    for t in (tw,tm):
        for g in getattr(t,'geoms',[t]):
            if g.area>20: print([(round(x),round(y)) for x,y in g.simplify(.7).exterior.coords])
    for k,b in EX.items(): print(k,main.intersection(b).area, list(main.intersection(b).boundary.intersection(b.boundary).geoms) if hasattr(main.intersection(b).boundary.intersection(b.boundary),'geoms') else main.intersection(b).boundary.intersection(b.boundary))
    print(list(main.exterior.coords)); 
    for r in main.interiors: print([int(x) for x in Polygon(r).bounds],len(r.coords))
    for r in crag: print([(round(x),round(y)) for x,y in r.simplify(.8).coords])
