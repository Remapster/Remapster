import re,json
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union,polygonize
s=open('drawing.svg').read()
L=[];F=[]
for t in re.findall(r'<path [^>]*>',s):
    d=re.search(r' d="([^"]*)"',t)[1]; lay=re.search('data-layer="([^"]*)"',t)[1]
    for r in d.split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]
        if 'Z' in r: p.append(p[0])
        if re.search('[CQAHV]',r): print('curve',t[:60])
        L.append(LineString(p))
        if lay.startswith('floor') or lay=='context': F.append((t,Polygon(p)))
    
floor=None
for t in re.findall(r'<path [^>]*>',s):
    if 'rm-f-' not in t: continue
    rs=[]
    for r in re.search(r' d="([^"]*)"',t)[1].split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]; rs.append(Polygon(p))
    g=rs[0]
    for r in rs[1:]: g=g.symmetric_difference(r)
    floor=g if floor is None else floor.union(g)
faces=list(polygonize(unary_union(L)))
for f in sorted(faces,key=lambda f:-f.area):
    c=f.representative_point()
    print(round(f.area),[int(v) for v in f.bounds],'FLOOR' if floor.contains(c) else 'water')
