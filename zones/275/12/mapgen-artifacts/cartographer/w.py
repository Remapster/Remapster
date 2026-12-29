import json
from shapely.geometry import shape,box
g=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
for n,b,a in [('E-W y',(870,840,870.2,880),1),('mid',(896,840,896.2,880),1),('N-S x',(815,900,850,900.2),0),('door hall',(1066,840,1066.2,880),1),('door ne',(815,1094,850,1094.2),0)]:
    s=g.intersection(box(*b));print(n,[(round(p.bounds[a],1),round(p.bounds[a+2],1)) for p in getattr(s,'geoms',[s])])
