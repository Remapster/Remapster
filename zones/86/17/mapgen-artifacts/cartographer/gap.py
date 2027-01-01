import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
import re
W=unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open("walkable.geojson"))["features"]])
s=open("out/drawing.svg").read()
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',s).group(1)
from shapely.geometry import Polygon
F=Polygon([tuple(map(float,a.split(','))) for a in re.findall(r'[\d.]+,[\d.]+',d)])
for n,b in {"east":(1150,1030,1205,1068),"sw":(900,1046,940,1080),"far":(838,1094,872,1124)}.items():
    g=F.intersection(box(*b)).difference(W)
    for p in getattr(g,"geoms",[g]):
        if p.area>15: print(n,round(p.area),[(round(x,1),round(y,1)) for x,y in p.exterior.coords])
    print(" walk",[[(round(x,1),round(y,1)) for x,y in p.exterior.coords] for p in getattr(W.intersection(box(*b)),"geoms",[W.intersection(box(*b))])])
