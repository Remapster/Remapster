import json,re,math
try:
    from shapely.geometry import shape,LineString,Point
    from shapely.ops import unary_union
except Exception as e: print('noshapely',e); raise SystemExit
d=json.load(open('walkable.geojson'))
for f in d['features']: print(f['properties'], f['geometry']['type'], len(f['geometry']['coordinates']))
W={}
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]*? d="([^"]*)"',open('drawing.svg').read()):
    pts=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    if m[2].strip().endswith('Z'): pts.append(pts[0])
    W[m[1]]=LineString(pts)
polys=[]
for f in d['features']:
    g=shape(f['geometry']); g=g.buffer(0)
    polys+=list(g.geoms) if g.geom_type.startswith('Multi') else [g]
land=max(polys,key=lambda g:g.area)
print('pieces',[ (round(p.area),[round(b) for b in p.bounds]) for p in polys if p.area>50])
for w in (0.2,1,2,3,4,5):
    ink=unary_union([l.buffer(w/2,cap_style=2) for l in W.values()])
    rest=land.difference(ink)
    parts=[p for p in (rest.geoms if hasattr(rest,'geoms') else [rest]) if p.area>60]
    print('stroke',w,[(round(p.area),[round(b) for b in p.bounds]) for p in parts])
print('holes elongated / big')
allw=unary_union(list(W.values()))
for r in land.interiors:
    from shapely.geometry import Polygon
    p=Polygon(r); a=p.area*1.5625
    mr=p.minimum_rotated_rectangle; c=list(mr.exterior.coords); L=sorted([math.dist(c[0],c[1]),math.dist(c[1],c[2])])
    if a>=9 or L[1]>5:
        dd=p.distance(allw)
        if dd>1.5: print([round(b) for b in p.bounds],'area',round(a,1),'len/w',round(L[1],1),round(L[0],1),'dist',round(dd,1))
for k,l in W.items():
    if k.startswith('ledge'):
        hs=[Polygon(r) for r in land.interiors]
        b=min(hs,key=lambda h:h.distance(l)); print(k,[round(x) for x in l.bounds],'nearest hole',[round(x) for x in b.bounds],round(b.distance(l),1),'share of line within 3 px of a hole',round(l.intersection(unary_union(hs).buffer(3)).length/l.length,2))
