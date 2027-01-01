import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
w=unary_union([shape(f['geometry']).buffer(0) for f in d['features']]).simplify(0.6)
for n,b in dict(chamber=(655,895,772,1025),a=(540,670,620,750),b=(540,792,620,870),c=(600,1185,700,1230),d=(690,1240,740,1265),g1=(634,630,650,650),g2=(505,755,520,790),pass_=(655,1000,672,1056)).items():
    g=w.intersection(box(*b))
    for p in getattr(g,'geoms',[g]): print(n,[(round(x,1),round(y,1)) for x,y in p.exterior.coords],len(p.interiors))
