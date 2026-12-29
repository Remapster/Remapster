import json
from shapely.geometry import shape,Point,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
u=[shape(f['geometry']).buffer(0) for f in d['features']]
for n,b in dict(A=(238,270,262,290),B=(262,278,292,300),C=(244,318,270,338)).items():
    B=box(*b); 
    for i,p in enumerate(u):
        q=p.intersection(B)
        if q.area>0: print(n,i,d['features'][i]['properties'],round(q.area,1),[ (tuple(round(x,1) for x in r.bounds),round(__import__('shapely').Polygon(r).area,2)) for g in getattr(q,'geoms',[q]) if g.geom_type=='Polygon' for r in g.interiors][:60])
