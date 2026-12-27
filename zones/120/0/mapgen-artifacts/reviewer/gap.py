import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union,nearest_points
s=open('drawing.svg').read();W={}
for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]*)"[^>]* d="([^"]*)"',s):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[2])]
    W[m[1]]=LineString(list(zip(n[::2],n[1::2])))
for a,b in (('wall-19','wall-10'),('wall-17','wall-10')):
    p,q=nearest_points(W[a],W[b]); print(a,b,round(W[a].distance(W[b]),1),p,q)
    n=W[a].intersection(W[b].buffer(8)); print(n.bounds, n.length)
P=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
P=max(P.geoms,key=lambda g:g.area) if hasattr(P,'geoms') else P
ext=LineString(P.exterior.coords)
for r in P.interiors:
    l=LineString(r.coords); b=l.bounds
    if b[2]-b[0]>35 and b[3]-b[1]>30: print('hole',b,'gap to outer',round(l.distance(ext),1),*nearest_points(l,ext))
