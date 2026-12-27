import json
from shapely.geometry import shape,box
d=json.load(open('walkable.geojson'))
for name,b in {'chD5':(440,560,510,650),'chC4':(380,520,456,565),'chM10':(1660,1284,1732,1330),'L10':(1480,1290,1560,1330),'d4':(520,520,565,565),'diag':(1620,1320,1680,1392)}.items():
  for f in d['features']:
    g=shape(f['geometry']).intersection(box(*b))
    if g.is_empty: continue
    for p in getattr(g,'geoms',[g]):
      print(name,[(round(x,1),round(y,1)) for x,y in p.exterior.coords], len(p.interiors))
