import re,json
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union
s=open('out/drawing.svg').read(); fs=[]
for d in re.findall(r'data-layer="(?:floor-L\d|context)"[^>]* d="([^"]+)"',s):
    r=None
    for p in d.split('Z'):
        q=[tuple(map(float,x.split(','))) for x in re.findall(r'-?\d+,-?\d+',p)]
        if len(q)>2: r=Polygon(q) if r is None else r.symmetric_difference(Polygon(q))
    fs.append(r)
F=unary_union(fs)
for l in open('brief.md'):
    m=re.match(r'\| (\w+) \| \((\d+), (\d+)\) \|$',l)
    if m and not F.contains(Point(int(m[2]),int(m[3]))): print('off floor',m[0].strip())
from shapely.geometry import shape
w=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']]).difference(F.buffer(3))
print([(round(g.area),[round(v) for v in g.bounds]) for g in getattr(w,'geoms',[w]) if g.area>20])
