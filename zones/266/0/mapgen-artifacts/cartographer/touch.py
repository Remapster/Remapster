import json,re
from shapely.geometry import shape,LineString,Point
from shapely.ops import unary_union,nearest_points
F=json.load(open('walkable.geojson'))['features']
s=open('out/drawing.svg').read();W=[]
for m in re.finditer(r'<path id="([^"]+)" class="rm-s-wall[^"]*" data-layer="walls"[^>]*? d="([^"]+)"',s):
    c=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',m[2])];W.append((m[1],LineString(c+([c[0]] if 'Z' in m[2] else []))))
G=[(f['properties'],shape(f['geometry'])) for f in F]
for i,(p,g) in enumerate(G):
    for q,h in G[i+1:]:
        if min(g.area,h.area)<100 or p['h'][1]<q['h'][0]-1 or q['h'][1]<p['h'][0]-1:continue
        c=g.buffer(.8).intersection(h.buffer(.8))
        if c.is_empty:continue
        for x in getattr(c,'geoms',[c]):
            hit=[n for n,l in W if l.intersects(x)]
            if x.area>4:print(p['piece'],q['piece'],p['h'],q['h'],[round(v) for v in x.bounds],hit)
