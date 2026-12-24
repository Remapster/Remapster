import json,subprocess,re,sys
from shapely.geometry import Polygon,LineString,Point,box
from shapely import wkt
from shapely.ops import unary_union
g=[f for f in json.load(open('walkable.geojson'))['features']]
txt=open('scratch/outline.txt').read()
d=re.findall(r'd="([^"]+)"',txt)[-1]
rings=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',r)] for r in d.split('Z') if r.strip()]
P=Polygon(rings[0]).buffer(0)
print('ring',len(rings[0]),P.is_valid,P.area)
Q=P.buffer(1,join_style=1).simplify(1.6)
Q=Polygon([(round(x),round(y)) for x,y in Q.exterior.coords])
print(Q.is_valid,len(Q.exterior.coords),[len(i.coords) for i in P.buffer(1).interiors])
json.dump(list(Q.exterior.coords),open('scratch/ring.json','w'))
print(' '.join(f'{i}:{int(x)},{int(y)}' for i,(x,y) in enumerate(Q.exterior.coords)))
