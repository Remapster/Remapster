import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
s=open('drawing.svg').read()
fl=[]
for m in re.finditer(r'<path[^>]*?/?>',s):
    t=m.group(0); i=re.search(r'\bid="(floor-\d+)"',t)
    if not i: continue
    d=re.search(r'\bd="([^"]+)"',t).group(1)
    g=None
    for sub in re.split(r'(?=M)',d):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        if len(n)<6: continue
        p=Polygon(list(zip(n[::2],n[1::2]))).buffer(0)
        g=p if g is None else g.symmetric_difference(p)
    print(i.group(1),g.area,g.bounds); fl.append(g)
F=unary_union(fl)
fs=json.load(open('walkable.geojson'))['features']
for f in fs:
    g=shape(f['geometry']).buffer(0); print(f['properties'],g.area,g.bounds,'share drawn',round(g.intersection(F).area/g.area,2))
W=unary_union([shape(f['geometry']).buffer(0) for f in fs])
for n,x in (('walkable not drawn',W.difference(F.buffer(4))),('drawn not walkable',F.difference(W.buffer(4)))):
    ps=[p for p in getattr(x,'geoms',[x]) if p.area>40]; print(n)
    for p in sorted(ps,key=lambda p:-p.area)[:25]: print('  ',round(p.area),[round(v) for v in p.bounds])
